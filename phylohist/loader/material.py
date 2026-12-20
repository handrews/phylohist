"""Material integrity checks: horizons, localities, occurrences, material
entries, casts, fragments,
illustrations, nulls, the repository registry and a tree file's `prefixes`
map.

Pure functions over a raw node dict and the file-level maps, so
`scripts/check_draft.py` can run the same checks on an unloaded draft; the
loader (`load.py`) runs them over the corpus's own documents, both from the
tables in `checks.py`. Each check returns a list of ``(level, message)``
pairs, ``level`` being ``'error'`` or ``'warning'``; the caller adds the
source key and, for a per-node check, the node path. `OCCURRENCE_SIDES`,
`flat_numbers`, `entries_named`, `same_as_pairs`, `merge_patch` and
`as_read_list` are exported for the
claims extractor (`phylohist.claims`), and `in_run` for the store
(`phylohist.store`, `specimen_history`).
"""

import re

from ..names import fold
from .taxa import (
  BRACKET_ERRORS,
  SECTION_ERRORS,
  SECTION_NOT_CHILD,
  SECTION_NOT_TAXONOMY,
  Tree,
  bracket_spans,
  names_attribution,
  section_spans,
)

_WHITESPACE_RE = re.compile(r'\s+')


def _fold(text):
  """Case- and whitespace-insensitive comparison form."""
  return _WHITESPACE_RE.sub(' ', text.strip()).casefold()


def _locality_objects(localities, entries=()):
  """Every `localityNumbers` value on a `{key: locality}` map and on each
  material entry of `entries`."""
  for locality in (localities or {}).values():
    yield from (locality or {}).get('localityNumbers') or ()
  for entry in entries or ():
    yield from (entry or {}).get('localityNumbers') or ()


def merge_patch(target, patch):
  """RFC 7396 JSON Merge Patch: an object patch merges member by member, a
  null member deletes, anything else replaces."""
  if not isinstance(patch, dict):
    return patch
  result = dict(target) if isinstance(target, dict) else {}
  for key, value in patch.items():
    if value is None:
      result.pop(key, None)
    else:
      result[key] = merge_patch(result.get(key), value)
  return result


def as_read(entry):
  """A material entry or an illustration as the editor reads it: its own
  `editorial.corrections` merged in and the editorial block left out. The
  entry itself when it gives no corrections."""
  if not isinstance(entry, dict):
    return entry
  corrections = (entry.get('editorial') or {}).get('corrections')
  if not isinstance(corrections, dict):
    return entry
  return merge_patch({k: v for k, v in entry.items() if k != 'editorial'}, corrections)


def as_read_list(node, field):
  """The `material` or `illustrations` array of `node` as the editor reads
  it, each entry by `as_read`. A node-level `editorial.corrections` that
  names the array replaces it whole (a null deletes it), the printed
  entries and their editorial blocks with it, so the entry-level
  corrections read are those of the replacement's own entries. Every
  reference to a material entry is matched over these: corrected against
  corrected."""
  corrections = (node.get('editorial') or {}).get('corrections')
  if isinstance(corrections, dict) and field in corrections:
    entries = corrections[field]
  else:
    entries = node.get(field)
  return [as_read(entry) for entry in entries or ()]


def flat_numbers(entry):
  """Every number of an entry, a range pair's two ends included."""
  for number in entry.get('numbers') or ():
    yield from number if isinstance(number, list) else [number]


def entry_labels(entry):
  """The `labels` of a material entry, a specimen claim or a `sameAs` link
  as a list, whether written as one string or as a list."""
  labels = entry.get('labels')
  if labels is None:
    return []
  return list(labels) if isinstance(labels, list) else [labels]


def same_as_list(entry):
  """The `sameAs` links of a material entry or a specimen claim as a list,
  whether written as one link or as a list."""
  links = entry.get('sameAs')
  if links is None:
    return []
  return list(links) if isinstance(links, list) else [links]


def registry_links(repositories):
  """Every `within` names an existing key and following `within` never
  cycles; an error otherwise, a cycle reported once."""
  messages = []
  reported = set()
  for start, entry in repositories.items():
    within = entry.get('within')
    if within is not None and within not in repositories:
      messages.append(('error', f'repository "{start}" is within "{within}", which is not a key'))
    chain = [start]
    while (within := repositories.get(chain[-1], {}).get('within')) in repositories:
      if within in chain:
        cycle = chain[chain.index(within) :]
        if frozenset(cycle) not in reported:
          reported.add(frozenset(cycle))
          messages.append(('error', f'`within` cycles: {" -> ".join([*cycle, within])}'))
        break
      chain.append(within)
  return messages


