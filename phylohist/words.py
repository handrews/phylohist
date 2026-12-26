"""Wording: the community's words for what the claim table records.

`Words` turns keys and claims into the text the blocks carry: a name as
a source prints it, a heading with its authority, a placeholder in
words, an act or a claim as a sentence, a measurement as a line. The
store holds the indices; the resolver finds keys; this module says
things.
"""

import collections
import re

from . import blocks
from .acts import RELATED_ACTS
from .claims import claim_as_read, specimen_item, specimen_keys
from .closure import Closure
from .derivatives import BY_FIELD
from .loader.material import in_run
from .names import fold, fold_forms, key_stem
from .ranks import GENUS_GROUP, SPECIES_GROUP, fold_rank

# The community's words for what the table records.
COVERAGE_WORDS = {
  'skeleton': 'the classification',
  'newTaxa': 'the new taxa',
  'types': 'the type designations',
  'synonymy': 'the synonymy',
  'material': 'the material',
  'occurrences': 'the occurrences',
  'illustrations': 'the illustrations',
  'phylogeny': 'the phylogeny',
}
# What an `absence` claim says, by `absenceOf`: the auditor's statement that
# the source prints none of the kind for the node.
ABSENCE_WORDS = {
  'material': 'no specimens cited',
  'occurrences': 'no locality or range given',
  'illustrations': 'not figured',
  'synonymy': 'no synonymy given',
  'types': 'no type stated',
  'skeleton': 'nothing placed under it',
}
PLURAL_KINDS = {'newTaxa', 'types', 'occurrences', 'illustrations'}
# How a `type` node's `fixation` reads after the type, the Treatise's
# abbreviations in words.
FIXATION_WORDS = {
  'originalDesignation': 'by original designation',
  'monotypy': 'by monotypy',
  'subsequentDesignation': 'by subsequent designation',
  'subsequentMonotypy': 'by subsequent monotypy',
  'objectiveSynonymy': 'by objective synonymy',
  'tautonymy': 'by tautonymy',
  'typus': 'by its name ("typus" or "typicus")',
  'iczn': 'by ruling of the ICZN',
}


def years_span(first, last):
  """ "1983" for one year, "1983–2020" for a range."""
  return f'{first}' if first == last else f'{first}–{last}'


def short_citation(citation):
  """ "Holloway & Jell 1983", "Sumrall et al. 2013", "Dehm 1961"."""
  authors = citation.get('authors') or []
  if len(authors) == 1:
    names = authors[0]
  elif len(authors) == 2:
    names = f'{authors[0]} & {authors[1]}'
  elif authors:
    names = f'{authors[0]} et al.'
  else:
    names = 'anonymous'
  year = citation.get('year')
  return f'{names} {year}' if year else f'{names} (in preparation)'


def _flat_words(value):
  """Strings from a value that may be a string, a number, nested lists, a
  locality number or an entry reference (`{prefix, number}`: the prefix,
  when printed, then the number; `{label}`: the label)."""
  if value is None:
    return []
  if isinstance(value, (list, tuple)):
    return [w for v in value for w in _flat_words(v)]
  if isinstance(value, dict) and 'number' in value:
    return [' '.join(str(v) for v in (value.get('prefix'), value['number']) if v is not None)]
  if isinstance(value, dict) and 'label' in value:
    return [str(value['label'])]
  return [str(value)]


def _range_words(items):
  """Figures, plates or pages as printed: "2, 4–5"."""
  out = []
  for item in items if isinstance(items, list) else [items]:
    if isinstance(item, list) and len(item) == 2 and not isinstance(item[0], list):
      out.append(f'{item[0]}–{item[1]}')
    else:
      out.append(str(item))
  return ', '.join(out)


def _numbers_words(claim, numbers=None):
  """The numbers of a claim in the `prefix` + `numbers` shape as printed,
  the prefix once ("MCZ 581A, 581B", "GSC 25935–25961"); without a prefix
  just the numbers. `numbers` overrides the claim's own (a printed run)."""
  words = _range_words(claim['numbers'] if numbers is None else numbers)
  return f'{claim["prefix"]} {words}' if claim.get('prefix') else words


def _identity_words(claim):
  """The numbers of a claim (`_numbers_words`) and its labels, each label
  quoted, or `None` when it has neither."""
  parts = [_numbers_words(claim)] if claim.get('numbers') else []
  parts += [f'"{label}"' for label in claim.get('labels') or ()]
  return ', '.join(parts) or None


def _holds(claim, item):
  """Whether the folded number or label `item` is one of the claim's
  numbers, lies inside one of its runs, or is one of its labels."""
  for number in claim.get('numbers') or ():
    ends = [fold(str(end)) for end in (number if isinstance(number, list) else [number])]
    if item in ends or (len(ends) == 2 and in_run(item, *ends)):
      return True
  return any(fold(str(label)) == item for label in claim.get('labels') or ())


def _misprint_words(printed, read):
  """The clause after words the editor corrects: " (printed in error; read
  as <read>)", without the reading when the editor removes them, and
  " (read as <read>)" when the paper prints none. Empty when the two are
  the same words."""
  if printed == read:
    return ''
  if not printed:
    return f' (read as {read})'
  return f' (printed in error; read as {read})' if read else ' (printed in error)'


def _illustration_words(illustration):
  parts = []
  for field, word in (
    ('plate', 'pl.'),
    ('plates', 'pl.'),
    ('figures', 'fig.'),
    ('figure', 'fig.'),
    ('textFigures', 'text-fig.'),
    ('page', 'p.'),
    ('non', 'non fig.'),
  ):
    if illustration.get(field) is not None:
      parts.append(f'{word} {_range_words(illustration[field])}')
  for field, value in illustration.items():
    if field not in _ILLUSTRATION_LOCATOR_FIELDS:
      parts.append(f'{field} {_range_words(value)}')
  return ', '.join(parts) or 'unspecified'


