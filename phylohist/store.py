"""The claim store: the committed claim table in memory, and the blocks
built from it.

`ClaimStore` reads `phylohist/table/` (the JSONL per source, `manifest.json`,
`names.json`, `repositories.json`) into indices, holds the closure over
them, and builds every block a tool returns: the listing a source prints, the matrix,
the descendants and ancestors, the timeline, the statements, the
history of one specimen, the gap sentence. Name and citation resolution
is `resolve.py`; the words the blocks carry are `words.py`; the tool
surface over the store is `tools.py`.
"""

import collections
import importlib.resources
import json
import os
import pathlib
import re

from . import blocks
from .acts import ACT_KINDS
from .claims import claim_as_read, specimen_key, specimen_keys
from .closure import TAXONOMY, Closure, in_years
from .derivatives import KINDS as DERIVATIVE_KINDS
from .loader.material import in_run
from .names import fold
from .ranks import GENUS_GROUP, RANKS, SPECIES_GROUP, TABLE, fold_rank, rank_order, unwritten_rank
from .render import node_label, pages_text, render
from .resolve import Resolver
from .words import COVERAGE_WORDS, PLURAL_KINDS, Words, short_citation, years_span

AMBIGUOUS = 'ambiguous'

# The derivative kinds that are spellings of a name. A rank variant is the
# same spelling at another rank, so it is not a printed form of the name.
SPELLING_KINDS = frozenset(k.field for k in DERIVATIVE_KINDS if k.field != 'altRankOf')


def claims_dir():
  """The claim table the tools read when none is named: `PHYLOHIST_CLAIMS`
  when set, else the table the package carries, `phylohist/table/`, which
  `regenerate` writes in a clone and a built package ships as it was."""
  named = os.environ.get('PHYLOHIST_CLAIMS')
  if named:
    return pathlib.Path(named)
  return pathlib.Path(str(importlib.resources.files('phylohist') / 'table'))


_WHITESPACE_RE = re.compile(r'\s+')
_DIGIT_RE = re.compile(r'\d')
_LEADING_SEPARATORS_RE = re.compile(r'(?:[\s.-]|no\.)+', re.IGNORECASE)


def _folded(text):
  """Case- and whitespace-insensitive comparison form."""
  return _WHITESPACE_RE.sub(' ', text.strip()).casefold()


def _typed_prefix(number):
  """The leading run before the first digit, stripped, with a trailing
  hyphen or period dropped ("PE-214", "PE 214" and "F. 5404" give "PE",
  "PE" and "F"); `None` if empty. A hyphen inside the number ("MCZ
  602-D1") is past the first digit and untouched."""
  match = _DIGIT_RE.search(number)
  prefix = (number[: match.start()] if match else number).strip()
  prefix = prefix.rstrip('-.').strip()
  return prefix or None


def _strip_form(number, form):
  """`number` without `form` at its start (matched case-insensitively,
  whitespace runs collapsed) and without the separators after it (spaces,
  hyphens, periods, "No."); `number` unchanged when that leaves nothing or
  `form` is not at its start."""
  tokens = form.split(' ')
  pattern = re.compile(r'\s+'.join(re.escape(token) for token in tokens), re.IGNORECASE)
  text = number.strip()
  match = pattern.match(text)
  if match is None:
    return number
  rest = text[match.end() :]
  separators = _LEADING_SEPARATORS_RE.match(rest)
  rest = rest[separators.end() :] if separators else rest
  return rest or number


def split_typed_number(number, repositories):
  """`(key, via, bare)` for a catalog number as a person types it: the
  registry key of its holder, how that was found, and the number without
  its printed prefix ("F. 5404" and "UQF5404" both give "5404").

  The prefix is the run before the first digit (`_typed_prefix`), compared
  case-insensitively with whitespace collapsed. The known forms are the
  `prefixes` and `otherNames` of every entry of `repositories` that is not a
  locality register; the longest one equal to the prefix or a token-boundary
  prefix of it wins, and only that form's text is removed to make `bare`.
  `via` is `'prefix'` or `'otherNames'` when one entry claims the form (a
  form listed both ways counts as `'prefix'`).

  Returns `(None, None, number)` when no form matches, and `(keys,
  AMBIGUOUS, number)`, `keys` a sorted tuple, when several entries claim
  the form. A caller tests `via == AMBIGUOUS` before using `key`.
  """
  prefix = _typed_prefix(number)
  if prefix is None:
    return None, None, number
  prefix = _folded(prefix)
  claims = _repository_forms(repositories)
  forms = [
    form
    for form in claims
    if form == prefix or (prefix.startswith(form) and prefix[len(form)] == ' ')
  ]
  if not forms:
    return None, None, number
  form = max(forms, key=len)
  if len(claims[form]) > 1:
    return tuple(sorted(claims[form])), AMBIGUOUS, number
  ((key, via),) = claims[form].items()
  return key, via, _strip_form(number, form)


def _repository_forms(repositories):
  """`{folded form: {key: via}}` over the `prefixes` and `otherNames` of
  every entry of `repositories` that is not a locality register; a form
  listed both ways counts as `'prefix'`."""
  claims = {}
  for key, entry in repositories.items():
    if entry.get('subject') == 'localities':
      continue
    for via, values in (('otherNames', entry.get('otherNames')), ('prefix', entry.get('prefixes'))):
      for value in values or ():
        claims.setdefault(_folded(value), {})[key] = via
  return claims


def repository_key(repository, repositories):
  """`(key, via)` for a repository as a person names it: its registry key
  or name (`via` `'key'` or `'name'`, case and spacing aside), or the one
  entry whose prefix or other name it is (compared as `split_typed_number`
  compares a prefix). An entry that holds no specimens itself, an
  institution, stands for the specimen registers `within` it (`via`
  `'within'`): one resolves, several are ambiguous. `(keys, AMBIGUOUS)`,
  `keys` a sorted tuple, when several entries claim the form or the
  institution has several registers; `(None, None)` when nothing matches."""
  wanted = _folded(repository)
  matched = {}
  for key, entry in repositories.items():
    if _folded(key) == wanted:
      matched[key] = 'key'
    elif _folded(entry.get('name') or '') == wanted:
      matched[key] = 'name'
  if not matched:
    matched = _repository_forms(repositories).get(wanted) or {}
  if not matched:
    return None, None
  if len(matched) > 1:
    return tuple(sorted(matched)), AMBIGUOUS
  ((key, via),) = matched.items()
  entry = repositories[key]
  if entry.get('subject') == 'localities':
    return None, None
  if entry.get('prefixes') or entry.get('subject') == 'specimens':
    return key, via
  registers = sorted(
    k
    for k, e in repositories.items()
    if e.get('within') == key and e.get('subject') != 'localities' and e.get('prefixes')
  )
  if not registers:
    return None, None
  if len(registers) > 1:
    return tuple(registers), AMBIGUOUS
  return registers[0], 'within'


_NODE_FLAGS = ('new', 'provisional', 'mutable', 'questionable', 'quoted')

# The coverage kind a kind of statement is declared under.
_COVERAGE_OF_KIND = {
  'material': 'material',
  'occurrences': 'occurrences',
  'illustrations': 'illustrations',
  'specimens': 'material',
  'acceptance': 'synonymy',
  'usage': 'skeleton',
  'placement': 'skeleton',
  'rejection': 'skeleton',
  'act': 'skeleton',
  'editorial': 'skeleton',
  'absence': 'skeleton',
}

# The `statements` kinds that select material claims, by `materialKind`.
_MATERIAL_KINDS = {
  'occurrences': {'occurrence', 'range'},
  'illustrations': {'illustration'},
  'specimens': {'specimen'},
}

# The kinds `statements` selects by: the claim kinds a record's statements
# carry (a `section` claim is about no taxon; `secondhand` is reserved and
# never emitted), then the material kinds a reader asks for by name.
STATEMENT_KINDS = (
  'usage',
  'placement',
  'acceptance',
  'act',
  'rejection',
  'material',
  'editorial',
  'absence',
  *_MATERIAL_KINDS,
)

# The `absence` claims (by `absenceOf`) a `statements` kind also selects; an
# explicit `absence` kind selects all of them.
_ABSENCE_OF_KIND = {
  'specimens': ('material',),
  'occurrences': ('occurrences',),
  'illustrations': ('illustrations',),
  'material': ('material', 'occurrences', 'illustrations'),
  'acceptance': ('synonymy',),
  'act': ('types',),
  'placement': ('skeleton',),
}

# The content kinds `statements` tabulates for a node, in order: the label,
# the `materialKind`s that count (None: synonymy entries), the `absenceOf`
# that says none is printed, and the coverage kind the source declares it under.
# `'type'` for the `materialKind`s stands for the node's type statement (its
# `type` node's act claim, else that of a child marked `isType`), `'children'`
# for the placements of the node's children.
_NODE_CONTENT = (
  ('members', 'children', 'skeleton', 'skeleton'),
  ('specimens', {'specimen'}, 'material', 'material'),
  ('occurrences', {'occurrence', 'range'}, 'occurrences', 'occurrences'),
  ('figures', {'illustration'}, 'illustrations', 'illustrations'),
  ('synonymy', None, 'synonymy', 'synonymy'),
  ('type', 'type', 'types', 'types'),
)
# Specimens and figures are cited for species: above that rank a node with
# neither says nothing, as in the derived coverage, and the row is left out.
_SPECIES_LEVEL_CONTENT = frozenset({'specimens', 'figures'})
# A type is stated for a genus or subgenus: at another rank a node with no
# type statement and no `types` absence leaves the row out.
_GENUS_LEVEL_CONTENT = frozenset({'type'})
# The members of a taxon above the species level are its subtree (a genus's
# species, which a source often lists none of); at species level (infraspecific
# names are entered when present) and for a placeholder the row appears only
# with children entered or the `skeleton` absence.
_ABOVE_SPECIES_CONTENT = frozenset({'members'})