# The two kinds of record a material entry or an occurrence refers to by
# key, each with the name of the map that holds it.
OCCURRENCE_SIDES = (('horizon', 'horizons'), ('locality', 'localities'))


def _referrers(node):
  """Everything on `node` that names a horizon or a locality: its material
  entries, then its `occurrences`."""
  for field in ('material', 'occurrences'):
    for item in node.get(field) or ():
      if isinstance(item, dict):
        yield item


def occurrence_refs(node, node_records, file_records):
  """Every `horizon` and `locality` of a material entry or an occurrence
  resolves in the node's own map first, then the file's (`node_records` and
  `file_records` are `{'horizons': {...}, 'localities': {...}}`); missing
  from both is an error, and a node key that shadows a same-named file key
  is a warning. A `tentative` list that names a field its entry or
  occurrence does not carry (a null `horizon` or `locality` carries none to
  query) is
  an error, and so is a horizon or locality the node defines and nothing
  on it refers to."""
  messages = []
  for side, plural in OCCURRENCE_SIDES:
    on_node, on_file = node_records[plural], file_records[plural]
    referenced = set()
    for item in _referrers(node):
      key = item.get(side)
      if key is None:
        continue
      referenced.add(key)
      if key in on_node:
        if key in on_file:
          messages.append(('warning', f'{side} "{key}" on the node shadows a file-level {side}'))
      elif key not in on_file:
        messages.append(('error', f'{side} "{key}" is not defined on the node or the file'))
    messages.extend(
      ('error', f'{side} "{key}" is defined on the node and referred to by nothing on it')
      for key in on_node
      if key not in referenced
    )
  for item in _referrers(node):
    for name in item.get('tentative') or ():
      if item.get(name) is None:
        messages.append(('error', f'`tentative` names `{name}`, which the entry does not carry'))
  return messages


def unreferenced_file_records(document):
  """A file-level horizon or locality referred to by no material entry and
  no occurrence anywhere in the document is a warning."""
  messages = []
  for side, plural in OCCURRENCE_SIDES:
    records = document.get(plural) or {}
    if not records:
      continue
    referenced = {
      item[side]
      for _, node, _ in walk_document(document)
      for item in _referrers(node)
      if item.get(side) is not None
    }
    messages.extend(
      ('warning', f'{side} "{key}" is defined but referred to by no entry or occurrence')
      for key in sorted(set(records) - referenced)
    )
  return messages


_NUMBER_RE = re.compile(r'^(.*?)(\d+)([A-Za-z]?)$')


def _split_number(text):
  """`(stem, digits, suffix)` of a catalog number, the stem's whitespace
  runs collapsed, or `None` when it does not end in digits and at most one
  letter."""
  match = _NUMBER_RE.match(text) if isinstance(text, str) else None
  if match is None:
    return None
  stem, digits, suffix = match.groups()
  return _WHITESPACE_RE.sub(' ', stem), digits, suffix


def in_run(value, low, high):
  """Whether `value` lies inside the run `[low, high]`: an integer run
  (same stem, no suffix, `value` of that stem, a letter suffix allowed on
  it) or a letter run (same stem and digits, a one-letter suffix on each,
  the value's letter between the endpoints', case-sensitively)."""
  parts = [_split_number(text) for text in (value, low, high)]
  if None in parts:
    return False
  (v_stem, v_digits, v_suffix), (l_stem, l_digits, l_suffix), (h_stem, h_digits, h_suffix) = parts
  if not v_stem == l_stem == h_stem:
    return False
  if not l_suffix and not h_suffix:
    return int(l_digits) <= int(v_digits) <= int(h_digits)
  if l_suffix and h_suffix and v_suffix and v_digits == l_digits == h_digits:
    return l_suffix <= v_suffix <= h_suffix
  return False