# The keys `_illustration_words` renders itself; `uncertain` is the caller's.
_ILLUSTRATION_LOCATOR_FIELDS = (
  'plate',
  'plates',
  'figures',
  'figure',
  'textFigures',
  'page',
  'non',
  'uncertain',
)

# `$defs/timeFields` and `$defs/localTimeFields` in schema order, for the
# time words of a horizon or a range.
_TIME_FIELDS = (
  'eonothem',
  'erathem',
  'system',
  'series',
  'seriesBoundary',
  'seriesRange',
  'seriesModifier',
  'stage',
  'stageBoundary',
  'stageRange',
  'stageModifier',
  'localSystem',
  'localSeries',
  'localSeriesBoundary',
  'localSeriesRange',
  'localSeriesModifier',
  'localStage',
  'localStageBoundary',
  'localStageRange',
  'localStageModifier',
)


# The fields of each side of an occurrence that are read into its words, in
# the order they are read.
_OCCURRENCE_FIELDS = (
  (
    'horizon',
    (
      'stage',
      'stageBoundary',
      'stageRange',
      'stageModifier',
      'series',
      'seriesBoundary',
      'seriesRange',
      'seriesModifier',
      'unit',
      'eonothem',
      'erathem',
      'system',
      'localSystem',
      'localSeries',
      'localSeriesBoundary',
      'localSeriesRange',
      'localSeriesModifier',
      'localStage',
      'localStageBoundary',
      'localStageRange',
      'localStageModifier',
      'biozone',
      'biozones',
      'biozoneRange',
    ),
  ),
  ('locality', ('location', 'localityNumbers')),
)

# Each time modifier with the field it qualifies.
_MODIFIER_BASE = {
  'seriesModifier': 'series',
  'stageModifier': 'stage',
  'localSeriesModifier': 'localSeries',
  'localStageModifier': 'localStage',
}


def _field_words(value, fields):
  """The present ones of `fields`, each field's values joined by ", ", the
  fields joined by "; ". A modifier reads before the field it qualifies as
  one phrase ("upper Lower Cambrian"); with no such field it stands alone.
  A field named in the object's `tentative` list is queried: its words (the
  joined phrase, when either the field or its modifier is named) read after
  a "?"."""
  modifiers = {
    base: value[k]
    for k, base in _MODIFIER_BASE.items()
    if k in fields and base in fields and value.get(k) and value.get(base)
  }
  queried = value.get('tentative')
  queried = set(queried) if isinstance(queried, list) else set()
  parts = []
  for k in fields:
    if not value.get(k) or (_MODIFIER_BASE.get(k) in modifiers):
      continue
    words = ', '.join(_flat_words(value[k]))
    if k in modifiers and words:
      words = f'{modifiers[k]} {words}'
    doubted = k in queried or any(m in queried for m, base in _MODIFIER_BASE.items() if base == k)
    parts.append(f'?{words}' if words and doubted else words)
  return '; '.join(p for p in parts if p)


def _region_words(region):
  """A range region, a tentative one followed by `?`."""
  if isinstance(region, dict):
    word = region.get('value', '')
    return f'{word}?' if region.get('tentative') else word
  return region