# How much of a tree `contents` keeps for a matched record.
CONTENTS_FILTERS = ('all', 'branch', 'ancestors', 'descendants')


def _path_order(path):
  """A node path as its positions, so paths sort in printed order."""
  return [int(part) for part in path.split('/children/')]


def _against_lowest(node, lowest):
  """Where the rank a node sits at falls against the `lowest` rank asked
  of `contents`: negative above it, zero at it, positive below. The rank
  table orders the formal ranks alone, so a node at an informal rank or
  with no rank word counts as above, as every node does with no `lowest`."""
  rank = fold_rank(node.get('rankWord'))
  if lowest is None or rank in TABLE.informal or rank_order(rank) == len(RANKS):
    return -1
  return rank_order(rank) - rank_order(lowest)


def _with_style(block, style):
  if style != 'json':
    block['rendered'] = render(block, style)
  return block


class ClaimStore:
  def __init__(self, directory=None):
    directory = pathlib.Path(directory) if directory else claims_dir()
    with open(directory / 'manifest.json') as fd:
      self.manifest = json.load(fd)
    with open(directory / 'names.json') as fd:
      self.names = json.load(fd)
    with open(directory / 'repositories.json') as fd:
      self.repositories = json.load(fd)
    self.sources = self.manifest['sources']
    self.authors = self.manifest.get('authors') or {}

    self.by_source = {}
    self.by_subject = collections.defaultdict(list)
    self.by_id = {}
    self.at_path = collections.defaultdict(lambda: collections.defaultdict(list))
    for path in sorted(directory.glob('*.jsonl')):
      claims = []
      with open(path) as fd:
        for line in fd:
          claim = json.loads(line)
          claims.append(claim)
          self.by_id[claim['id']] = claim
          # A section's subject is its own record's key, no taxon's.
          if claim.get('subject') is not None and claim['kind'] != 'section':
            self.by_subject[claim['subject']].append(claim)
          self.at_path[path.stem][claim['path']].append(claim)
      self.by_source[path.stem] = claims

    self.by_folded = collections.defaultdict(list)
    # The records deriving from each record (the reverse of a row's `of`).
    self.variants_of = collections.defaultdict(list)
    for key, row in self.names.items():
      for form in row['folded']:
        self.by_folded[form].append(key)
      if 'of' in row:
        self.variants_of[row['of']].append(key)
    self._closure = None
    self._combinations_at = {}
    self._ranks_used = None
    # An `or` entry is another name the source prints for the node's
    # position without choosing between them: its usage claim sits on an
    # `or` axis under the node, and its placement (`via: or`) beside it.
    self.or_usages = collections.defaultdict(list)
    self.or_names_at = collections.defaultdict(list)
    for claims in self.by_source.values():
      for claim in claims:
        if claim['kind'] == 'usage' and claim.get('axis') == 'or':
          node_path = Closure.owner_path(claim['path'])
          self.or_usages[claim['subject']].append((claim['source'], node_path, claim))
          self.or_names_at[(claim['source'], node_path)].append(claim['subject'])
    # The open forms compared with a taxon (`cf.`, `aff.`): for an open
    # record its links `{sign, taxon}`, for the taxon the open records
    # compared with it. A compared form is not the taxon, so only `history`
    # reads these.
    self.compared_links = collections.defaultdict(list)
    self.compared_with = collections.defaultdict(list)
    for claims in self.by_source.values():
      for claim in claims:
        if claim['kind'] == 'usage' and claim.get('compared'):
          link = claim['compared']
          if link not in self.compared_links[claim['subject']]:
            self.compared_links[claim['subject']].append(link)
          if claim['subject'] not in self.compared_with[link['taxon']]:
            self.compared_with[link['taxon']].append(claim['subject'])
    # The specimen claims by join key, and the printed runs ("GSC 25935–25961")
    # per holder, each as `(low, high, bare low, bare high, claim)`, so a
    # number inside a run is found beside the claims that cite it by number.
    # Every specimen has a key (`specimen_keys`: a join key, or one of the
    # claim's own for a specimen without a register); `same_as_edges` holds
    # the `sameAs` pairs in both directions, each with the claim that
    # states it.
    self.by_join_key = collections.defaultdict(list)
    self.by_specimen_key = collections.defaultdict(list)
    self.same_as_edges = collections.defaultdict(list)
    self.runs = collections.defaultdict(list)
    for claims in self.by_source.values():
      for claim in claims:
        if claim['kind'] == 'material' and claim.get('materialKind') == 'specimen':
          self._index_specimen(claim)
    self.resolver = Resolver(self)
    self.words = Words(self)

  def _index_specimen(self, claim):
    """File a specimen claim under each of its join keys and specimen
    keys, its `sameAs` pairs under both of their keys and, for each range
    pair, under the holder of the pair's endpoints. A claim whose numbers
    or labels the editor corrects is filed under both readings, so the
    number the paper prints and the number the editor reads each find it."""
    read = claim_as_read(claim)
    for view in (claim, read) if read is not claim else (claim,):
      for key in view.get('joinKeys') or ():
        if not any(filed is claim for filed in self.by_join_key[key]):
          self.by_join_key[key].append(claim)
      for key in specimen_keys(view, printed=True):
        if not any(filed is claim for filed in self.by_specimen_key[key]):
          self.by_specimen_key[key].append(claim)
      self._index_runs(claim, view)
    for link in claim.get('sameAsLinks') or ():
      self.same_as_edges[link['key']].append((link['targetKey'], claim))
      self.same_as_edges[link['targetKey']].append((link['key'], claim))

  def _index_runs(self, claim, view):
    """File `claim` under the holder of each range pair of `view`, the
    claim as printed or as read."""
    join_keys = view.get('joinKeys') or ()
    # The runs carry the numbers as written, for the words, and folded, to
    # compare.
    position = 0
    for number in view.get('numbers') or ():
      pair = number if isinstance(number, list) else [number]
      holders = join_keys[position : position + len(pair)]
      position += len(pair)
      if len(pair) != 2 or len(holders) != 2:
        continue
      holder = holders[0].split(':', 1)[0]
      pair = [str(end) for end in pair]
      run = (*pair, *map(fold, pair))
      # A run the correction leaves as printed is filed once.
      if not any(filed[4] is claim and filed[:4] == run for filed in self.runs[holder]):
        self.runs[holder].append((*run, claim))

  @property
  def closure(self):
    if self._closure is None:
      self._closure = Closure(self)
    return self._closure

  def source_year(self, source_key):
    row = self.sources.get(source_key)
    year = (row or {}).get('citation', {}).get('year')
    return year if year is not None else 9999

  def cite(self, source_key):
    row = self.sources.get(source_key)
    if row is None:
      return source_key
    return short_citation(row['citation'])

  def cite_work(self, claim, field):
    """The work a claim names under `field` ("by", "citesSource"), cited;
    "auctt." for an `auctt` authority given under `<field>Auctt`; the
    printed credit of a work with no record, given under `<field>Printed`,
    by its fields ("Ubaghs, 1978"); `None` when it names none of them.
    `citesSource` pairs with `citesAuctt`."""
    if claim.get(field):
      return self.cite(claim[field])
    stem = field.removesuffix('Source')
    if auctt := claim.get(stem + 'Auctt'):
      return blocks.auctt_words(auctt)
    return self.words.attribution_words(claim.get(stem + 'Printed') or {}) or None

  def name(self, key):
    """The record's name; an unnamed record's printed designation
    ("Rhenopyrgus sp. indet. 1") when it has one, else its key in
    brackets."""
    row = self.names.get(key) or {}
    return row.get('name') or row.get('designation') or f'[{key}]'

  def rank(self, key):
    return (self.names.get(key) or {}).get('rank')

  def _rank_of(self, key):
    return fold_rank(self.rank(key))

  def _node_claims(self, source_key, path):
    return self.at_path[source_key].get(path, [])

  def node_rank(self, source_key, path, record):
    """The rank the node at `path` places `record` at: its placement
    claim's `rank` (the word the tree writes, else the rank the record
    leaves implicit), the `rankAsPrinted` of the usage of a node with no
    placement claim (a root, a synonymy or `parents` entry, a `type`),
    else the rank the record leaves implicit (`unwritten_rank`). Only a
    claim whose subject is the record counts: a bracket's placement and a
    cladogram terminal's second usage sit at the same path as the node's
    own."""
    # A name printed beside the node's own has its claims on its `or` entry.
    paths = [path] + [
      use['path']
      for source, node_path, use in self.or_usages.get(record, ())
      if source == source_key and node_path == path
    ]
    for claim in (c for p in paths for c in self._node_claims(source_key, p)):
      if claim.get('subject') != record:
        continue
      if claim['kind'] == 'placement':
        return claim.get('rank')
      if claim['kind'] == 'usage' and 'rankAsPrinted' in claim:
        return claim['rankAsPrinted']
    return self.unwritten_rank(record)

  def unwritten_rank(self, key):
    """The rank a node that writes none places the record at
    (`ranks.unwritten_rank`): a genus or a species for a named record of
    those groups, whatever rank it was published at, else the record's."""
    row = self.names.get(key) or {}
    return unwritten_rank(row.get('rank'), named=row.get('name') is not None)

  def row_rank(self, key, claims):
    """The rank a table row gives a record. A named record of the genus
    or species group has the rank it was published at, and a row is one
    combination, so one use of the name: the row gives the one rank its
    claims place the record at ("Pyrgocystis (Rhenopyrgus)" a subgenus,
    "Rhenopyrgus" a genus). Any other record, and a row whose claims
    differ, gives the record's."""
    row, rank = self.names.get(key) or {}, self.rank(key)
    if row.get('name') is None or fold_rank(rank) not in GENUS_GROUP + SPECIES_GROUP:
      return rank
    ranks = {self.node_rank(c['source'], c['path'], key) for c in claims}
    return ranks.pop() if len(ranks) == 1 else rank

  def shown_rank(self, key):
    """The rank beside a record's name where no node is in view: a genus
    for a name published as a subgenus that some source uses as a genus,
    as `Words.display` shows it by the plain name; else the record's."""
    if self._rank_of(key) == 'subgenus' and 'genus' in self.ranks_used(key):
      return 'genus'
    return self.rank(key)

  def parent_rank(self, claim):
    """The rank the parent a placement claim names sits at, at the node
    above the claim's."""
    return self.node_rank(claim['source'], Closure.parent_path(claim), claim['parent'])

  def ranks_used(self, key):
    """The ranks, folded, at which any source uses a record: each
    placement's, and the rank a node with no placement writes."""
    if self._ranks_used is None:
      used = collections.defaultdict(set)
      for claims in self.by_source.values():
        for claim in claims:
          if claim['kind'] == 'placement':
            rank = claim.get('rank')
          elif claim['kind'] == 'usage':
            rank = claim.get('rankAsPrinted')
          else:
            continue
          if rank is not None:
            used[claim['subject']].add(fold_rank(rank))
      self._ranks_used = used
    return self._ranks_used.get(key, frozenset())

  def _node(self, source_key, path, depth):
    at = self._node_claims(source_key, path)
    usage = next(
      (c for c in at if c['kind'] == 'usage' and c.get('axis') in ('children', 'root')), None
    )
    placement = next((c for c in at if c['kind'] == 'placement' and not c.get('via')), None)
    acts = [c for c in at if c['kind'] == 'act']
    base = placement or usage
    if base is None:
      return None
    key = base['subject']
    flags = {f: True for f in _NODE_FLAGS if placement and placement.get(f)}
    for name in ('group', 'term', 'monophyly'):
      # The flags that carry their value: what the source prints or says.
      if base.get(name):
        flags[name] = base[name]
    for act in acts:
      if act['actKind'] in ('new', 'placeholder'):
        flags['new'] = True
    rank_word = self.node_rank(source_key, path, key)
    node = {
      'key': key,
      'name': self.names.get(key, {}).get('name'),
      'rank': self.rank(key),
      'depth': depth,
      'flags': flags,
      'claim': base['id'],
      'acts': [
        {
          'act': a['actKind'],
          'words': self.words.act_words(a),
          'inferred': bool(a.get('inferred')),
          **({'by': by} if (by := self.cite_work(a, 'by')) else {}),
        }
        for a in acts
      ],
      'actClaims': [a['id'] for a in acts],
    }
    if usage and usage.get('sensu'):
      node['sensu'] = usage['sensu']
    if usage and usage.get('compared'):
      # A cf. or aff. form: the source originates the form, not a new taxon.
      node['compared'] = usage['compared']['sign']
    if rank_word is None and 'rankAsPrinted' in base:
      # `rank: null`: the source places the taxon with no rank word.
      node['notRanked'] = True
    if rank_word:
      node['rankWord'] = rank_word[:1].upper() + rank_word[1:]
    also = self.or_names_at.get((source_key, path))
    if also:
      node['or'] = [self.name(k) for k in also]
    if base.get('placeholder'):
      node['placeholder'] = base['placeholder']
    if flags.get('new'):
      # The rank's abbreviation; the printed heading is the printed_forms tool's.
      node['newMark'] = blocks.new_mark(rank_word)
    label = self.words.display(key, source_key, path)
    if label and label != node['name']:
      node['label'] = label
    printed = (usage or {}).get('printed') or {}
    if printed.get('citedAs'):
      node['printed'] = printed['citedAs']
    if base.get('pages') is not None:
      node['pages'] = base['pages']
    return node

  def _children_paths(self, source_key, path):
    prefix = f'{path}/children/'
    found = []
    for candidate in self.at_path[source_key]:
      if candidate.startswith(prefix) and '/' not in candidate[len(prefix) :]:
        found.append(candidate)
    return sorted(found, key=lambda p: int(p.rsplit('/', 1)[1]))

  def _synonymy_entries(self, source_key, path):
    entries = []
    prefix = f'{path}/synonyms/'
    for candidate, claims in self.at_path[source_key].items():
      if not (candidate.startswith(prefix) and '/' not in candidate[len(prefix) :]):
        continue
      acceptance = next((c for c in claims if c['kind'] == 'acceptance'), None)
      if acceptance is None:
        continue
      cited = acceptance.get('citesSource')
      printed = acceptance.get('printed') or {}
      year = self.source_year(cited) if cited else printed.get('year')
      # A cited work with no record shows its attribution as printed, by field.
      cite = (
        self.cite_work(acceptance, 'citesSource') or self.words.attribution_words(printed) or None
      )
      subject = acceptance['subject']
      parents = acceptance.get('parents') or ()
      # The combination the entry cites the name in, each parent in the
      # place its rank gives it: "Pyrgocystis (Rhenopyrgus)".
      # An open form cited in its combination ("Gogia cf. longidactylus"):
      # the words of its key after the genus the parents give, which say
      # "var." themselves.
      row = self.names.get(subject) or {}
      open_form = row.get('placeholder') and not row.get('designation')
      parent_names = self.words.cited_chain_words(
        acceptance, None if open_form else self.node_rank(source_key, candidate, subject)
      )
      entries.append(
        blocks.list_entry(
          source=cited,
          cite=cite,
          year=year if year != 9999 else None,
          claim=acceptance['id'],
          page=acceptance.get('citedPages'),
          stance=acceptance['stance'],
          parents=parent_names or None,
          printed=printed.get('citedAs'),
          record=subject if not acceptance.get('ownName') else None,
          nudum=any(c['kind'] == 'act' and c['actKind'] == 'nomNudum' for c in claims) or None,
          lapsusFor=self.name(acceptance['lapsusFor']) if acceptance.get('lapsusFor') else None,
          # With an original combination the entry carries the bare epithet
          # (the parents supply the genus); without one, the cited name as the
          # combination the entry falls under; the heading's own name needs
          # neither.
          name=(
            (self.words._open_tail(subject, parents) if open_form else self.name(subject))
            if parents
            else None
            if acceptance.get('ownName')
            else self.words.display(subject, source_key, candidate)
          ),
        )
      )
    entries.sort(key=lambda e: (e.get('year') or 0, e.get('cite') or ''))
    return entries

  def _subtree(self, source_key, path, depth, max_depth, synonymy, lowest=None):
    node = self._node(source_key, path, depth)
    if node is None:
      return []
    against = _against_lowest(node, lowest)
    if against > 0:
      return []
    if synonymy:
      entries = self._synonymy_entries(source_key, path)
      if entries:
        node['synonymy'] = entries
    nodes = [node]
    if against < 0 and (max_depth is None or depth < max_depth):
      for child in self._children_paths(source_key, path):
        nodes += self._subtree(source_key, child, depth + 1, max_depth, synonymy, lowest)
    # The type as its own line under the taxon, as a Systematic Paleontology
    # section prints it, named as this source combines it: the taxon's own
    # `type` node first, else a child marked `isType`. It never replaces
    # the child's line.
    for type_path in [f'{path}/type', *self._children_paths(source_key, path)]:
      for claim in self._node_claims(source_key, type_path):
        if claim['kind'] == 'act' and claim.get('actKind') == 'type':
          node['typeSpecies'] = {
            'key': claim['subject'],
            'claim': claim['id'],
            'word': self.words.type_noun(claim['subject']).capitalize(),
            'label': self.words.display(claim['subject'], source_key, type_path),
            'inferred': bool(claim.get('inferred')),
          }
          # How it was fixed, and whether the editor inferred the method.
          if method := self.words.fixation_words(claim, note=False):
            node['typeSpecies']['method'] = method
          if 'fixation' in (claim.get('inferredFields') or ()):
            node['typeSpecies']['methodInferred'] = True
          break
      if node.get('typeSpecies'):
        break
    return nodes

  def _record_paths(self, source_key, record, trees=TAXONOMY):
    paths = []
    for claim in self.by_subject.get(record, ()):
      if claim['source'] != source_key or claim['kind'] != 'usage':
        continue
      if claim.get('axis') not in ('children', 'root') or claim.get('tree') not in trees:
        continue
      paths.append(claim['path'])
    # The node an `or` name belongs to counts as the name's own.
    for source, node_path, claim in self.or_usages.get(record, ()):
      if source == source_key and claim.get('tree') in trees and node_path not in paths:
        paths.append(node_path)
    return paths

  def _tree_roots(self, source_key, trees=TAXONOMY):
    """The root path of each tree a source prints, in printed order."""
    roots = []
    for path, claims in self.at_path[source_key].items():
      if '/' in path:
        continue
      if any(
        c['kind'] == 'usage' and c.get('axis') == 'root' and c.get('tree') in trees for c in claims
      ):
        roots.append(path)
    return sorted(roots, key=_path_order)

  def _branches(self, source_key, path, depth, matched, below, max_depth, synonymy, lowest=None):
    """The tree from `path` down, cut to the lines that lead to a matched
    path: a line above a match is the heading alone, and a match carries
    everything under it when `below` is set. `lowest` cuts every line, so
    one at that rank above a match ends the branch there."""
    if path in matched:
      if below:
        limit = None if max_depth is None else depth + max_depth
        return self._subtree(source_key, path, depth, limit, synonymy, lowest)
      node = self._node(source_key, path, depth)
      if node is None or _against_lowest(node, lowest) > 0:
        return []
      if synonymy and (entries := self._synonymy_entries(source_key, path)):
        node['synonymy'] = entries
      return [node]
    node = self._node(source_key, path, depth)
    against = _against_lowest(node, lowest) if node else -1
    if against > 0:
      return []
    nodes = [node] if node else []
    if against == 0:
      return nodes
    for child in self._children_paths(source_key, path):
      if any(m == child or m.startswith(child + '/') for m in matched):
        nodes += self._branches(
          source_key, child, depth + 1, matched, below, max_depth, synonymy, lowest
        )
    return nodes

  def contents(
    self,
    source=None,
    record=None,
    depth=None,
    synonymy=False,
    style='text',
    sources=None,
    records=None,
    filter='descendants',
    lowest=None,
  ):
    """What sources place under records, as each source prints it.

    `filter` says how much of a tree a matched record keeps: its
    `descendants` (the record and all below it), its `ancestors` (the line
    from the tree's root down to it), the `branch` (both), or `all` of the
    tree. A record under another matched record in the same tree is the
    other's, so the one nearest the root is the match. Records apart from
    each other are separate listings as `descendants`, and one tree cut to
    their branches otherwise. With no record, every tree of each source.

    `lowest` is the lowest rank shown, in any case: a taxon at that rank
    is printed without what is under it, and one at a rank below it is
    left out with all under it. A taxon at an informal rank or with no
    rank word has no place in the order, so it is printed and read
    through. It cuts every line of a tree, those above a record too."""
    if filter not in CONTENTS_FILTERS:
      raise ValueError(f'filter must be one of {", ".join(CONTENTS_FILTERS)}, not {filter!r}')
    sources = ([source] if source is not None else []) + list(sources or ())
    records = ([record] if record is not None else []) + list(records or ())
    sources = list(dict.fromkeys(self.resolver.source_keys(sources)))
    records = list(dict.fromkeys(self.resolver.keys(records)))
    if not sources and not records:
      raise ValueError('contents needs a record or a source')
    if records and filter == 'ancestors' and depth is not None:
      raise ValueError('depth counts the levels below a record; the ancestors filter prints none')
    if lowest is not None:
      formal = {fold_rank(r): r for r in RANKS if fold_rank(r) not in TABLE.informal}
      if fold_rank(lowest) not in formal:
        raise ValueError(f'lowest must be one of {", ".join(formal.values())}, not {lowest!r}')
      lowest = formal[fold_rank(lowest)]
    if not sources:
      sources = {
        c['source'] for r in records for c in self.by_subject.get(r, ()) if c['kind'] == 'usage'
      }
    sources = sorted(sources, key=lambda s: (self.source_year(s), s))
    result = []
    for source_key in sources:
      result += self._contents_of(source_key, records, filter, depth, synonymy, style, lowest)
    return result

  def _contents_of(self, source, records, filter, depth, synonymy, style, lowest=None):
    extra = {'cite': self.cite(source), 'year': self.source_year(source)}

    def block(nodes, parameters, root):
      made = blocks.classification(
        nodes,
        {'source': source, **parameters, 'depth': depth, 'lowest': lowest, 'synonymy': synonymy},
        source=source,
        root=root,
        extra=extra,
      )
      return _with_style(made, style)

    result = []
    if not records:
      for path in self._tree_roots(source):
        nodes = self._subtree(source, path, 0, depth, synonymy, lowest)
        if nodes:
          parameters = {'records': [], 'filter': 'all', 'path': path}
          result.append(block(nodes, parameters, nodes[0]['key']))
      return result
    # Each matched path with the record that matched it; a path under
    # another matched path belongs to that one.
    record_at = {}
    for record in records:
      for path in self._record_paths(source, record):
        record_at.setdefault(path, record)
    matched = sorted(
      (p for p in record_at if not any(p.startswith(q + '/') for q in record_at)),
      key=_path_order,
    )
    if filter == 'descendants':
      for path in matched:
        nodes = self._subtree(source, path, 0, depth, synonymy, lowest)
        if nodes:
          result.append(block(nodes, {'record': record_at[path], 'path': path}, record_at[path]))
      return result
    by_tree = collections.defaultdict(list)
    for path in matched:
      by_tree[path.split('/', 1)[0]].append(path)
    for root, paths in by_tree.items():
      if filter == 'all':
        nodes = self._subtree(source, root, 0, depth, synonymy, lowest)
      else:
        nodes = self._branches(
          source, root, 0, set(paths), filter == 'branch', depth, synonymy, lowest
        )
      if nodes:
        parameters = {
          'records': list(dict.fromkeys(record_at[p] for p in paths)),
          'filter': filter,
          'path': root,
        }
        result.append(block(nodes, parameters, nodes[0]['key']))
    return result

  def placements(
    self,
    records,
    sources=None,
    years=None,
    include_variants=True,
    include_synonyms=True,
    trees=None,
    style='text',
  ):
    """Where each source places each record: rows records, columns sources
    in year order, cells the parent (and its rank)."""
    records = self.resolver.keys(records)
    sources = self.resolver.source_keys(sources) if sources else sources
    trees = tuple(trees) if trees else TAXONOMY
    closure = self.closure
    rows_keys = closure.expand(list(records), include_variants)
    if include_synonyms:
      for key in list(rows_keys):
        for claim in closure.accepted_under.get(key, ()):
          if claim['subject'] not in rows_keys:
            rows_keys.append(claim['subject'])
    cells = collections.defaultdict(lambda: collections.defaultdict(list))
    row_claims = collections.defaultdict(list)
    column_sources = set()
    for key in rows_keys:
      for claim in closure.placements_of.get(key, ()):
        if not closure._wanted(claim, trees, years):
          continue
        if sources and claim['source'] not in sources:
          continue
        parent = claim.get('parent')
        parent_path = closure.parent_path(claim)
        value = (
          self.words.display(parent, claim['source'], parent_path) if parent else '(unnamed group)'
        )
        if claim.get('provisional'):
          value = '? ' + value
        if claim.get('questionable'):
          value += ' ?'
        if claim.get('via') == 'type':
          value += ' ' + self.words.type_mark(key)
        # Every claim at the node rides with the cell: the usage, the acts,
        # a rejection, which the cell also shows. A name printed beside the
        # node's own (`via: or`) shares the node's.
        at = self._node_claims(claim['source'], claim['path'])
        if claim.get('via') == 'or':
          at = at + self._node_claims(claim['source'], Closure.node_path(claim))
        for c in at:
          if c['kind'] == 'rejection' and c.get('declinedParent'):
            value += f'; not {self.words.display(c["declinedParent"])}'
        # A species recombined is a different name: one row per combination.
        row_label = self.words.display(key, claim['source'], claim['path'])
        cells[(key, row_label)][claim['source']].append(
          {
            'value': value,
            'key': parent,
            'claim': claim['id'],
            'claims': sorted({c['id'] for c in at}),
            'rank': claim.get('rank'),
          }
        )
        row_claims[(key, row_label)].append(claim)
        column_sources.add(claim['source'])
    columns_keys = sorted(column_sources, key=lambda s: (self.source_year(s), s))
    columns = [{'name': 'record', 'kind': 'record'}, {'name': 'rank', 'kind': 'rank'}] + [
      {'name': self.cite(s), 'kind': 'source', 'source': s} for s in columns_keys
    ]
    rows = []
    for key in rows_keys:
      labels = [label for (k, label) in cells if k == key]
      for row_label in sorted(
        labels, key=lambda name: min(self.source_year(s) for s in cells[(key, name)])
      ):
        rank = self.row_rank(key, row_claims[(key, row_label)])
        row_cells = [[{'value': row_label, 'key': key}], [{'value': rank or ''}]]
        for s in columns_keys:
          row_cells.append(cells[(key, row_label)].get(s, []))
        rows.append({'cells': row_cells, 'record': key, 'combination': row_label})
    schemes = closure.schemes(list(records), include_variants, trees, years)
    parameters = {
      'records': list(records),
      'sources': sources,
      'years': years,
      'include_variants': include_variants,
      'include_synonyms': include_synonyms,
      'trees': list(trees),
    }
    block = blocks.table(
      columns,
      rows,
      parameters,
      decorations={'schemes': self.words.scheme_lines(schemes)} if schemes else None,
      title='Placements by source',
      extra={'schemes': schemes, 'sourceKeys': columns_keys},
    )
    return _with_style(block, style)

  def descendants(
    self,
    records,
    include_synonyms=True,
    include_variants=True,
    trees=None,
    years=None,
    style='text',
  ):
    records = self.resolver.keys(records)
    trees = tuple(trees) if trees else TAXONOMY
    found = self.closure.descendants(
      list(records), include_synonyms, include_variants, trees, years
    )
    rows = []
    for key in sorted(found, key=lambda k: (rank_order(self.rank(k)), self.name(k))):
      # One row per combination: a species recombined is a different name.
      by_label = {}
      for via in found[key]:
        claim = self.by_id.get(via.get('claim'))
        if claim is not None and 'parent' in via:
          label = self.words.display(key, claim['source'], claim['path'])
        elif claim is not None and 'synonymOf' in via:
          label = self.words.display(key, claim['source'], claim['path'])
        else:
          label = self.words.display(key)
        by_label.setdefault(label, []).append(via)
      for label, vias in sorted(
        by_label.items(), key=lambda kv: (min((v.get('year', 0) for v in kv[1]), default=0), kv[0])
      ):
        how = []
        for via in vias:
          if 'parent' in via:
            claim = self.by_id[via['claim']]
            parent_path = self.closure.parent_path(claim)
            above = self.closure.by_path[via['source']].get(parent_path) or {}
            if above.get('or') and via['parent'] in (above['subject'], *above['or']):
              # A position with several names reads with all of them,
              # whichever of them the record was reached under.
              under = self._joint_label(via['source'], parent_path)
            else:
              under = self.words.display(via['parent'], via['source'], parent_path)
            if via.get('via') == 'type':
              under += ' ' + self.words.type_mark(key)
            how.append(
              {
                'value': f'{self.cite(via["source"])}: under {under}',
                'claim': via['claim'],
                'source': via['source'],
              }
            )
          elif 'synonymOf' in via:
            # The senior name as that source combines it.
            claim = self.by_id[via['claim']]
            senior = self.words.display(
              via['synonymOf'], via['source'], Closure.owner_path(claim['path'])
            )
            how.append(
              {
                'value': f'{self.cite(via["source"])}: synonym of {senior}',
                'claim': via['claim'],
                'source': via['source'],
              }
            )
          else:
            how.append({'value': self.words.variant_words(key, via['variantOf'])})
        placed = [self.by_id[v['claim']] for v in vias if v.get('claim') in self.by_id]
        rows.append(
          {
            'cells': [
              [{'value': label, 'key': key}],
              [{'value': self.row_rank(key, placed) or ''}],
              how,
              [{'value': len({v['source'] for v in vias if 'source' in v})}],
            ],
            'record': key,
            'combination': label,
          }
        )
    parameters = {
      'records': list(records),
      'include_synonyms': include_synonyms,
      'include_variants': include_variants,
      'trees': list(trees),
      'years': years,
    }
    block = blocks.table(
      [
        {'name': 'record', 'kind': 'record'},
        {'name': 'rank', 'kind': 'rank'},
        {'name': 'placed by', 'kind': 'text'},
        {'name': 'sources', 'kind': 'count'},
      ],
      rows,
      parameters,
      title='Placed under ' + ', '.join(self.words.display(r) for r in records),
      extra={'found': found},
    )
    return _with_style(block, style)

  def _chain_entry(self, chain, nodes=None):
    source_key = chain['source']
    nodes = chain['nodes'] if nodes is None else nodes
    shown = []
    for n in nodes:
      shown.append(
        {
          'key': n['key'],
          # A position with several names reads with all of them.
          'label': self._joint_label(source_key, n['nodePath'])
          if n.get('or')
          else self.words.display(n['key'], source_key, n['path']),
          **({'or': n['or']} if n.get('or') else {}),
          'rank': self.node_rank(source_key, n['path'], n['key']),
          'kind': 'placeholder' if n['placeholder'] else 'placement',
          'alternatives': [self.words.display(a) for a in n['alternatives']],
          'provisional': n['provisional'],
          'questionable': n['questionable'],
          **{k: n[k] for k in ('group', 'term', 'monophyly') if n.get(k)},
          **({'mutable': True} if n.get('mutable') else {}),
          **(
            {'via': 'type', 'mark': self.words.type_mark(n['key'])}
            if n.get('via') == 'type'
            else {}
          ),
        }
      )
    last = chain['nodes'][-1]
    claims = [n['claim'] for n in nodes if n.get('claim')]
    claims += [c['id'] for c in self._node_claims(source_key, last['path'])]
    if last.get('or'):
      claims += [c['id'] for c in self._node_claims(source_key, last['nodePath'])]
    return {
      'source': source_key,
      'cite': self.cite(source_key),
      'authors': self.words.authors(source_key),
      'year': chain['year'],
      'chain': shown,
      'claims': sorted(set(claims)),
    }

  def _joint_label(self, source_key, path):
    """The names a source prints for the position at `path`, the node's
    own first as the file writes it: "Pentacrinites or Pentacrinus"."""
    own = self.closure.by_path[source_key][path]['subject']
    words = self.words.display(own, source_key, path)
    also = self.or_names_at.get((source_key, path), ())
    return ' or '.join([words, *(self.name(k) for k in also)])

  def _chains(self, keys, trees, years):
    """The chains above each of `keys`, one per position: a position the
    source prints several of the keys for gives one chain."""
    seen = set()
    for key in keys:
      for chain in self.closure.chains_of(key, trees, years):
        last = chain['nodes'][-1]
        position = (chain['source'], last.get('nodePath', last['path']))
        if position not in seen:
          seen.add(position)
          yield chain

  def _chain_decorations(self, entries, first_last=False):
    sources = sorted({e['source'] for e in entries}, key=lambda s: (self.source_year(s), s))
    if not sources:
      return {}
    sets = {self.closure.coauthor_set(s) for s in sources}
    years = years_span(self.source_year(sources[0]), self.source_year(sources[-1]))
    deco = {
      'measure': (
        f'{len(sources)} paper{"s" if len(sources) != 1 else ""}, '
        f'{len(sets)} co-author set{"s" if len(sets) != 1 else ""}, {years}'
      )
    }
    if first_last:
      deco['span'] = f'first {self.cite(sources[0])}, last {self.cite(sources[-1])}'
    return deco

  def ancestors(self, records, include_variants=True, trees=None, years=None, style='text'):
    """Every source's chain of taxa above the records, one line per
    source, top down."""
    raw = list(records)
    records = self.resolver.keys(records)
    trees = tuple(trees) if trees else TAXONOMY
    closure = self.closure
    entries = []
    for chain in self._chains(closure.expand(list(records), include_variants), trees, years):
      entries.append(self._chain_entry(chain))
    entries.sort(key=lambda e: (e['year'], e['source']))
    parameters = {
      'records': list(records),
      'include_variants': include_variants,
      'trees': list(trees),
      'years': years,
    }
    title = 'Above ' + ', '.join(
      self.words.heading(k, self.words.asked(r, k)) for r, k in zip(raw, records, strict=True)
    )
    block = blocks.chains(
      entries, parameters, title=title, decorations=self._chain_decorations(entries)
    )
    return _with_style(block, style)

  def placed_under(
    self, record, parent, include_variants=True, trees=None, years=None, style='text'
  ):
    """The sources that place a record under a higher taxon, directly or
    through intermediates, in year order, each with the taxa between;
    first and last stated."""
    raw_record, raw_parent = record, parent
    record, parent = self.resolver.key(record), self.resolver.key(parent)
    trees = tuple(trees) if trees else TAXONOMY
    closure = self.closure
    parents = set(closure.expand([parent], include_variants))
    entries = []
    for chain in self._chains(closure.expand([record], include_variants), trees, years):
      # A position printed under several names is under each of them.
      index = next(
        (
          i
          for i, n in enumerate(chain['nodes'])
          if n['key'] in parents or parents.intersection(n.get('or', ()))
        ),
        None,
      )
      if index is None:
        continue
      entries.append(self._chain_entry(chain, chain['nodes'][index + 1 :]))
    entries.sort(key=lambda e: (e['year'], e['source']))
    parameters = {
      'record': record,
      'parent': parent,
      'include_variants': include_variants,
      'trees': list(trees),
      'years': years,
    }
    title = (
      f'{self.words.heading(record, self.words.asked(raw_record, record))} under '
      f'{self.words.heading(parent, self.words.asked(raw_parent, parent))}'
    )
    block = blocks.chains(
      entries,
      parameters,
      title=title,
      decorations=self._chain_decorations(entries, first_last=True),
    )
    return _with_style(block, style)

  def _unlisted_type(self, usage):
    """Whether a usage claim is of a `type` node whose record the node it
    types does not also list as a child."""
    return usage.get('axis') == 'type' and any(
      c['kind'] == 'act' and c.get('actKind') == 'type' and c.get('listed') is False
      for c in self._node_claims(usage['source'], usage['path'])
    )

  def _position_above(self, source_key, path):
    """The taxon a node sits under, above what its combination already
    says: for a species the parent of its genus, for a subgenus the
    parent of the genus, otherwise the parent. None when the source's
    tree stops there."""
    closure = self.closure
    claim = closure.by_path[source_key].get(path)
    if claim is None:
      return None
    inside = set(self.words.combination(source_key, path).get('keys') or ())
    current = claim
    while current is not None and current.get('parent') in inside:
      current = closure.parent_claim(source_key, current)
    if current is None or not current.get('parent'):
      return None
    parent_path = closure.parent_path(current)
    words = self.words.display(current['parent'], source_key, parent_path)
    if current.get('provisional'):
      words += ' (provisional)'
    if current.get('questionable'):
      words += ' (questionable)'
    if current.get('mutable'):
      words += ' (sedis mutabilis)'
    return {'key': current['parent'], 'words': words, 'claim': current['id']}

  @staticmethod
  def _compared_sign(compared, record, at):
    """The sign (`cf`, `aff`) a compared form's line carries: the node's own
    link when it is one of the links the history covers, else the record's
    first."""
    links = compared.get(record)
    if not links:
      return None
    own = next((c['compared'] for c in at if c['kind'] == 'usage' and c.get('compared')), None)
    return (own if own in links else links[0])['sign']

  def history(
    self, record, include_related=True, synonymy=False, trees=None, years=None, style='text'
  ):
    """One line per source in year order: the name as the source uses
    it, its position above what the combination says, the acts in
    words, the page; with synonymy, each source's synonymy entries. The
    measurement is the heading."""
    raw = record
    record = self.resolver.key(record)
    trees = tuple(trees) if trees else TAXONOMY
    closure = self.closure
    keys = closure.expand([record], include_related)
    # The open forms compared with the name or its related records are
    # listed under their own names, each line marked with its sign.
    compared = {}
    if include_related:
      for key in keys:
        for open_key in self.compared_with.get(key, ()):
          if open_key not in keys:
            found = [link for link in self.compared_links[open_key] if link['taxon'] == key]
            compared.setdefault(open_key, []).extend(found)
    by_source = collections.defaultdict(list)
    for key in [*keys, *compared]:
      for claim in self.by_subject.get(key, ()):
        if claim.get('tree') in trees and in_years(self.source_year(claim['source']), years):
          by_source[claim['source']].append(claim)
    heading = self.words.heading(record, self.words.asked(raw, record))
    entries = []
    for source_key in sorted(by_source, key=lambda s: (self.source_year(s), s)):
      claims = by_source[source_key]
      uses = [c for c in claims if c['kind'] == 'usage' and c.get('axis') in ('children', 'root')]
      primary = bool(uses)
      # A name the source cites only as a type, in the combination it cites
      # it in, is a use of its own; a type the taxon also lists is the
      # child's use.
      uses += [c for c in claims if c['kind'] == 'usage' and self._unlisted_type(c)]
      # An `or` name is used at the node it belongs to; when the node's own
      # name is also in the history the two share one line.
      node_paths = {c['path'] for c in uses}
      uses += [
        dict(c, path=Closure.owner_path(c['path']), ownPath=c['path'])
        for c in claims
        if c['kind'] == 'usage'
        and c.get('axis') == 'or'
        and Closure.owner_path(c['path']) not in node_paths
      ]
      if uses:
        for use in uses:
          path = use['path']
          at = self._node_claims(source_key, path)
          # An `or` name on a line of its own reads with its own acts: the
          # node's acts are of the node's name.
          own = self._node_claims(source_key, use['ownPath']) if 'ownPath' in use else at
          words = self.words.display(use['subject'], source_key, path)
          also = [k for k in self.or_names_at.get((source_key, path), ()) if k != use['subject']]
          if also and use.get('axis') != 'or':
            words += ' or ' + ' or '.join(self.name(k) for k in also)
          position = self._position_above(source_key, path)
          if position:
            words += f', in {position["words"]}'
          acts = [self.words.act_words(c) for c in own if c['kind'] == 'act']
          if own is not at:
            at = [*at, *own]
          # A type the taxon also lists: the statement sits on the taxon's
          # `type` node and belongs on the line of the child it names.
          stated = [
            c
            for c in self._node_claims(source_key, f'{Closure.parent_path(use)}/type')
            if c['kind'] == 'act' and c.get('listed') and c['subject'] == use['subject']
          ]
          if use.get('axis') == 'children' and stated:
            acts += [self.words.act_words(c) for c in stated]
            at = [*at, *stated]
          acts += [self.words.claim_words(c) for c in at if c['kind'] == 'rejection']
          if acts:
            words += '; ' + '; '.join(acts)
          if any(c['kind'] == 'placement' and c.get('via') == 'type' for c in at):
            words += ' ' + self.words.type_mark(use['subject'])
          entry = {
            'year': self.source_year(source_key),
            'source': source_key,
            'cite': self.cite(source_key),
            'authors': self.words.authors(source_key),
            'record': use['subject'],
            'line': words,
            'page': use.get('pages'),
            'claims': sorted({c['id'] for c in at}),
          }
          if sign := self._compared_sign(compared, use['subject'], at):
            entry['compared'] = sign
          if synonymy:
            found = self._synonymy_entries(source_key, path)
            if found:
              entry['synonymy'] = found
          entries.append(entry)
      if not primary:
        # A source that only cites the name, in a synonymy.
        for c in claims:
          if c['kind'] != 'acceptance':
            continue
          under = c.get('under')
          under_path = Closure.owner_path(c['path'])
          words = self.words.display(c['subject'], source_key, c['path'])
          if c.get('lapsusFor'):
            intended = self.words.display(c['lapsusFor'], source_key, under_path)
            words += f', cited in error for {intended}'
          elif under:
            words += f', cited as a synonym of {self.words.display(under, source_key, under_path)}'
          entry = {
            'year': self.source_year(source_key),
            'source': source_key,
            'cite': self.cite(source_key),
            'authors': self.words.authors(source_key),
            'record': c['subject'],
            'line': words,
            'page': c.get('citedPages'),
            'claims': [c['id']],
          }
          at = self._node_claims(source_key, c['path'])
          if sign := self._compared_sign(compared, c['subject'], at):
            entry['compared'] = sign
          entries.append(entry)
    m = closure.measurement(record, include_related, trees, years)
    deco = {}
    if m['papers']:
      sets = len(m['coauthorSets'])
      span = years_span(self.source_year(m['sources'][0]), self.source_year(m['sources'][-1]))
      deco['measure'] = (
        f'{m["papers"]} paper{"s" if m["papers"] != 1 else ""}, '
        f'{sets} co-author set{"s" if sets != 1 else ""}, {span}'
      )
    ranks = self.words.rank_lines(m)
    if ranks:
      deco['ranks'] = ranks
    positions = self.words.position_lines(m)
    if positions:
      deco['positions'] = positions
    parameters = {
      'record': record,
      'include_related': include_related,
      'synonymy': synonymy,
      'trees': list(trees),
      'years': years,
    }
    block = blocks.timeline(
      entries, parameters, title=heading, decorations=deco, extra={'measurement': m}
    )
    return _with_style(block, style)

  def synonymy(self, record, source=None, style='text'):
    """The synonymy a source gives under a record, as a list; every source
    with one when no source is named."""
    record, source = self.resolver.key(record), self.resolver.source_key(source)
    out = []
    sources = (
      [source]
      if source
      else sorted(
        {c['source'] for c in self.by_subject.get(record, ()) if c['kind'] == 'usage'},
        key=lambda s: (self.source_year(s), s),
      )
    )
    for source_key in sources:
      for path in self._record_paths(source_key, record):
        entries = self._synonymy_entries(source_key, path)
        if not entries:
          # A source that was named and printed none, the auditor says so.
          absence = next(
            (
              c
              for c in self.at_path[source_key].get(path, ())
              if c['kind'] == 'absence' and c['absenceOf'] == 'synonymy'
            ),
            None,
          )
          if source and absence is not None:
            block = blocks.statement(
              'none',
              {
                'cite': self.cite(source_key),
                'source': source_key,
                'what': 'synonymy',
                'about': self.words.display(record, source_key, path),
                'page': absence.get('pages'),
              },
              {'record': record, 'source': source_key, 'path': path},
              claims=[absence['id']],
            )
            out.append(_with_style(block, style))
          continue
        rank = self.node_rank(source_key, path, record)
        block = blocks.listing(
          {
            'key': record,
            'name': self.words.display(record, source_key, path),
            'rank': None if fold_rank(rank) in SPECIES_GROUP else rank,
          },
          entries,
          {'record': record, 'source': source_key, 'path': path},
          kind='synonymy',
          extra={'source': source_key, 'cite': self.cite(source_key)},
        )
        out.append(_with_style(block, style))
    return out

  def _node_page(self, source_key, path):
    """The page a node's own usage claim carries, if it has one."""
    for claim in self._node_claims(source_key, path):
      if claim['kind'] == 'usage' and claim.get('axis') in ('children', 'root'):
        return claim.get('pages')
    return None

  def _type_statements(self, source_key, path):
    """The ids of the node's type statement: the act claim of its `type`
    node, else that of a child marked `isType`."""
    at_path = self.at_path[source_key]
    own = [
      c['id']
      for c in at_path.get(f'{path}/type', ())
      if c['kind'] == 'act' and c['actKind'] == 'type'
    ]
    if own:
      return own
    prefix = f'{path}/children/'
    return [
      c['id']
      for candidate, claims in at_path.items()
      if candidate.startswith(prefix) and candidate[len(prefix) :].isdigit()
      for c in claims
      if c['kind'] == 'act' and c['actKind'] == 'type'
    ]

  def _children_placements(self, source_key, path):
    """The ids of the placement claims of the node's `children` nodes."""
    return [
      c['id']
      for child in self._children_paths(source_key, path)
      for c in self._node_claims(source_key, child)
      if c['kind'] == 'placement' and not c.get('via')
    ]

  def _node_content(self, source_key, record, path):
    """What a source gives at one node, per content kind: entered (with the
    count and the claims it rests on), none printed (the auditor's `absence`
    claim, or a source coverage that leaves nothing to enter), or not
    entered, the node at the rank it sits at (`node_rank`). Above species rank the specimens and
    figures rows appear only
    when the node carries something of the kind, and the type row appears
    for a genus or subgenus, and at any other rank only with a type
    statement or a `types` absence. The members row appears for a named
    node above the species level (genus and subgenus included), and at
    species level only with children entered or a `skeleton` absence."""
    at = self._node_claims(source_key, path)
    coverage = self.sources[source_key].get('coverage') or {}
    rank = fold_rank(self.node_rank(source_key, path, record))
    placeholder = (self.names.get(record) or {}).get('placeholder')
    species_level = rank in SPECIES_GROUP
    # A placeholder (an unnamed or open genus) has no type to state.
    genus_level = rank in GENUS_GROUP and not placeholder
    # A placeholder (an unnamed or open taxon) has no members of its own.
    above_species = rank not in SPECIES_GROUP and not placeholder
    rows = []
    for label, material_kinds, absence_of, coverage_kind in _NODE_CONTENT:
      if material_kinds is None:
        ids = [e['claim'] for e in self._synonymy_entries(source_key, path)]
        incomplete = False
      elif material_kinds == 'type':
        ids = self._type_statements(source_key, path)
        incomplete = False
      elif material_kinds == 'children':
        ids = self._children_placements(source_key, path)
        incomplete = False
      else:
        found = [
          c for c in at if c['kind'] == 'material' and c.get('materialKind') in material_kinds
        ]
        ids = [c['id'] for c in found]
        incomplete = label == 'specimens' and any(c.get('listComplete') is False for c in found)
      absence = [c['id'] for c in at if c['kind'] == 'absence' and c['absenceOf'] == absence_of]
      if ids:
        text = f'{len(ids)} entered' + (' (list incomplete)' if incomplete else '')
        row = {'state': 'entered', 'basis': 'claims', 'count': len(ids), 'claims': ids}
      elif absence:
        text = 'none printed'
        row = {'state': 'none', 'basis': 'null', 'count': None, 'claims': absence}
      elif label in _SPECIES_LEVEL_CONTENT and not species_level:
        continue
      elif label in _GENUS_LEVEL_CONTENT and not genus_level:
        continue
      elif label in _ABOVE_SPECIES_CONTENT and not above_species:
        continue
      elif coverage.get(coverage_kind) in ('na', 'all'):
        # The source prints none anywhere, or enters all it prints of the kind.
        text = 'none printed'
        row = {'state': 'none', 'basis': 'coverage', 'count': None, 'claims': []}
      else:
        text = 'not entered'
        row = {'state': 'notEntered', 'basis': 'coverage', 'count': None, 'claims': []}
      rows.append({'kind': label, 'text': text, **row})
    return rows

  def statements(self, record, source=None, kind=None, act_kind=None, style='text'):
    """Every statement the corpus holds about one record, in publication
    order, each as a sentence."""
    if kind is not None and kind not in STATEMENT_KINDS:
      raise ValueError(f'kind must be one of {", ".join(STATEMENT_KINDS)}, not {kind!r}')
    if act_kind is not None and act_kind not in ACT_KINDS:
      raise ValueError(f'act_kind must be one of {", ".join(ACT_KINDS)}, not {act_kind!r}')
    raw = record
    record, source = self.resolver.key(record), self.resolver.source_key(source)
    claims = self.by_subject.get(record, [])
    if source is not None:
      claims = [c for c in claims if c['source'] == source]
    if kind is not None:
      if kind in _MATERIAL_KINDS:
        # Material kinds a reader asks for by name; `occurrences` covers a
        # node's occurrences and its distribution `ranges` alike.
        material_kinds = _MATERIAL_KINDS[kind]
        claims = [
          c for c in claims if c['kind'] == 'material' and c.get('materialKind') in material_kinds
        ]
      else:
        claims = [c for c in claims if c['kind'] == kind]
      # The auditor's "none printed" for the kinds asked for goes with them.
      claims += [
        c
        for c in self.by_subject.get(record, ())
        if c['kind'] == 'absence'
        and c['absenceOf'] in _ABSENCE_OF_KIND.get(kind, ())
        and (source is None or c['source'] == source)
      ]
    if act_kind is not None:
      # The `types` absence is the statement that no type is printed, so it
      # answers a question about the `type` act.
      claims = [
        c
        for c in claims
        if c.get('actKind') == act_kind
        or act_kind == 'type'
        and c['kind'] == 'absence'
        and c['absenceOf'] == 'types'
      ]
    claims = sorted(claims, key=lambda c: (self.source_year(c['source']), c['source'], c['path']))
    heading = self.words.heading(record, self.words.asked(raw, record))
    parameters = {'record': record, 'source': source, 'kind': kind, 'act_kind': act_kind}
    paths = self._record_paths(source, record) if source is not None and kind == 'absence' else []
    if paths:
      # What the source gives for the record per kind of content: the
      # absences are the auditor's, read beside the counts.
      cite = self.cite(source)
      content, rows = [], []
      for path in paths:
        page = self._node_page(source, path)
        node_rows = self._node_content(source, record, path)
        content.append(
          {
            'path': path,
            'page': page,
            'rows': [{k: r[k] for k in ('kind', 'state', 'basis', 'count')} for r in node_rows],
          }
        )
        group = None
        if len(paths) > 1:
          group = self.words.display(record, source, path)
          group += f' ({pages_text(page)})' if page is not None else ''
        for r in node_rows:
          state = {'value': r['text']}
          if r['claims']:
            state['claims'] = r['claims']
          row = {'cells': [[{'value': r['kind']}], [state]]}
          if group is not None:
            row['group'] = group
          rows.append(row)
      title = f'{heading} in {cite}'
      if len(paths) == 1 and content[0]['page'] is not None:
        title += f' ({pages_text(content[0]["page"])})'
      block = blocks.table(
        [{'name': 'kind', 'kind': 'text'}, {'name': 'state', 'kind': 'text'}],
        rows,
        parameters,
        title=title,
        extra={'source': source, 'cite': cite, 'content': content},
      )
      return _with_style(block, style)
    entries = []
    for c in claims:
      page = c.get('pages')
      if page is None and c.get('citedPages') is not None:
        page = f'cited p. {c["citedPages"]}'
      as_used = self.words.display(record, c['source'], c['path'])
      entries.append(
        blocks.list_entry(
          source=c['source'],
          cite=self.cite(c['source']),
          year=self.source_year(c['source']),
          claim=c['id'],
          page=page,
          kind=c['kind'],
          sentence=self.words.claim_words(c),
          # The name as this source uses it, when it is not the heading's.
          name=as_used if not heading.startswith(as_used) else None,
          authors=self.words.authors(c['source']),
          printed='editor' if c.get('inferred') else None,
        )
      )
    if not entries and source is not None:
      # Nothing of that kind about the record in that source: the answer
      # is the source's coverage of the kind, the gap block, not an
      # empty list a reader could take for a finished answer.
      coverage_kind = _COVERAGE_OF_KIND.get(kind, 'skeleton')
      if act_kind == 'new' or kind == 'act' and act_kind is None:
        coverage_kind = 'newTaxa'
      gap = self.gap(source, coverage_kind, style='json')
      fields, params = (
        dict(gap['fields']),
        {**parameters, **gap['parameters'], 'statement_kind': kind},
      )
      if gap['kind'] == 'gap':
        fields['about'] = heading
        if any(c['source'] == source for c in self.by_subject.get(record, ())):
          # The record is in the source, only not under this kind.
          fields['aboutOther'] = True
      if gap['kind'] == 'gap' and kind is None and act_kind is None and fields.get('entered'):
        # No kind asked: the record's statements may lie in any kind of the
        # source not yet entered, so the gap names every such kind. The
        # effective map says which kinds are worth naming.
        effective = self.sources[source]['coverage']
        also = [
          {
            'kind': k,
            'what': COVERAGE_WORDS[k],
            'plural': k in PLURAL_KINDS,
            'declared': effective[k],
          }
          for k in COVERAGE_WORDS
          if k != coverage_kind and effective.get(k) in ('none', 'partly')
        ]
        if also:
          fields['also'] = also
          params['also_kinds'] = [a['kind'] for a in also]
      # The gap's own parameters name the coverage kind; the query's ride beside.
      gap = blocks.statement(gap['kind'], fields, params)
      return _with_style(gap, style)
    block = blocks.listing({'key': record, 'name': heading}, entries, parameters, kind='statements')
    return _with_style(block, style)

  def _unfound_specimen(self, number, repository, candidates=None):
    """The `absent` statement for a specimen no source mentions (or, with
    `candidates`, whose prefix several repositories claim)."""
    fields = {'name': f'the specimen {number}'}
    if candidates:
      fields['candidates'] = list(candidates)
    return blocks.statement('absent', fields, {'number': number, 'repository': repository})

  def _unfound_label(self, source_key, label):
    """The `absent` statement for a source with no specimen of that label."""
    fields = {'name': f'the specimen "{label}" of {self.cite(source_key)}'}
    return blocks.statement('absent', fields, {'source': source_key, 'label': label})

  def _same_specimen(self, keys):
    """`{specimen key: carrier}` for `keys` and every key a `sameAs` pair
    ties to one of them, directly or through a chain, nearest first: the
    carrier is the claim whose link first reached the key, `None` for the
    keys given."""
    carriers = dict.fromkeys(keys)
    queue = collections.deque(carriers)
    while queue:
      key = queue.popleft()
      for other, carrier in self.same_as_edges.get(key, ()):
        if other not in carriers:
          carriers[other] = carrier
          queue.append(other)
    return carriers

  def _specimen_rows(self, keys):
    """The claims that cite the specimen `keys` stand for, as `{claim id:
    (claim, key, carrier, runs)}`: every claim carrying one of the keys of
    `_same_specimen`, or printing a run that holds one of its join keys
    (`runs`, each `[low, high]` as printed). `key` is the claim's own
    specimen among them and `carrier` the claim whose `sameAs` link reached
    it, `None` for a claim found by the keys asked for."""
    rows = {}
    for key, carrier in self._same_specimen(keys).items():
      for claim in self.by_specimen_key.get(key, ()):
        rows.setdefault(claim['id'], (claim, key, carrier, []))
      holder, _, bare = key.partition(':')
      for low, high, bare_low, bare_high, claim in self.runs.get(holder, ()):
        if in_run(bare, bare_low, bare_high):
          rows.setdefault(claim['id'], (claim, key, carrier, []))[3].append([low, high])
    return rows

  def specimen_history(self, number=None, repository=None, source=None, label=None, style='text'):
    """Every citation of one specimen, one line per claim in year order,
    asked for by catalog number or, for a specimen with no number, by
    source and label. The number is split by `split_typed_number` (or, with
    `repository`, a register named as `repository_key` accepts, as that
    entry's own number) and meets the
    claims' join keys; a number inside a printed run ("GSC 25935–25961") is
    found as well. A source and label meet the labels of that source's
    specimen claims (folded). Either way every claim of a specimen that a
    `sameAs` pair ties to the one asked for is listed too (in either
    direction, through a chain), a line reached only through a link saying
    on whose authority. A claim that lists several numbers or labels is in
    the history of each one, and a link from one of them leads nowhere for
    the others. With a number, `source` and `label` are not read."""
    if number is None:
      if source is None or label is None:
        raise ValueError('give a catalog number, or a source and a label')
      return self._label_history(self.resolver.source_key(source), label, style)
    if repository is not None:
      key, via = repository_key(repository, self.repositories)
      if via == AMBIGUOUS:
        block = self._unfound_specimen(number, repository, candidates=key)
        return _with_style(block, style)
      if key is None:
        return _with_style(self._unfound_specimen(number, repository), style)
      _, _, bare = split_typed_number(number, {key: self.repositories[key]})
    else:
      key, via, bare = split_typed_number(number, self.repositories)
      if via == AMBIGUOUS:
        block = self._unfound_specimen(number, repository, candidates=key)
        return _with_style(block, style)
      if via is None:
        return _with_style(self._unfound_specimen(number, repository), style)
    join_key = f'{key}:{fold(bare)}'
    rows = self._specimen_rows([join_key])
    if not rows:
      return _with_style(self._unfound_specimen(number, repository), style)
    entry = self.repositories[key]
    prefixes = entry.get('prefixes')
    printed = f'{prefixes[0] if prefixes else entry["name"]} {bare}'
    block = self._specimen_listing(
      rows,
      {'key': join_key, 'name': printed, 'rank': None},
      # The repository parameter is the resolved key, as a source parameter
      # is the resolved source key.
      {'number': number, 'repository': key if repository is not None else None},
      {'repository': key, 'holder': entry['name'], 'number': bare},
      number,
    )
    return _with_style(block, style)

  def _label_history(self, source_key, label, style):
    wanted = fold(str(label))
    found = [
      c
      for c in self.by_source.get(source_key, ())
      if c['kind'] == 'material'
      and c.get('materialKind') == 'specimen'
      and any(fold(str(own)) == wanted for own in c.get('labels') or ())
    ]
    if not found:
      return _with_style(self._unfound_label(source_key, label), style)
    name = f'"{label}" of {self.cite(source_key)}'
    block = self._specimen_listing(
      self._specimen_rows([specimen_key(c, label) for c in found]),
      {'key': f'{source_key}:{wanted}', 'name': name, 'rank': None},
      {'source': source_key, 'label': label},
      {},
      None,
    )
    return _with_style(block, style)

  def _specimen_listing(self, rows, heading, parameters, extra, number):
    """The list block of the claims of `rows` (`_specimen_rows`), in year
    order."""
    claims = sorted(
      (claim for claim, _, _, _ in rows.values()),
      key=lambda c: (self.source_year(c['source']), c['source'], c['path']),
    )
    entries = [
      blocks.list_entry(
        source=c['source'],
        cite=self.cite(c['source']),
        year=self.source_year(c['source']),
        claim=c['id'],
        page=c.get('pages'),
        kind='material',
        authors=self.words.authors(c['source']),
        sentence=self.words.specimen_history_words(c, number, *rows[c['id']][1:]),
      )
      for c in claims
    ]
    return blocks.listing(heading, entries, parameters, kind='specimen', extra=extra)

  def source_coverage(self, source):
    """The raw view of one source: citation, whether entered, declared
    audit, derived counts."""
    source_key = self.resolver.source_key(source)
    row = self.sources.get(source_key)
    if row is None:
      return {'source': source_key, 'known': False}
    return {
      'source': source_key,
      'known': True,
      'citation': row['citation'],
      'cite': short_citation(row['citation']),
      'entered': row['tree'],
      'audit': row['audit'],
      'claims': row['claims'],
      'acts': row['acts'],
      'material': row['material'],
      'derived': row['derived'],
      # Declared coverage, with the three node-state kinds derived where the
      # file says so, and the raw derived labels.
      'coverage': row['coverage'],
      'derivedCoverage': row['derivedCoverage'],
      'inconsistencies': row['inconsistencies'],
    }

  def gap(self, source=None, kind=None, name=None, style='text'):
    """What the corpus says about a source's coverage of one kind of
    statement, as the sentence the contract asks for; or, with a name,
    that no source in the corpus carries it."""
    if name:
      block = blocks.statement('absent', {'name': f'the name {name}'}, {'name': name})
      return _with_style(block, style)
    if not source:
      raise ValueError('gap needs a source, or a name')
    # Without a kind the question is whether the source's classification
    # is entered at all.
    kind = kind or 'skeleton'
    if kind not in COVERAGE_WORDS:
      raise ValueError(f'kind must be one of {", ".join(COVERAGE_WORDS)}, not {kind!r}')
    source = self.resolver.source_key(source)
    row = self.sources.get(source)
    what = COVERAGE_WORDS[kind]
    if row is None:
      fields = {'source': source, 'known': False, 'what': what, 'kind': kind}
      block = blocks.statement(
        'absent', {'name': f'the source {source}'}, {'source': source, 'kind': kind}
      )
      return _with_style(block, style)
    fields = {
      'source': source,
      'cite': short_citation(row['citation']),
      'kind': kind,
      'what': what,
      'plural': kind in PLURAL_KINDS,
      'entered': row['tree'],
      'declared': row['coverage'].get(kind),
      'auditState': row['audit'].get('state'),
      'derived': row['derived'].get(kind, 0),
    }
    block = blocks.statement('gap', fields, {'source': source, 'kind': kind})
    return _with_style(block, style)

  def _spellings(self, record):
    """The record with the records that are spellings of it: its spelling
    variants and, for a variant, the record it is a spelling of and that
    one's other spellings. A rank variant is left out: its spelling is the
    same."""
    family = {record}
    base = (self.names.get(record) or {}).get('of')
    for key in self.resolver.related_keys(record):
      if key == base or (self.names.get(key) or {}).get('kind') in SPELLING_KINDS:
        family.add(key)
    return family

  def printed_forms(self, record, source=None, style='text'):
    """Each form a source prints for a record, verbatim, with the page: the
    `printed` block a claim carries, and the usages of the record's spelling
    variants, since a variant is itself a printed form of the name."""
    record, source = self.resolver.key(record), self.resolver.source_key(source)
    entries = []
    seen = set()
    for key in sorted(self._spellings(record)):
      variant = (self.names.get(key) or {}).get('kind') in SPELLING_KINDS
      for c in self.by_subject.get(key, ()):
        if source and c['source'] != source:
          continue
        printed = c.get('printed') or {}
        if printed:
          form = printed.get('citedAs') or self.words.attribution_words(printed)
          kind = None
        elif variant and c['kind'] == 'usage':
          form = self.display(key, c['source'], c['path'])
          kind = 'spelling'
        else:
          continue
        mark = (c['source'], form, json.dumps(c.get('pages')))
        if mark in seen:
          continue
        seen.add(mark)
        entry = blocks.list_entry(
          source=c['source'],
          cite=self.cite(c['source']),
          year=self.source_year(c['source']),
          claim=c['id'],
          page=c.get('pages'),
          printed=form,
        )
        if kind:
          entry['kind'] = kind
        entries.append(entry)
    if not entries and source:
      # No verbatim form from that source: the heading as the source's
      # listing is entered, which is the closest thing the corpus holds.
      for path in self._record_paths(source, record):
        usage = next((c for c in self._node_claims(source, path) if c['kind'] == 'usage'), None)
        if usage is None:
          continue
        node = self._subtree(source, path, 0, 0, False)[0]
        entries.append(
          blocks.list_entry(
            source=source,
            cite=self.cite(source),
            year=self.source_year(source),
            claim=usage['id'],
            page=usage.get('pages'),
            printed=node_label(node),
            kind='heading',
          )
        )
    entries.sort(key=lambda e: (e['year'], e['cite'], e.get('page') is None))
    block = blocks.listing(
      {
        'key': record,
        'name': self.words.display(record),
        'rank': None if self._rank_of(record) in SPECIES_GROUP else self.shown_rank(record),
      },
      entries,
      {'record': record, 'source': source},
      kind='printedForms',
    )
    return _with_style(block, style)

  # -- the resolver's and the wording's public surface, for callers that hold the store

  def key_of(self, kind, value):
    return self.resolver.key_of(kind, value)

  def resolve_name(self, query, rank=None):
    return self.resolver.resolve_name(query, rank=rank)

  def resolve_source(self, query):
    return self.resolver.resolve_source(query)

  def source_signature(self, text):
    return self.resolver.source_signature(text)

  def related_keys(self, taxon_key):
    return self.resolver.related_keys(taxon_key)

  def linked_keys(self, taxon_key):
    return self.resolver.linked_keys(taxon_key)

  def heading(self, key, asked=None):
    return self.words.heading(key, asked)

  def display(self, key, source=None, path=None):
    return self.words.display(key, source, path)

  def combination(self, source_key, path):
    return self.words.combination(source_key, path)

  def combinations(self, key):
    return self.words.combinations(key)

  def original_combination(self, key):
    return self.words.original_combination(key)