def ref_text(value):
  """A reference to an entry as words for a message: an `entryRef` object
  as "<prefix> <number>" or its label, a bare value as itself."""
  if isinstance(value, dict):
    if 'label' in value:
      return str(value['label'])
    return ' '.join(str(v) for v in (value.get('prefix'), value.get('number')) if v is not None)
  return str(value)


def entry_identifies(entry, value, exact=False):
  """Whether `value` names `entry`: the folded text of `value` (a string or
  an integer) equals one of its folded `labels` or one of its `numbers` (a
  range pair's endpoints count separately); unless `exact`, a value lying in the
  run of one of its range pairs names it too. An `entryRef` object names
  it by `label` alone (one of its labels), or by `number` the same way over
  the numbers alone, and only when its `prefix`, if given, is the entry's."""
  if isinstance(value, dict):
    if 'label' in value:
      return entry_identifies({'labels': entry.get('labels')}, value['label'])
    if 'prefix' in value and entry.get('prefix') != value['prefix']:
      return False
    return entry_identifies({'numbers': entry.get('numbers')}, value.get('number'), exact)
  folded = fold(str(value))
  if any(fold(str(label)) == folded for label in entry_labels(entry)):
    return True
  for number in entry.get('numbers') or ():
    elements = number if isinstance(number, list) else [number]
    if any(fold(str(element)) == folded for element in elements):
      return True
    if not exact and len(elements) == 2 and in_run(str(value), *map(str, elements)):
      return True
  return False


def entries_named(entries, value):
  """The entries `value` (a bare number or label, or an `entryRef` object)
  names: those it names exactly, else those whose range-pair run contains
  it. Callers read "names exactly one entry" from the length."""
  exact = [entry for entry in entries if entry_identifies(entry, value, exact=True)]
  return exact or [entry for entry in entries if entry_identifies(entry, value)]


def _several(entry):
  """Whether an entry lists several specimens: more than one number, a
  run, or more than one label."""
  numbers = entry.get('numbers') or ()
  return (
    len(numbers) > 1
    or any(isinstance(number, list) for number in numbers)
    or len(entry_labels(entry)) > 1
  )


def same_as_pairs(entry, link):
  """`(pairs, errors)` for one `sameAs` link of `entry` (a raw material
  entry or a specimen claim, which carry the same `labels`, `prefix` and
  `numbers`). Each pair is `(own, target)`: `target` an `entryRef` naming
  one entry of the link's source (`{number[, prefix]}` or `{label}`, one
  per value of the link's `numbers` or `labels`), `own` the number or label
  of this entry that is the same specimen, or `None` for an entry with
  only a `count`. With `of`, the link names one target and `of` is the own
  side; without it, on an entry of several numbers or labels each target
  value is the own side too and must be one of the entry's own, and on an
  entry of one specimen the link names one target. `errors` are the
  messages for a link that breaks this; its pairs are then left out."""
  if 'numbers' in link:
    prefix = {'prefix': link['prefix']} if 'prefix' in link else {}
    kind, values = 'numbers', list(link['numbers'])
    targets = [{'number': value, **prefix} for value in values]
  elif 'labels' in link:
    kind, values = 'labels', entry_labels(link)
    targets = [{'label': value} for value in values]
  else:
    # Neither is a schema error, reported there.
    return [], []
  if 'of' in link:
    own = link['of']
    errors = []
    if not entry_identifies(entry, own):
      errors.append(f'`sameAs` has `of` "{own}", which is not a number or label of the entry')
    if len(targets) != 1:
      errors.append(f'`sameAs` with `of` names {len(targets)} earlier entries, not 1')
    return ([] if errors else [(own, targets[0])]), errors
  if _several(entry):
    strangers = [value for value in values if not entry_identifies({kind: entry.get(kind)}, value)]
    if strangers:
      listed = ', '.join(f'"{value}"' for value in strangers)
      return [], [
        f"`sameAs` names {listed}, not among the entry's own {kind}; `of` says which of them it is"
      ]
    return list(zip(values, targets, strict=True)), []
  if len(targets) != 1:
    return [], [f'`sameAs` on an entry of one specimen names {len(targets)} earlier entries, not 1']
  own = next(iter([*flat_numbers(entry), *entry_labels(entry)]), None)
  return [(own, targets[0])], []