class Words:
  def __init__(self, store):
    self.store = store

  def label(self, key, source=None, path=None):
    rank = self.store.rank(key)
    name = self.display(key, source, path)
    return f'{name} ({rank})' if rank and fold_rank(rank) not in SPECIES_GROUP else name

  def combination(self, source_key, path):
    """The name a source uses at a node: for a species-group record the
    nearest genus up the chain, a subgenus between in parentheses, the
    species above a variety, then the epithet; for a subgenus "Genus
    (Subgenus)"; otherwise the record's name. Each name is read at the
    rank its node sits at (`ClaimStore.node_rank`), so a name published
    as a subgenus is a genus where a source uses it as one. Where the
    chain gives no genus the printed form is used, else the epithet
    alone. A `type` node reads in the combination the source cites it in,
    whether or not it is also a placement (`_type_genus`)."""
    cached = self.store._combinations_at.get((source_key, path))
    if cached is not None:
      return cached
    at = self.store.at_path[source_key].get(path, [])
    placement = self.store.closure.by_path[source_key].get(path)
    usage = next((c for c in at if c['kind'] == 'usage'), None)
    acceptance = next((c for c in at if c['kind'] == 'acceptance'), None)
    base = placement or usage or acceptance
    result = None
    if base is not None:
      key = base['subject']
      rank = fold_rank(self.store.node_rank(source_key, path, key))
      genus = subgenus = species = None
      # The genus is printed in quotes in this combination.
      quote_genus = bool((placement or acceptance or {}).get('quotedParent'))
      if path.rsplit('/', 1)[-1] == 'type':
        genus, subgenus = self._type_genus(source_key, path, key, at)
      elif placement is not None:
        node = placement
        while node is not None and node.get('parent') and genus is None:
          parent = node['parent']
          parent_rank = self.store.parent_rank(node)
          if (self.store.names.get(parent) or {}).get('placeholder'):
            # A bin above the species is not a genus; the name falls back
            # to the printed form or the epithet.
            break
          if parent_rank == 'subgenus' and subgenus is None:
            subgenus = parent
          elif parent_rank == 'genus':
            genus = parent
          elif parent_rank == 'species' and species is None:
            species = parent
          node = self.store.closure.parent_claim(source_key, node)
      elif acceptance is not None and '/' in path:
        # A cited name: the original combination when the entry gives it,
        # else the genus of the node it sits under.
        if acceptance.get('parents'):
          genus, subgenus, species = self.cited_chain(acceptance)
        elif not self.store.names[key].get('placeholder'):
          owner = self.combination(source_key, Closure.owner_path(path))
          genus, subgenus = owner.get('genus'), owner.get('subgenus')
        # A cited open form with no combination given reads in the words of
        # its own record ("Agelacrinitidae sp."), never under the owner's genus.
      if rank == 'subgenus':
        genus = genus or self._genus_of_subgenus(key)
        label = (
          f'{self.store.name(genus)} ({self.store.name(key)})' if genus else self.store.name(key)
        )
      elif (
        rank in SPECIES_GROUP
        and not self.store.names[key].get('name')
        and self.store.names[key].get('designation')
      ):
        # An unnamed species designated as printed ("Rhenopyrgus sp. indet. 1").
        label = self.store.names[key]['designation']
      elif rank in SPECIES_GROUP:
        parts = []
        if genus:
          genus_name = self.store.name(genus)
          parts.append(f'"{genus_name}"' if quote_genus else genus_name)
          if subgenus:
            parts.append(f'({self.store.name(subgenus)})')
          if species and rank != 'species':
            parts.append(self.store.name(species))
          tail = (
            self._open_tail(key, [genus, subgenus, species])
            if self.store.names[key].get('placeholder')
            else None
          )
          if rank == 'variety' and not (tail and tail.startswith('var.')):
            parts.append('var.')
          parts.append(tail if tail is not None else self.store.name(key))
        else:
          # No genus in the chain: a placeholder in its words, a named
          # species by its epithet; the corpus invents no genus.
          parts.append(
            self.placeholder_words(key, source_key, path)
            if self.store.names[key].get('placeholder')
            else self.store.name(key)
          )
        label = ' '.join(parts)
      else:
        label = self.store.name(key)
      result = {
        'label': label,
        'record': key,
        'genus': genus,
        'subgenus': subgenus,
        'species': species,
        'keys': [k for k in (genus, subgenus, species, key) if k],
      }
    self.store._combinations_at[(source_key, path)] = result or {}
    return result or {}

  def cited_chain(self, claim):
    """`(genus, subgenus, species)` of the combination a synonymy entry or
    a `type` node cites a name in: the entries of its `parents`, each by
    the rank it sits at (`ClaimStore.node_rank` at `parents/N`), since the
    list runs from the nearest name outward ("subgenus, genus"; for a
    variety "species, genus") and may go on above the genus. The entries
    replace the tree's names at their own ranks only: what the chain
    leaves out above them, up to the genus, is as the tree has it at the
    node the entry hangs off (`_tree_chain`), as it all is for an entry
    with no `parents`. A subgenus given alone is in the genus of that
    node, and a species given alone in its genus and subgenus; a chain
    with no entry of the genus or species group names no genus."""
    roles = {}
    for index, parent in enumerate(claim.get('parents') or ()):
      path = f'{claim["path"]}/parents/{index}'
      roles.setdefault(fold_rank(self.store.node_rank(claim['source'], path, parent)), parent)
    genus, subgenus, species = roles.get('genus'), roles.get('subgenus'), roles.get('species')
    if genus is None and (subgenus or species):
      # A chain that stops below the genus; one that gives only a taxon
      # above it (an open form cited in its family) has no genus to fill.
      owner = Closure.owner_path(claim['path'])
      genus, tree_subgenus = self._tree_chain(claim['source'], owner)
      subgenus = subgenus or tree_subgenus
    return genus, subgenus, species

  def _tree_chain(self, source_key, path):
    """`(genus, subgenus)` as the tree has them at a node: those of the
    node's own combination, the node itself standing as the genus or the
    subgenus when that is the rank it sits at."""
    here = self.combination(source_key, path)
    genus, subgenus = here.get('genus'), here.get('subgenus')
    record = here.get('record')
    rank = fold_rank(self.store.node_rank(source_key, path, record)) if record else None
    if rank == 'genus':
      return record, None
    if rank == 'subgenus':
      return genus, record
    return genus, subgenus

  def cited_chain_words(self, claim, rank=None):
    """The words of that combination before the name itself: the genus
    (quoted where the entry prints it so), the subgenus in parentheses,
    and for a name below the species the species, with "var." before a
    variety."""
    genus, subgenus, species = self.cited_chain(claim)
    words = []
    if genus:
      name = self.store.name(genus)
      words.append(f'"{name}"' if claim.get('quotedParent') else name)
    if subgenus:
      words.append(f'({self.store.name(subgenus)})')
    if species:
      words.append(self.store.name(species))
    if fold_rank(rank) == 'variety':
      words.append('var.')
    return words

  def _type_genus(self, source_key, path, key, at):
    """`(genus, subgenus)` for the type at a `type` node: the genus the
    node cites it under (its `parents`, `cited_chain`), else the genus
    the node it types is (a subgenus gives its genus and itself). None when
    the type is not a species-level name: a type genus prints by its name."""
    act = next((c for c in at if c['kind'] == 'act' and c['actKind'] == 'type'), None)
    if (act or {}).get('parents'):
      return self.cited_chain(act)[:2]
    if self.store._rank_of(key) not in SPECIES_GROUP:
      return None, None
    owner_path = Closure.owner_path(path)
    owner = self.combination(source_key, owner_path)
    owner_rank = fold_rank(self.store.node_rank(source_key, owner_path, owner.get('record')))
    if owner_rank == 'genus':
      return owner['record'], None
    if owner_rank == 'subgenus':
      return owner.get('genus'), owner['record']
    return None, None

  def genera_of_subgenus(self, key):
    """The genera a name sits in as a subgenus, each with the number of
    its placements there: the placements that put it at subgenus rank
    under a node at genus rank."""
    counts = collections.Counter()
    for claim in self.store.closure.placements_of.get(key, ()):
      parent = claim.get('parent')
      if (
        parent
        and fold_rank(claim.get('rank')) == 'subgenus'
        and fold_rank(self.store.parent_rank(claim)) == 'genus'
      ):
        counts[parent] += 1
    return counts

  def _genus_of_subgenus(self, key):
    """The genus a subgenus sits in, from its own placements, for the
    places a subgenus is cited without its chain."""
    counts = self.genera_of_subgenus(key)
    return counts.most_common(1)[0][0] if counts else None

  def combinations(self, key):
    """A species-group record's distinct combinations across the taxonomy
    trees, each with its sources and years."""
    found = {}
    for claim in self.store.closure.placements_of.get(key, ()):
      if claim['tree'] != 'taxonomy':
        continue
      label = self.combination(claim['source'], claim['path']).get('label')
      if not label:
        continue
      entry = found.setdefault(label, {'label': label, 'sources': set()})
      entry['sources'].add(claim['source'])
    out = []
    for entry in found.values():
      sources = sorted(entry['sources'], key=lambda s: (self.store.source_year(s), s))
      out.append(
        {
          'label': entry['label'],
          'sources': sources,
          'firstYear': self.store.source_year(sources[0]),
          'lastYear': self.store.source_year(sources[-1]),
        }
      )
    out.sort(key=lambda e: (e['firstYear'], e['label']))
    return out

  def display(self, key, source=None, path=None):
    """How a name is shown: the combination at a node when the node is
    known; a species-group record's combinations joined when it is not;
    "Genus (Subgenus)" for a name no source uses as a genus; the name
    otherwise."""
    if (self.store.names.get(key) or {}).get('placeholder') and self.store._rank_of(
      key
    ) not in SPECIES_GROUP:
      return self.placeholder_words(key, source, path)
    if source is not None and path is not None:
      label = self.combination(source, path).get('label')
      if label and self.combination(source, path).get('record') == key:
        return label
      # A name the source prints beside the node's own reads in the
      # combination its own `or` entry gives.
      for use_source, node_path, use in self.store.or_usages.get(key, ()):
        if use_source == source and node_path == path:
          own = self.combination(source, use['path'])
          if own.get('label') and own.get('record') == key:
            return own['label']
    if self.store._rank_of(key) in SPECIES_GROUP:
      combos = self.combinations(key)
      if combos:
        return ' / '.join(c['label'] for c in combos)
      if (self.store.names.get(key) or {}).get('placeholder'):
        return self.placeholder_words(key)
    if self.store._rank_of(key) == 'subgenus' and 'genus' not in self.store.ranks_used(key):
      # A name published as a subgenus and used as a genus since reads as
      # the genus it is.
      genus = self._genus_of_subgenus(key)
      if genus:
        return f'{self.store.name(genus)} ({self.store.name(key)})'
    return self.store.name(key)

  _OPEN_WORDS = {
    'sp': 'sp.',
    'spp': 'spp.',
    'gen': 'gen.',
    'indet': 'indet.',
    'cf': 'cf.',
    'aff': 'aff.',
    'nov': 'nov.',
    'n': 'n.',
    'var': 'var.',
  }

  def placeholder_words(self, key, source=None, path=None):
    """A placeholder in the source's words: a bin by its rank ("Order
    uncertain", "Unnamed family", "Unnamed, not ranked" for a record written
    `rank: null`), an open-nomenclature record by its designation, or the
    words of its key ("Agelacrinites sp.")."""
    row = self.store.names.get(key) or {}
    kind = row.get('placeholder')
    rank = (row.get('rank') or '').lower()
    if kind == 'uncertain':
      return f'{rank.capitalize()} uncertain' if rank else 'Uncertain'
    if kind == 'unnamed':
      return f'Unnamed {rank}' if rank else 'Unnamed, not ranked'
    if row.get('designation'):
      return row['designation']
    words = [self._OPEN_WORDS.get(w, w) for w in key_stem(key).split('-')]
    return ' '.join(words)[:1].upper() + ' '.join(words)[1:]

  def _open_tail(self, key, chain_keys):
    """The words of an open-nomenclature record's key after the names
    its chain already gives: "sp. a", "var. 1", "sp. indet."."""
    known = {fold(self.store.name(k)) for k in chain_keys if k}
    tokens = key_stem(key).split('-')
    while tokens and fold(tokens[0]) in known:
      tokens.pop(0)
    return ' '.join(self._OPEN_WORDS.get(w, w) for w in tokens)

  def original_combination(self, key):
    """The combination a species-group record was published in, when the
    corpus knows it: its placement in the authority's own paper, the
    original combination a synonymy entry gives, or the parent recorded
    with it. None otherwise."""
    row = self.store.names.get(key) or {}
    auth_source = (row.get('authority') or {}).get('source')
    # An authority may cite its paper by an alias; claims carry the paper's key.
    auth_source = (self.store.sources.get(auth_source) or {}).get('aliasOf', auth_source)
    if auth_source in self.store.sources:
      for c in self.store.by_subject.get(key, ()):
        if c['source'] == auth_source and c['kind'] == 'placement':
          combo = self.combination(auth_source, c['path'])
          if combo.get('genus'):
            return combo['label']
    for c in self.store.by_subject.get(key, ()):
      # A synonymy entry or a `type` node cites the name in a combination.
      cites = c['kind'] == 'acceptance' or (c['kind'] == 'act' and c['actKind'] == 'type')
      if cites and c.get('parents'):
        rank = self.store.node_rank(c['source'], c['path'], key)
        chain = self.cited_chain_words({**c, 'quotedParent': False}, rank)
        if chain:
          return ' '.join(chain + [self.store.name(key)])
    original = row.get('originalParent')
    if original:
      genus = self.store.name(original) if original in self.store.names else original
      return f'{genus} {self.store.name(key)}'
    return None

  def authority_words(self, key):
    """The recorded authority in the corpus's citation form ("Holloway &
    Jell 1983", "Bather in Smith 1900"), or as displayed when the parts
    are not recorded."""
    authority = (self.store.names.get(key) or {}).get('authority') or {}
    if authority.get('authors'):
      words = short_citation({'authors': authority['authors'], 'year': None}).rsplit(' ', 2)[0]
      if authority.get('in'):
        words += (
          ' in ' + short_citation({'authors': authority['in'], 'year': None}).rsplit(' ', 2)[0]
        )
      year = authority.get('year')
      return f'{words} {year}' if year else words
    return authority.get('display')

  def _asked_label(self, key, asked):
    """The combination a query named, in the corpus's spelling."""
    wanted = fold_forms(asked)
    for combo in self.combinations(key):
      label = combo['label']
      bare = re.sub(r' \([^)]*\)', '', label)
      if wanted & (fold_forms(label) | fold_forms(bare)):
        return label
    if wanted & fold_forms(self.store.name(key)):
      return self.store.name(key)
    return asked.strip()

  def heading(self, key, asked=None):
    """A record as a block names it: the combination asked for (else
    the original one, else the latest) with the recorded author, in
    parentheses when the corpus knows the name is a recombination."""
    row = self.store.names.get(key) or {}
    if row.get('placeholder'):
      return self.placeholder_words(key)
    author = self.authority_words(key)
    if self.store._rank_of(key) in SPECIES_GROUP:
      original = self.original_combination(key)
      if asked:
        shown = self._asked_label(key, asked)
      else:
        combos = self.combinations(key)
        latest = max(combos, key=lambda c: c['lastYear'])['label'] if combos else None
        shown = original or latest or self.store.name(key)
      recombined = bool(
        original and ' ' in shown and fold(shown.split()[0]) != fold(original.split()[0])
      )
      if not author:
        return shown
      return f'{shown} ({author})' if recombined else f'{shown} {author}'
    shown = self.display(key)
    return f'{shown} {author}' if author else shown

  @staticmethod
  def asked(raw, key):
    """The query as typed when it was a printed name rather than a key."""
    if raw is None or raw == key or str(raw).lower() == key:
      return None
    return str(raw)

  def act_words(self, claim):
    kind = claim.get('actKind')
    origin = claim.get('transferredFrom')
    if kind in RELATED_ACTS:
      field, phrase = RELATED_ACTS[kind]
      words = f'{phrase} {self.store.name(claim.get(field, ""))}'
    elif kind == 'type':
      words = self._type_words(claim)
    else:
      words = {
        'new': 'named as new',
        'placeholder': 'placeholder introduced',
        'emended': 'emended',
        'restricted': 'restricted',
        'combNov': 'new combination',
        'nomTransl': 'nomen translatum' + (f' from {self.store.name(origin)}' if origin else ''),
        'nomNudum': 'nomen nudum',
        'removed': f'removed from {self.store.name(claim.get("removedFrom", ""))}',
      }.get(kind, kind or '')
    # An act the source follows rather than performs names the work, by
    # its record or as printed, or the authors (auctt.) it follows.
    if claim.get('byAuctt'):
      words += ' ' + blocks.auctt_words(claim['byAuctt'])
    elif by := self.store.cite_work(claim, 'by'):
      words += f' by {by}'
      if claim.get('byPages') is not None:
        words += f', p. {_range_words(claim["byPages"])}'
    if claim.get('inferred'):
      basis = (claim.get('editorial') or {}).get('basis', '').strip()
      words += ' (inferred by the editor' + (f': {basis}' if basis else '') + ')'
    return words

  def type_noun(self, key):
    """What a type is called by the rank of the name that bears it: the
    type species of a genus, the type genus of a family."""
    rank = self.store._rank_of(key)
    if rank in SPECIES_GROUP:
      return 'type species'
    return 'type genus' if rank in GENUS_GROUP else 'type'

  def fixation_words(self, claim, note=True):
    """How a type was fixed, as a `type` claim says it: the method, the work
    or ruling that fixed it, and, with `note`, that the editor inferred the
    method; empty when the claim gives none."""
    words = FIXATION_WORDS.get(claim.get('fixation'), '')
    if note and words and 'fixation' in (claim.get('inferredFields') or ()):
      words += ' (method inferred by the editor)'
    if cite := self.store.cite_work(claim, 'fixedBy'):
      if claim.get('fixedByPages') is not None:
        cite += f', p. {_range_words(claim["fixedByPages"])}'
      words += f' ({cite})' if words else f'({cite})'
    return words

  def _type_words(self, claim):
    """ "type species" (or genus), and for a `type` node's claim " of
    <taxon>" and how it was fixed."""
    words = self.type_noun(claim['subject'])
    if claim.get('typeOf'):
      owner_path = Closure.owner_path(claim['path'])
      words += f' of {self.display(claim["typeOf"], claim["source"], owner_path)}'
      if method := self.fixation_words(claim):
        words += f', {method}'
    return words

  def type_mark(self, key):
    """The mark on a listing line for a record the source names only as
    the type of a taxon (a `via: type` placement), by the record's rank."""
    rank = self.store._rank_of(key)
    if rank in SPECIES_GROUP:
      return '(named as the type species; not listed among the species)'
    if rank in GENUS_GROUP:
      return '(named as the type genus; not listed among the genera)'
    return '(named as the type; not listed)'

  def claim_words(self, claim):
    kind = claim['kind']
    if kind == 'usage':
      attributed = self.attribution_words(claim.get('printed') or {})
      words = f'cites the name, attributed to {attributed}' if attributed else 'cites the name'
      if claim.get('printedAttribution') == 'none':
        words += ' without an authority'
      if claim.get('sensu'):
        words += f' sensu {claim["sensu"]}'
      return words + self.error_words(claim)
    if kind == 'placement':
      parent = claim.get('parent')
      if not parent:
        where = 'an unnamed group'
      elif self.store._rank_of(parent) in GENUS_GROUP and 'path' in claim:
        # A genus-group parent as this source uses it: "Pyrgocystis
        # (Rhenopyrgus)" where it is a subgenus there, "Rhenopyrgus" where
        # it is a genus.
        where = self.display(parent, claim['source'], Closure.parent_path(claim))
      else:
        where = self.display(parent)
      flags = [f for f in ('provisional', 'questionable', 'quoted') if claim.get(f)]
      if claim.get('quotedParent'):
        flags.append('genus in quotes')
      if claim.get('group'):
        flags.append(blocks.GROUP_WORDS[claim['group']])
      if claim.get('term'):
        flags.append(blocks.TERM_WORDS[claim['term']])
      if claim.get('monophyly'):
        flags.append(blocks.monophyly_words(claim['monophyly']))
      if claim.get('mutable'):
        flags.append('sedis mutabilis')
      words = f'places it under {where}'
      if 'rankAsPrinted' in claim and claim['rankAsPrinted'] is None:
        words += ', not ranked'
      if flags:
        words += ' (' + ', '.join(flags) + ')'
      if claim.get('tree') != 'taxonomy':
        words += f' in a {claim["tree"]}'
      return words
    if kind == 'acceptance':
      target = self.display(claim['subject'], claim['source'], claim['path'])
      verb = 'accepts' if claim['stance'] == 'accepts' else 'rejects'
      cite = self.store.cite_work(claim, 'citesSource')
      cited = f' ({cite})' if cite else ''
      owner_path = Closure.owner_path(claim['path'])
      if claim.get('lapsusFor'):
        intended = self.display(claim['lapsusFor'], claim['source'], owner_path)
        return f'cites {target}{cited} in error for {intended}'
      under = ''
      if claim.get('under'):
        under = self.display(claim['under'], claim['source'], owner_path)
      return f'{verb} {target}{cited} as {under}' if under else f'{verb} {target}{cited}'
    if kind == 'act':
      return self.act_words(claim)
    if kind == 'rejection':
      return f'declines a placement in {self.display(claim.get("declinedParent", ""))}'
    if kind == 'material':
      return {
        'specimen': self._specimen_words,
        'occurrence': self._occurrence_words,
        'illustration': self._illustration_claim_words,
        'range': self._range_claim_words,
      }[claim['materialKind']](claim)
    if kind == 'absence':
      return ABSENCE_WORDS[claim['absenceOf']]
    if kind == 'editorial':
      words = "editor's note: " + (claim.get('basis') or '').strip()
      wrong = claim.get('printedErrors')
      if wrong:
        words = f'{", ".join(wrong)} printed in error; ' + words
      return words
    return kind

  # -- material: one method per `materialKind` -----------------------------

  def _specimen_words(self, claim):
    """ "role: numbers" as printed (a range pair "a–b"), the labels, or "N
    specimens" for a bare count. Numbers or labels the editor corrects
    (`corrected`) are followed by "(printed in error; read as …)", and so
    is a corrected `castOf` or `fragmentOf`."""

    def identity(view):
      if view.get('numbers'):
        return _numbers_words(view)
      return ', '.join(view.get('labels') or ())

    read = claim_as_read(claim)
    numbers = identity(claim)
    if not numbers and 'count' in claim:
      numbers = f'{claim["count"]} specimens'
      misprint = _misprint_words('', identity(read))
    else:
      misprint = _misprint_words(numbers, identity(read))
    role = claim.get('role')
    if role and claim.get('roleUncertain'):
      role += '?'
    words = f'{role or "specimens"}: {numbers}'.rstrip() + misprint
    if claim.get('preparation'):
      words += f' ({claim["preparation"]})'
    for field, noun in (('castOf', 'cast'), ('fragmentOf', 'fragment')):
      printed, corrected = (' '.join(_flat_words(view.get(field))) for view in (claim, read))
      if printed:
        words += f' {noun} of {printed}{_misprint_words(printed, corrected)}'
      elif corrected:
        words += f' (read as {noun} of {corrected})'
    if claim.get('repositoryVia') == 'explicit' and claim.get('repository'):
      words += f' [{claim["repository"]}]'
    for side in claim.get('tentativeFields') or ():
      if claim.get(f'{side}Key'):
        words += f' ({side} {claim[f"{side}Key"]}?)'
    for side in ('horizon', 'locality'):
      if claim.get(f'{side}Key', '') is None:
        words += f' (no {side} given)'
    if claim.get('localityNumbers'):
      words += f' (locality {", ".join(_flat_words(claim["localityNumbers"]))})'
    if claim.get('uncertain'):
      words += ' (doubtfully assigned)'
    if claim.get('figured') is False:
      words += ' (not figured)'
    return words

  def _figures_of(self, claim, key):
    """The locators of the figures that name the specimen `key` stands for
    among the several numbers or labels a claim carries: each
    `illustrationClaims` figure whose `of`, as the editor reads it, has a
    value equal, folded, to the key's number or label."""
    wanted = specimen_item(claim, key)
    found = []
    for figure in map(self.store.by_id.get, claim.get('illustrationClaims') or ()):
      of = claim_as_read(figure).get('of')
      values = of if isinstance(of, list) else [of]
      named = [v.get('number', v.get('label')) if isinstance(v, dict) else v for v in values]
      if any(n is not None and fold(str(n)) == wanted for n in named):
        found.append(figure['illustration'])
    return found

  @staticmethod
  def _own_words(claim, key):
    """The one number (with the claim's prefix) or label of `claim` that
    the specimen key `key` stands for, as printed, or `None` when it is
    none of them (a number inside a printed run, a bare count)."""
    wanted = specimen_item(claim, key)
    for number in claim.get('numbers') or ():
      for end in number if isinstance(number, list) else [number]:
        if fold(str(end)) == wanted:
          return _numbers_words(claim, [end])
    for label in claim.get('labels') or ():
      if fold(str(label)) == wanted:
        return f'"{label}"'
    return None

  def specimen_history_words(self, claim, number, key, carrier=None, runs=None):
    """One citation in a specimen's history: the role (queried with "?")
    "of <the taxon as the source uses it>", or "cited under <the taxon>"
    without one, the doubt about the assignment, the number as the source
    prints it when that is not the one asked about (or the printed run that
    holds it, `runs`), then its figures, or "not figured" when the source
    says so. `key` is the claim's own specimen in the history
    (`Store._specimen_rows`). A claim with several numbers or labels or a
    run says what is figured of that specimen only, from the figures whose
    own `of` names it (a locator's `notes` are left out); when none does,
    nothing. A claim reached only through a `sameAs` link (`carrier` is the
    claim that carries it) names the one number or label the link ties,
    and ends with whose statement the link is: the carrier's source, or the
    editor's inference. A claim whose numbers or labels the editor corrects
    gives them as printed, "printed in error", and then as the editor reads
    them, whichever of the two was asked for; its figures are those of the
    corrected reading, so asked for by a number the correction sets aside
    it says nothing of figures."""
    role = claim.get('role')
    taxon = self.display(claim['subject'], claim['source'], claim['path'])
    if role:
      # `figured` is the one role that is not a noun: "figured specimen of".
      noun = 'figured specimen' if role == 'figured' else role
      words = f'{noun}{"?" if claim.get("roleUncertain") else ""} of {taxon}'
    else:
      words = f'cited under {taxon}'
    if claim.get('uncertain'):
      words += ' (doubtfully assigned)'
    printed = _numbers_words(claim) if claim.get('numbers') else None
    run_words = [_numbers_words(claim, [run]) for run in runs or ()]
    own = self._own_words(claim, key) if carrier is not None and key is not None else None
    read = claim_as_read(claim)
    corrected = claim.get('corrected') or {}
    misprinted = any(field in corrected for field in ('prefix', 'numbers', 'labels'))
    # Asked for by a number or label only the printed reading has.
    set_aside = misprinted and key is not None and not _holds(read, specimen_item(claim, key))
    if misprinted:
      as_printed, as_read = _identity_words(claim), _identity_words(read)
      if as_printed:
        words += f' as {as_printed}, printed in error'
      if as_read:
        words += f'{";" if as_printed else ","} read as {as_read}'
    elif runs:
      words += ' in the run ' + ', '.join(run_words)
    elif own:
      words += f' as {own}'
    elif printed and printed != number:
      words += f' as {printed}'
    several = (
      any(isinstance(n, list) for n in read.get('numbers') or ()) or len(specimen_keys(claim)) > 1
    )
    if set_aside:
      figures = ()
    elif several and key is not None:
      figures = self._figures_of(claim, key)
    else:
      figures = claim.get('specimenIllustrations') or ()
    figures = [
      _illustration_words({k: v for k, v in figure.items() if k != 'notes'})
      + ('?' if figure.get('uncertain') else '')
      for figure in figures
    ]
    if figures:
      words += '; figured ' + '; '.join(figures)
    elif claim.get('figured') is False and not set_aside:
      words += '; not figured'
    if carrier is not None:
      if carrier.get('inferred') or 'sameAs' in (carrier.get('inferredFields') or ()):
        words += " (the same specimen, editor's inference)"
      else:
        words += f' (the same specimen according to {self.store.cite(carrier["source"])})'
    return words

  def _occurrence_words(self, claim):
    """ "occurrence <horizon key>, <locality key>: " and the horizon's time,
    unit and zone words, then the locality's place and number words, a
    modifier read before its unit ("upper Lower Cambrian"). "?" follows the
    key of a side that is `tentative` as a whole or that the claim's
    `tentativeFields` names; a field the record's editorial block gives the
    editor is named after the words, with the basis."""
    occurrence = claim.get('occurrence') or {}
    queried = claim.get('tentativeFields') or ()
    keys, bodies, editor = [], [], []
    for side, fields in _OCCURRENCE_FIELDS:
      record = occurrence.get(side)
      if record is None:
        continue
      key = claim.get(f'{side}Key')
      if key:
        keys.append(f'{key}?' if record.get('tentative') is True or side in queried else key)
      bodies.append(_field_words(record, fields))
      editorial = record.get('editorial') or {}
      inferred = editorial.get('inferred')
      names = [n for n in (inferred if isinstance(inferred, list) else ()) if n in fields]
      if names:
        note = f'{", ".join(names)} inferred by the editor'
        editor.append(f'{note}: {editorial["basis"]}' if editorial.get('basis') else note)
    body = '; '.join(b for b in bodies if b)
    prefix = f'occurrence {", ".join(keys)}' if keys else 'occurrence'
    words = f'{prefix}: {body}' if body else prefix
    return words + ''.join(f' ({note})' for note in editor)

  def _illustration_claim_words(self, claim):
    """ "illustration: pl. 2, figs. 1–4", then "of <of>" and the medium
    when it is not a specimen. An `of` the editor corrects (`corrected`) is
    followed by "(printed in error; read as …)"."""
    illustration = claim.get('illustration') or {}
    words = 'illustration: ' + _illustration_words(illustration)
    if illustration.get('uncertain'):
      words += '?'
    # A number may be a bare integer or an `entryRef` object in the tree.
    printed, corrected = (
      ', '.join(_flat_words(view.get('of'))) for view in (claim, claim_as_read(claim))
    )
    if printed:
      words += f' of {printed}{_misprint_words(printed, corrected)}'
    elif corrected:
      words += f' (read as of {corrected})'
    if claim.get('depicts') not in (None, 'specimen'):
      words += f' ({claim["depicts"]})'
    return words

  def _range_claim_words(self, claim):
    """ "range: <time words>; <regions>", a modifier read before its unit;
    "range?" when the whole range is `tentative`."""
    value = claim.get('range') or {}
    regions = ', '.join(_region_words(r) for r in value.get('regions') or ())
    body = '; '.join(p for p in (_field_words(value, _TIME_FIELDS), regions) if p)
    label = 'range?' if value.get('tentative') is True else 'range'
    return f'{label}: {body}' if body else label

  def error_words(self, claim):
    """The clause for a printed attribution the editor reads as wrong,
    with the source the corrections resolve it to when they do."""
    errors = claim.get('printedErrors')
    if not errors:
      return ''
    words = f'printed {", ".join(errors)} in error'
    corrected = claim.get('corrected') or {}
    source = corrected.get('citesSource')
    if source and source in self.store.sources:
      words += f'; read as {self.store.cite(source)}'
    elif corrected.get('citesAuctt'):
      words += f'; read as {blocks.auctt_words(corrected["citesAuctt"])}'
    return f' ({words})'

  def scheme_lines(self, schemes):
    lines = []
    for s in schemes:
      parents = ' / '.join(self.display(p['key']) for p in s['parents'])
      span = years_span(s['firstYear'], s['lastYear'])
      lines.append(
        f'{parents}: {s["papers"]} paper{"s" if s["papers"] != 1 else ""} '
        f'({span}), {len(s["coauthorSets"])} co-author set'
        f'{"s" if len(s["coauthorSets"]) != 1 else ""}, last {self.store.cite(s["lastSource"])}'
        + self._scheme_mark(s)
      )
    return lines

  def _scheme_mark(self, scheme):
    """The mark, with a leading space, for a scheme every paper of which
    names the record only as the type (`via: type`); else empty."""
    entries = scheme['entries']
    if entries and all(e.get('via') == 'type' for e in entries):
      return ' ' + self.type_mark(entries[0]['record'])
    return ''

  def variant_words(self, key, base):
    """How a record reached by a variant edge relates to the record it
    is a variant of: by the kind of the link between them, read from
    whichever end carries it (`derivatives.KINDS`), or, with no link, the
    same name at the same or another rank."""
    names = self.store.names
    if names[key].get('of') == base and (kind := BY_FIELD.get(names[key].get('kind'))):
      return f'{kind.words} {self.display(base)}'
    if names[base].get('of') == key and (kind := BY_FIELD.get(names[base].get('kind'))):
      return f'{kind.reverse} {self.display(base)}'
    same_rank = self.store._rank_of(key) == self.store._rank_of(base)
    if same_rank:
      return f'same name variant of {self.display(base)}'
    return f'same name at another rank as {self.display(base)}'

  def attribution_words(self, printed):
    """A printed attribution by its fields: "Bell, 1974", "Bather in Bell,
    1976", "Hall". Author keys become surnames through the manifest's
    authors map; a string with no record (a capitalised name as printed)
    stays as it is. Empty when nothing is printed."""

    def names(keys):
      return ', '.join(self.store.authors.get(k, k) for k in keys or ())

    words = names(printed.get('auth'))
    if printed.get('in'):
      words = f'{words} in {names(printed["in"])}' if words else f'in {names(printed["in"])}'
    if printed.get('year'):
      words = f'{words}, {printed["year"]}' if words else str(printed['year'])
    return words

  def authors(self, source_key):
    """The short citation without its year, for a line that shows the
    year in its own column."""
    cite = self.store.cite(source_key)
    year = str(self.store.source_year(source_key))
    return cite[: -len(year)].rstrip() if cite.endswith(year) else cite

  def rank_lines(self, m):
    """The ranks a history's papers used the name at, each paper at the
    rank its node sits at, with its span and count;
    `None` when there is only one."""
    rows = m['ranks']
    if len(rows) < 2:
      return None
    latest = rows[0]
    parts = []
    for r in rows:
      if r is latest and r['lastSource'] == m['sources'][-1]:
        span = f'since {r["firstYear"]}'
      else:
        span = years_span(r['firstYear'], r['lastYear'])
      parts.append(f'{r["rank"]} {span} ({r["papers"]} paper{"s" if r["papers"] != 1 else ""})')
    return ', '.join(parts)

  def position_lines(self, m):
    schemes = m['positions']
    if not schemes:
      return None
    parts = []
    for i, s in enumerate(schemes):
      parents = ' / '.join(self.display(p['key']) for p in s['parents'])
      if i == 0 and s['lastSource'] == m['sources'][-1]:
        span = f'since {s["firstYear"]}'
      else:
        span = years_span(s['firstYear'], s['lastYear'])
      sets = len(s['coauthorSets'])
      parts.append(
        f'in {parents} {span} ({s["papers"]} paper{"s" if s["papers"] != 1 else ""}'
        + (f', {sets} co-author sets' if sets != s['papers'] else '')
        + ')'
        + self._scheme_mark(s)
      )
    return ', '.join(parts)