def _match_error(field, value, entries):
  """The error for a `field` value that names no entry or several of
  `entries`, or `None` when it names one; when the value is bare and the
  several differ in `prefix`, or one is named by its label, the message
  says the object form picks one."""
  matches = entries_named(entries, value)
  if len(matches) == 1:
    return None
  message = f'{field} "{ref_text(value)}" matches {len(matches)} material entries, not 1'
  if not isinstance(value, dict) and (
    len({entry.get('prefix') for entry in matches}) > 1
    or any(entry_identifies({'labels': entry.get('labels')}, value) for entry in matches)
  ):
    message += '; `{number, prefix}` or `{label}` picks one'
  return ('error', message)


def same_as_links(documents, source_year):
  """Every `sameAs` link on a material entry anywhere in `documents`
  (source key to raw tree document), the entries read as corrected
  (`as_read_list`) on both sides, names a source that has a tree, not
  the entry's own, published no later than the entry's (`source_year` maps
  a source key to its year, or `None` when unknown, which is not checked);
  the link pairs this entry's specimens with its targets by the rules of
  `same_as_pairs`, and each target names exactly one material entry in
  that tree file. Each message names the source and the node's path."""
  messages = []
  targets = {}

  def target_entries(key):
    if key not in targets:
      targets[key] = [
        entry
        for _, node, _ in walk_document(documents[key])
        for entry in as_read_list(node, 'material')
        if isinstance(entry, dict)
      ]
    return targets[key]

  for source_key, document in documents.items():
    for path, node, _ in walk_document(document):
      for entry in as_read_list(node, 'material'):
        if not isinstance(entry, dict):
          continue
        where = f'{source_key} at {path}'
        for link in same_as_list(entry):
          if not isinstance(link, dict):
            continue
          pairs, errors = same_as_pairs(entry, link)
          messages.extend(('error', f'{where}: {error}') for error in errors)
          target = link.get('source')
          if target not in documents:
            messages.append(('error', f'{where}: `sameAs` names "{target}", which has no tree'))
            continue
          if target == source_key:
            messages.append(('error', f'{where}: `sameAs` names its own source'))
            continue
          own, theirs = source_year(source_key), source_year(target)
          if own is not None and theirs is not None and theirs > own:
            messages.append(('error', f'{where}: `sameAs` points at a later source'))
          for _, ref in pairs:
            matches = len(entries_named(target_entries(target), ref))
            if matches != 1:
              messages.append(
                (
                  'error',
                  f'{where}: `sameAs` "{ref_text(ref)}" matches {matches} entries '
                  f'in "{target}", not 1',
                )
              )
  return messages


def label_lists(node):
  """The labels of one material entry are distinct specimens, so two that
  fold alike are an error, in the entry as corrected."""
  messages = []
  for entry in as_read_list(node, 'material'):
    if not isinstance(entry, dict):
      continue
    seen = set()
    for label in entry_labels(entry):
      folded = fold(str(label))
      if folded in seen:
        messages.append(('error', f'label "{label}" is listed twice on one material entry'))
      seen.add(folded)
  return messages


def figure_refs(node, is_cited=False):
  """Every `illustrations[*].of` on a primary node names exactly one
  material entry on the node, by a number (either range endpoint) or the
  label, or else by a number inside a range pair's run (an exact match
  takes precedence), or by an `entryRef` object, whose `prefix` narrows the
  match; no match or several is an error. Figures and entries are both
  read as corrected (`as_read_list`).
  A cited entry's locators name nothing on the node (`null_material`
  rejects an `of` there), so they are not read."""
  if is_cited:
    return []
  messages = []
  entries = [e for e in as_read_list(node, 'material') if isinstance(e, dict)]
  for figure in as_read_list(node, 'illustrations'):
    if not isinstance(figure, dict):
      continue
    of = figure.get('of')
    if of is None:
      continue
    for value in of if isinstance(of, list) else [of]:
      if (error := _match_error('figure "of" value', value, entries)) is not None:
        messages.append(error)
  return messages


def cast_refs(node):
  """Every `castOf` and `fragmentOf` names exactly one material entry on
  the node, by the same rule as figure `of` (a number, a range endpoint
  included, or a `label`, else a number inside a range pair's run, or an
  `entryRef` object); no match or several is an error, and an entry naming
  itself is an error. The entries are read as corrected (`as_read_list`)."""
  messages = []
  entries = [e for e in as_read_list(node, 'material') if isinstance(e, dict)]
  for entry in entries:
    for field in ('castOf', 'fragmentOf'):
      value = entry.get(field)
      if value is None:
        continue
      if (error := _match_error(field, value, entries)) is not None:
        messages.append(error)
      elif entries_named(entries, value)[0] is entry:
        messages.append(('error', f'{field} "{ref_text(value)}" names the entry itself'))
  return messages


def _known_forms(entry):
  """The folded `prefixes` and `otherNames` of a registry entry, each also
  without a trailing period."""
  forms = set()
  for values in (entry.get('prefixes'), entry.get('otherNames')):
    for value in values or ():
      form = _fold(value)
      forms.update({form, form.rstrip('.').rstrip()} - {''})
  return forms


def _begins_with_form(number, entry):
  """Whether `number` begins with a form of `entry` followed by a space,
  hyphen, period or digit."""
  text = _fold(number)
  for form in _known_forms(entry):
    if text.startswith(form) and len(text) > len(form):
      following = text[len(form)]
      if following in ' -.' or following.isdigit():
        return True
  return False


def _prefixes_used(document):
  """Every `prefix` a material entry or a locality number (on a locality or
  an entry) in the file uses."""
  used = set()
  scopes = [(document.get('localities'), ())]
  for _, node, _ in walk_document(document):
    used.update(e['prefix'] for e in node.get('material') or () if e.get('prefix') is not None)
    scopes.append((node.get('localities'), node.get('material') or ()))
  for localities, entries in scopes:
    used.update(
      n['prefix'] for n in _locality_objects(localities, entries) if n.get('prefix') is not None
    )
  return used


def source_year(source):
  """The year `same_as_links` orders a source by: `None` for no record
  (`source` is `None`), 9999 for a work in preparation, else its year.
  `year` is read only for a published work, since a work in preparation
  has no publication date."""
  if source is None:
    return None
  return 9999 if source.in_preparation else source.year


def file_prefixes(document, repositories):
  """The tree file's `prefixes` map and `localityRegister`: each value and
  the register must be a registry key (errors); each prefix is used by a
  material entry or a locality number in the file (an error otherwise); and
  the registry entry lists the prefix among its `prefixes` or `otherNames`
  (a warning when it does not, unless the entry lists none at all, as the
  registers for series a holder numbers separately do until their forms are
  entered)."""
  prefixes = document.get('prefixes') or {}
  messages = []
  register = document.get('localityRegister')
  if register is not None and register not in repositories:
    messages.append(('error', f'localityRegister "{register}" is not a key of the registry'))
  if not prefixes:
    return messages
  used = _prefixes_used(document)
  for prefix, key in prefixes.items():
    if key not in repositories:
      messages.append(
        ('error', f'prefix "{prefix}" is mapped to "{key}", which is not a key of the registry')
      )
    elif (forms := _known_forms(repositories[key])) and _fold(prefix).rstrip(
      '.'
    ).rstrip() not in forms:
      messages.append(('warning', f'prefix "{prefix}" is not a known form of "{key}"'))
    if prefix not in used:
      messages.append(
        ('error', f'prefix "{prefix}" in the file\'s `prefixes` map is used by nothing')
      )
  return messages


def number_entries(node, prefixes, repositories):
  """Checks on `node`'s material entries: an explicit `repository` that is
  no registry key is an error; a `prefix` not in the file's `prefixes` map
  is an error; `numbers` with no `prefix`, `repository` or `holder` is an
  error; a string number that begins with a prefix or other name of its own
  register (the one the map gives the prefix, or the entry's `repository`)
  is a warning, the split being probably wrong."""
  messages = []
  for entry in node.get('material') or ():
    repository = entry.get('repository')
    if repository is not None and repository not in repositories:
      messages.append(('error', f'repository "{repository}" is not a key of the registry'))
    if 'numbers' not in entry:
      continue
    prefix = entry.get('prefix')
    if prefix is not None and prefix not in prefixes:
      messages.append(('error', f'prefix "{prefix}" is not in the file\'s `prefixes` map'))
    if prefix is None and repository is None and entry.get('holder') is None:
      messages.append(('error', 'numbers with no prefix, repository or holder'))
    registers = []
    for register in (prefixes.get(prefix), repository):
      if register in repositories and register not in registers:
        registers.append(register)
    for number in flat_numbers(entry):
      if not isinstance(number, str):
        continue
      for register in registers:
        if _begins_with_form(number, repositories[register]):
          messages.append(
            ('warning', f'number "{number}" begins with a prefix of its register "{register}"')
          )
          break
  return messages


def locality_objects(localities, prefixes, locality_register, repositories, entries=()):
  """Checks on the locality numbers of a `{key: locality}` map and of the
  material `entries` beside it: a `prefix` not in the file's `prefixes` map
  is an error, a `register` that is no registry key is an error, and a
  number with neither, in a file with no `localityRegister`, is a
  warning."""
  messages = []
  for number in _locality_objects(localities, entries):
    prefix, register = number.get('prefix'), number.get('register')
    if prefix is not None and prefix not in prefixes:
      messages.append(('error', f'prefix "{prefix}" is not in the file\'s `prefixes` map'))
    if register is not None and register not in repositories:
      messages.append(('error', f'locality register "{register}" is not a key of the registry'))
    if prefix is None and register is None and locality_register is None:
      messages.append(('warning', f'locality number "{number.get("number")}" has no register'))
  return messages


# What a `tentative` list may not name: the marker itself, and the keys that
# are not printed values (a range's regions carry their own per-element form).
_NOT_QUERIABLE = ('tentative', 'notes', 'asPrinted', 'editorial', 'sources', 'regions')


def tentative_fields(obj, kind, file_level=False):
  """The `tentative` marker of one range, horizon or locality (`kind` names
  which, for the messages): a name in the list that the object does not
  carry is an error, and so is one that is not a printed value
  (`_NOT_QUERIABLE`); `tentative: true` on a file-level horizon or locality
  is an error, since the doubt belongs to the node or the specimen that
  uses it."""
  tentative = (obj or {}).get('tentative')
  if tentative is None:
    return []
  if tentative is True:
    if file_level:
      return [
        (
          'error',
          f'a file-level {kind} cannot be `tentative: true`; the doubt belongs to the node '
          'or the specimen that uses it',
        )
      ]
    return []
  messages = []
  for name in tentative if isinstance(tentative, list) else ():
    if name in _NOT_QUERIABLE:
      messages.append(('error', f'`tentative` cannot name `{name}`, which is not a printed value'))
    elif name not in obj:
      messages.append(('error', f'`tentative` names `{name}`, which the {kind} does not carry'))
  return messages


def inferred_fields(obj, kind):
  """The `editorial.inferred` list of one range, horizon or locality: a
  name the object does not carry is an error, since the editor's value sits
  in the object's own field and the list only marks it."""
  inferred = ((obj or {}).get('editorial') or {}).get('inferred')
  return [
    ('error', f'`editorial.inferred` names `{name}`, which the {kind} does not carry')
    for name in (inferred if isinstance(inferred, list) else ())
    if name not in obj
  ]


def range_tentatives(node):
  """`tentative_fields` and `inferred_fields` over every range on `node`."""
  return [
    message
    for rng in node.get('ranges') or ()
    if isinstance(rng, dict)
    for message in (*tentative_fields(rng, 'range'), *inferred_fields(rng, 'range'))
  ]


def record_tentatives(records, file_level=False):
  """`tentative_fields` and `inferred_fields` over every horizon and
  locality of `records` (`{'horizons': {...}, 'localities': {...}}`, a
  node's or, with `file_level`, the tree file's), each message naming its
  record."""
  return [
    (level, f'{side} "{key}": {message}')
    for side, plural in OCCURRENCE_SIDES
    for key, record in (records[plural] or {}).items()
    if isinstance(record, dict)
    for level, message in (
      *tentative_fields(record, side, file_level),
      *inferred_fields(record, side),
    )
  ]


NULLABLE_FIELDS = ('material', 'illustrations', 'occurrences', 'ranges')
# Every content field that may be null on a primary node; `synonyms` and
# `type` are the ones that cited entries may carry as a list or a node (a
# nested synonymy, the type of a synonym), so the cited-entry rule above
# reads only `NULLABLE_FIELDS` (`nomenclature.type_node` has `type: null`,
# `nomenclature.children_null` `children: null`); `draft_nulls` reads it all.
ALL_NULLABLE_FIELDS = (*NULLABLE_FIELDS, 'synonyms', 'type', 'children')
_PRIMARY_ONLY_KEYS = ('of', 'depicts', 'editorial')


def _locator_errors(locators, where):
  """One error for each `of`, `depicts` or `editorial` on each entry of
  `locators`, the locators of a figure in a cited work, which depict
  nothing of this node's own; a cited locator is corrected by the node's
  `editorial.corrections`, inside `authority`."""
  return [
    ('error', f'{where} entry carries `{key}`')
    for locator in locators or ()
    if isinstance(locator, dict)
    for key in _PRIMARY_ONLY_KEYS
    if key in locator
  ]


def _authorities(node):
  """`node`'s `authority` and every `ex` authority nested in it."""
  authority = node.get('authority')
  while isinstance(authority, dict):
    yield authority
    authority = authority.get('ex')


def null_material(node, is_cited):
  """A cited entry (a synonymy entry, an earlier state) locates the cited
  work's own material, so it carries none of `material`, `occurrences`,
  `horizons`, `localities` or `ranges`, null or not, and none of `pages`
  or `illustrations` either: the cited work's locators go inside its
  `authority`, where `of`, `depicts` and an entry's own `editorial` are
  not allowed, on any node. A primary node's own page and figures sit on
  the node, so its `authority` never carries locators alone. A `material:
  null` node beside an illustration that still names one (`of` set, the
  figure read as corrected) contradicts itself. A `synonyms: null` (the
  source prints no synonymy for the node) is an error on a cited entry,
  which lists synonymy of its own, and beside a `non` list, which is a
  synonymy."""
  messages = []
  block = node.get('authority')
  if is_cited:
    for field in (*NULLABLE_FIELDS, 'horizons', 'localities'):
      if field in node and field != 'illustrations':
        messages.append(('error', f'cited entry carries `{field}`'))
    for field in ('pages', 'illustrations'):
      if field in node:
        messages.append(
          (
            'error',
            f"cited entry carries `{field}`; the cited work's locators go inside `authority`",
          )
        )
  elif isinstance(block, dict) and block and not names_attribution(block):
    messages.append(
      (
        'error',
        "primary node's `authority` carries locators alone; its own page and figures sit on it",
      )
    )
  for authority in _authorities(node):
    messages.extend(_locator_errors(authority.get('illustrations'), '`authority.illustrations`'))
  if not is_cited and 'material' in node and node.get('material') is None:
    if any(
      isinstance(f, dict) and f.get('of') is not None for f in as_read_list(node, 'illustrations')
    ):
      messages.append(('error', '`material: null` beside a figure whose `of` names one'))
  if 'synonyms' in node and node['synonyms'] is None:
    if is_cited:
      messages.append(('error', 'cited entry carries `synonyms: null`'))
    if node.get('non'):
      messages.append(('error', '`synonyms: null` beside a `non` list'))
  return messages


def draft_nulls(node, is_cited):
  """A draft never emits `null` for a nullable field on a primary node
  (roadmap G11): a model that has not found the content would write a false
  "the source prints none"; only the auditor sets nulls. (On a cited entry
  `null_material` already reports them.) `checks.py` runs it on a draft
  only."""
  if is_cited:
    return []
  return [
    ('error', f'draft carries `{field}: null`; only an auditor sets nulls')
    for field in ALL_NULLABLE_FIELDS
    if field in node and node[field] is None
  ]


def unused_fields(document):
  """A field the file's `unused` lists still appears, even as `null`, on
  some node: an error naming that node's path (a cited entry's locators sit
  inside its `authority`, so they are not this field). A node marked
  `isType` is a use of `type` too, the older form of the statement."""
  unused = document.get('unused') or ()
  if not unused:
    return []
  messages = []
  for path, node, _ in walk_document(document):
    for field in unused:
      if field in node:
        messages.append(('error', f'`{field}` is listed as `unused` but appears at {path}'))
    if 'type' in unused and node.get('isType'):
      messages.append(
        ('error', f'`type` is listed as `unused` but a child at {path} is marked `isType`')
      )
  return messages


def bracket_errors(document):
  """The bracket markers of each tree in a raw tree file that do not pair
  (`taxa.bracket_spans`: a start for a taxon already open, an end with no
  open start, a start the tree never closes), as ``('error', message)``
  pairs naming the node's path; the loader finds the same in each loaded
  `Tree`. Only the `children` axis is read."""
  trees = {}
  for path, node, _ in walk_document(document):
    position, _, pointer = path.partition('/')
    segments = pointer.split('/') if pointer else []
    if all(s == 'children' or s.isdigit() for s in segments):
      marks = (node.get('bracketStart'), node.get('bracketEnd'))
      trees.setdefault(position, []).append(
        (path, len(segments) // 2, *(m if isinstance(m, str) else None for m in marks))
      )
  messages = []
  for entries in trees.values():
    _, errors, _ = bracket_spans(entries)
    messages.extend(
      ('error', f'{path}: {BRACKET_ERRORS[kind].format(key=key)}') for path, kind, key in errors
    )
  return messages


def section_errors(document):
  """The section markers of each taxonomy in a raw tree file that break a
  rule, as ``('error', message)`` pairs naming the node's path: a marker in
  a tree that is no taxonomy or on a node that is no `children` entry, and,
  in each `children` list, the markers that do not pair (`taxa.section_spans`:
  a start for a key already open, an end with no open start, a start the
  list never closes, an interleaving); the loader finds the same in each
  loaded `Tree`. Only the `children` axis is read."""
  taxonomies = len(document.get('taxonomies') or ())
  tree_types = {
    taxonomies + index: str((phylogeny or {}).get('treeType') or '').lower()
    for index, phylogeny in enumerate(document.get('phylogenies') or ())
  }
  messages = []
  lists = {}
  for path, node, _ in walk_document(document):
    position, _, pointer = path.partition('/')
    segments = pointer.split('/') if pointer else []
    marks = {f: node.get(f) for f in ('sectionStart', 'sectionEnd') if node.get(f) is not None}
    start = node.get('sectionStart')
    start = start.get('section') if isinstance(start, dict) else None
    end = node.get('sectionEnd')
    keys = (start if isinstance(start, str) else None, end if isinstance(end, str) else None)
    tree_type = tree_types.get(int(position), 'taxonomy')
    primary = all(s == 'children' or s.isdigit() for s in segments)
    for field in marks:
      if tree_type != 'taxonomy':
        messages.append(
          ('error', f'{path}: ' + SECTION_NOT_TAXONOMY.format(field=field, tree_type=tree_type))
        )
      elif not (primary and segments):
        messages.append(('error', f'{path}: ' + SECTION_NOT_CHILD.format(field=field)))
    if tree_type == 'taxonomy' and primary and segments:
      lists.setdefault((position, tuple(segments[:-2])), []).append((path, *keys))
  for entries in lists.values():
    _, errors, _ = section_spans(entries)
    messages.extend(
      ('error', f'{path}: {SECTION_ERRORS[kind].format(key=key, other=other)}')
      for path, kind, key, other in errors
    )
  return messages


def walk_document(document):
  """Yield `(path, node, is_cited)` for every node of every taxonomy and
  phylogeny in a tree file's raw document: related subtrees before
  children, depth first, mirroring `Tree.walk`/`Tree.is_cited` so the
  loaded corpus and an unloaded draft share one walk. `path` is
  `<position><pointer>`, the same form `claims.py` builds from a `Tree`.
  """
  position = 0
  for tax_tree in document.get('taxonomies') or ():
    yield from _walk_node(tax_tree, position, (), False)
    position += 1
  for phy_tree in document.get('phylogenies') or ():
    yield from _walk_node((phy_tree or {}).get('tree') or {}, position, (), False)
    position += 1


def _walk_node(node, position, relpath, is_cited):
  if not isinstance(node, dict):
    return
  pointer = '/' + '/'.join(str(p) for p in relpath) if relpath else ''
  yield f'{position}{pointer}'.rstrip('/'), node, is_cited

  for axis in Tree.RELATED_AXES:
    value = node.get(axis.name)
    cited = axis.name in Tree.CITED_AXES
    if axis.many:
      for index, item in enumerate(value or ()):
        yield from _walk_node(item, position, (*relpath, axis.name, index), cited)
    elif isinstance(value, dict):
      yield from _walk_node(value, position, (*relpath, axis.name), cited)

  for index, child in enumerate(node.get('children') or ()):
    yield from _walk_node(child, position, (*relpath, 'children', index), False)
