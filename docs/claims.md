# Claims: the vocabulary the extractor implements

A claim is one statement a source prints about one name, carried with its
provenance. The claim table is generated from the tree files by
`scripts/claims.py` (the logic is `phylohist/claims.py`, over the `Tree`
walk), deterministically: the same YAML always yields the same claims, in
the same order, nothing is merged across sources, and nothing is normalised
beyond resolving keys. The output is committed: `phylohist/table/<source>.jsonl`,
one claim per line for every tree file, and `phylohist/table/manifest.json`; CI
reruns the script and fails on a stale directory, so every data commit
regenerates it. This document fixes what a claim is and which tree fields
produce which claims; the eval questions in `eval/` are written against
it, and `tests/test_claims.py` checks that they still match. Field
meanings are the roadmap's (`semantics-roadmap.md`); item codes below
point there.

## The record

Every claim carries:

| field | value |
|---|---|
| `id` | `<source>:<path>:<kind>[:<n>]`. `<path>` is the node's position in its tree file as the loader computes it: the taxonomy or phylogeny index, then each step down (`children/2`, `synonyms/0`, `non/1`, `removed/0`, `parents/0`, `moved`, `corrected`, `substituted`, `lapsus`, `lapsusFor`, `type`, `or/0`). `<n>` disambiguates several claims of one kind from one node (a node with three `material` entries yields three `material` claims). Ids are stable as long as the file is not reordered; the tree keeps printed order, so reordering is a data change. |
| `kind` | one of `usage`, `placement`, `acceptance`, `act`, `rejection`, `material`, `secondhand`, `editorial`, `absence`, `section` |
| `source` | the tree file's source key |
| `path` | the node's position and pointer, `0/children/0/children/0`, the same string the id carries |
| `tree` | `taxonomy`, or a phylogeny's `treeType`; a phylogeny's `notes` ride along as `treeNotes` |
| `pages` | the node's `pages` as written; a node without `pages` has none, since a parent's page says where the parent is printed, not its children. An inferred node written `pages: null` (it has no page in this source) carries none. On a cited entry (a `synonyms` or `non` entry, a `type` node, or the earlier state of a name under `transferred`, `corrected`, `substituted`, `moved` or `removed`) the `pages` and `illustrations` inside its `authority` block locate the cited usage in the cited work, so they appear as `citedPages` and `citedIllustrations` and the claim has no `pages` of its own; a block of locators alone means the record's authority at those locators. |
| `subject` | the resolved taxon key the claim is about; a `section` claim's is the section's key (a record of `data/sections.yaml`, no taxon) |
| `printed` | the printed form on that line: `citedAs` verbatim, and the `auth`, `year`, `in` of the node's `authority` block as written (A1, A12). No block, or a block of locators alone, means "as the record"; the claim says so with `printedAttribution: as-record`. A node written `authority: null` (the source cites the name with no authority; on a cited entry, with no reference) says so with `printedAttribution: none`, whether or not it has a `citedAs`. |
| `audit` | the source's `audit.state`; `coverageKind`, the coverage kind the claim counts under (`skeleton` for usage, rejection and a taxonomy placement, `phylogeny` for a placement in a phylogeny, `synonymy` for acceptance, `newTaxa`/`types` for the matching acts, `material`/`occurrences`/`illustrations` by material kind); and `coverage`, the effective value for that kind (declared, or derived where "Derived coverage" says so) |
| `editorial` | the node's `editorial` block, copied through |
| `inferred` | `true` when the editorial block says the editor supplied the field this claim comes from (`inferred: true`, or a list naming it). The claim is then the editor's, not the paper's, and the manifest does not count it |
| `erroneous` | `true` when the editorial block's `corrections` touch the field this claim comes from. The claim stays the paper's and is counted; what the editor reads instead is in `corrected` |
| `printedErrors` | the printed attribution fields the editorial block's `corrections` touch, by the names the claim uses: `citedAs` on the node; inside `authority`, `auth`, `year` and `in` under their own names and any other key (`source`, `pages`, ...) as `authority`. A key counts only when the node prints it: a correction that adds a field corrects nothing printed |
| `corrected` | the attribution as the editor reads it, when the editorial block gives `corrections`: the same keys as the printed attribution (`printed`, `citesSource`, `citedPages`, ...) for whichever differ. The corrections are a JSON Merge Patch over the node; only the attribution is derived here. On a specimen or illustration claim it also carries the reference fields the entry's own corrections change (see `material`, "Corrections") |
| `notes` | the node's `notes`, copied through verbatim |

A claim whose subject is a placeholder (an `openTaxon` key) carries
`placeholder: uncertain | unnamed | open` from the key's form (C4), so a
bin is never reported as a taxon and an unnamed group is not reported as
a bin. A placement whose parent is a placeholder carries the parent's
kind as `parentPlaceholder`.

An attribution is one `authority` block in one of three forms, beside
the `citedAs` that keeps the line as printed: `source`, the work it
resolves to, with `attributedTo` and `ex` as the record allows; `auctt`,
the name cited auctorum, "of authors", in its general current sense
(`auctt: true`, printed "auctt.") or of the authors it qualifies (`auctt:
veterum`, "auctt. veterum"), which names no work and so has no pages,
illustrations or attribution; or the printed credit `auth` (`[]` for an
author the source does not name), `year` and `in`, as the source printed
them, which may be a year alone. A block with `source` or a credit also
carries the locators in that work, `pages` and `illustrations`; a cited
entry whose line names no work carries the locators alone. The claim
copies the credit into `printed`, and the rest as present: `citesSource`
or `citesAuctt`, `citedPages`, `citedIllustrations`, `citedAttributedTo`.

## The kinds

### `usage`

Emitted for every node that cites a name: `taxon`, `openTaxon`,
`mineralTaxon`, and for
every `synonyms`, `non`, `removed`, `parents`, `or` and `type` entry. Fields added:

- `form`: which field carried the name (`taxon`, `openTaxon` or
  `mineralTaxon`, the last naming a record with `mineral: true`: a mineral
  formation's name under which a fossil was once described, which has no
  rank and which no other field may name); `bracket`
  for a cladogram's bracket, emitted at the start of a bracket span (the
  node with `bracketStart`), with `bracketEnd` the path where the span ends
  (the node with the matching `bracketEnd`; the same path for a one-node
  span).
- `spelling`: the key used on the line. Spellings are undirected (B28); the
  claim never substitutes the record the key points at.
- `axis`: how the node hangs off its parent (`children`, `synonyms`,
  `removed`, `parents`, `type`, …; `root` for a tree's top node). A `type`
  node is a cited entry: its usage is the type under the name the source
  cites it by, and it is no primary node of the tree.
- `compared`: `{sign: cf | aff, taxon}` on the usage of an `openTaxon` node
  that carries a `cf` or `aff` field: the open form's own record is the
  subject, and `taxon` is the named taxon the node compares it with. A
  node's claims belong to the open form, so the compared taxon's
  statements do not include them; `history` lists the form under its own
  name, marked `compared`.
- `sensu`: `stricto`, `lato`, `emendato` or `extenso` when the node prints
  the qualifier.
- `designation`: the phrase the node prints for an open taxon, when it
  declares one (an `openTaxon` node only; the loader rejects it beside
  `taxon` or `mineralTaxon`).
- `rankAsPrinted`: the rank the node writes, a word or null (the source
  prints no rank word; a printed "Unranked" is the word `Unranked`), on
  the usage of every node that has no placement claim: a root, an entry
  of a synonymy or of a `parents` chain, a `type`. A child's written rank
  goes on its placement claim.
- A `synonyms` or `non` entry with no name field of its own is a usage of
  the node's own name by the cited source (the 2020 tree's stacked
  citations of *grayae* are this shape); it carries `ownName: true`.

### `placement`

Emitted for every child under its parent in a taxonomy. Fields added:

- `parent`: the nearest named ancestor's key; `position`: index among the
  siblings, since the tree keeps the printed order. Under an unnamed clade
  node the parent is null and `parentPath` points at the node; when the
  named ancestor is further up, `parentPath` says so too.
- `rank`: the rank the source places the taxon at: the word the node
  writes, null for a node written `rank: null` (the source places the
  taxon with no rank word; a printed "Unranked" is the rank `Unranked`),
  else the rank its record leaves implicit. A record's rank is its
  protologue's, and a node that writes none leaves a genus or a species
  implicit: `genus` for a named record of the genus group and `species`
  for one of the species group, whatever rank the name was published at,
  so a name published as a subgenus is used as a genus, and a variety as
  a species, without a word, and a node that uses it as published writes
  `rank: subgenus` or `rank: variety`. Any other record gives the node
  its own rank (null for a record written `rank: null`; an unnamed
  record, which has no name to read a rank from, spells the rank its
  nodes take). `phylohist.ranks.unwritten_rank` is the rule.
  `rankAsPrinted` is present exactly when the node writes `rank`, with
  the same word or null; a node with no placement claim carries it on
  its usage claim. Everything that says what a source does reads the
  node's rank: the listings and their headings, the combination
  ("Pyrgocystis (Rhenopyrgus)" where the node is a subgenus,
  "Rhenopyrgus" where it is a genus), `history`'s ranks, the placements
  cell, and the rank column of a row of the genus or species group,
  which is one use of the name. The names index and `resolve_name` give
  the record's rank, the one it was published at; `resolve_name` finds a
  record by that rank or by any rank a source uses it at. Where no node
  is in view, a name published as a subgenus that some source uses as a
  genus is shown as the genus.
- Flags copied from the node: `provisional`, `mutable` (the source
  prints "sedis mutabilis"), `questionable`, `quoted`,
  `quotedParent` (the genus is printed in quotation marks in this
  combination), `pars`, `tentative`, `outgroup`; `altPlacements` as a list
  of keys. (`listHedged`, `listComplete` (B16) are not in the schema yet.)
- Fields copied from the node with their values: `group` (`stem`, `crown`
  or `total`: the source prints the name as that part of its total group,
  beside a rank word or with none), `term` (`plesion`, `scion`, `clade` or
  `stem`: the cladistic term the source prints, beside a rank word or with
  none; `stem` is a taxon printed as a stem group within the group above
  it) and `monophyly`
  (`monophyletic`, `paraphyletic`, `polyphyletic` or `nonMonophyletic`:
  what the source says about the taxon's monophyly). Absent says nothing.
  A root has no placement claim, so it carries them on its usage claim,
  as it carries `rankAsPrinted`.

What the cladistic words do not say. Each field records the word or device
the source prints, and no monophyly, stem membership or sister relation is
derived from it.

| field | records | does not say |
|---|---|---|
| `term: plesion` | the source prints "Plesion" for the taxon | that the taxon is a stem group, paraphyletic or monophyletic |
| `term: clade`, `term: scion` | the source prints "Clade" or "Scion" for the taxon | that the taxon is monophyletic |
| `term: stem` | the source prints "Stem group" for the taxon, as a group within a stem ("Stem group Vetulocystida" under "Total group Ambulacraria") | which taxon's stem it is: that is read from the node above |
| `rank: Grade` | the source prints "Grade" in the place of a rank word | that the taxon is paraphyletic or polyphyletic |
| `quoted` | the name is printed in quotation marks | that the group is non-monophyletic |
| `group` | the name is printed as a stem, crown or total group | that its children are the group's only members, or which clade is its sister |

`monophyly` holds only a statement the source makes about the taxon in its
classification or systematic section. An editor's reading of a device such
as quotation marks is marked `editorial.inferred: [monophyly]` on the node.

A phylogeny's nesting produces placements too, marked
`tree: cladogram | diagram | other` with the phylogeny's `notes`, and a
bracket is a second placement of the name, marked `via: bracket`, whose
parent is the bracket's key. A bracket is a span in the tree's reading order
(a node, its descendants, then its next sibling): from the node that carries
`bracketStart` to the last descendant of the node that carries the matching
`bracketEnd`, so an end on an internal node takes its whole subtree and
every node in between lies in the span, unnamed ones included. Every named
node in the span carries one such placement, one per bracket it lies in when
spans nest, so a bracket over part of an unnamed clade places the named
nodes below it as well.

A `type` node is a placement marked `via: type` when the taxon that carries
it is a primary node of a taxonomy and the same record is not also one of
that taxon's `children`: naming the type places it, whether or not the
tree lists it. The parent is the carrying taxon, there is no `position`,
and the path ends in `/type`. When the record is also a child node, the
child is the placement and the `type` node adds none; a `type` on a cited
entry (a synonym genus) places nothing. The tools list a record placed this
way and mark the line as named only as the type.

A source can print several names for one position and choose none of
them: "Genus Pentacrinites or Pentacrinus" (Miller 1821). The tree file
writes one name as the node and the others as its `or` entries, and which
it writes as the node is no statement of the source. Each name is placed
there. An `or` entry under a node that has a placement claim emits one of
its own, marked `via: or`, at its own path (`…/or/0`), with the node's
`parent`, `parentPlaceholder`, `parentPath` and `position`. Its `rank` and
`rankAsPrinted` are the entry's own. The flags, the valued fields and
`altPlacements` say something of the position, so the entry takes the
node's unless it writes its own. Every placement at such a position, the
node's and each entry's, carries `or`: the keys of the other names printed
there, the node's first, then the entries in file order. An `or` entry of
a root has no placement claim, as the root has none; its `usage` claim on
the `or` axis is the statement.

The node's children name the node's key as their `parent`. The tools read
them as placed under every name of the position, and show the position
with all its names ("Pentacrinites or Pentacrinus") wherever it stands in
a chain or above a record. The acts on the node are acts on the node's
name: `history` leaves them off the line of an `or` name that stands
alone.

A source can also say where a name does *not* belong. Two printed shapes,
one claim: "we are confining the family Cyathocystidae to Cyathocystis and
Cyathotheca" (Bockelie & Paul 1983, the `removed` list, B5) and "we do not
include them within Cyathocystidae Bather, 1899" (Sumrall et al. 2013,
p. 773). The first is written from the group's side and the second from
the taxon's side, and whether anyone had placed the name there before is
the source's business, not the claim's. Both emit a `rejection`: subject,
`declinedParent`, the printed words. `removed` under a group node and
`moved` on the taxon node are the two spellings (Sumrall et al. 2013
carry `moved: {taxon: cyathocystidae}` on Rhenopyrgidae), and each also
yields its `act`. The tree uses `moved` when the source gives the new
place and `removed` when it gives none, or none worth tracking; a
`moved` name is not also listed as `removed` under its old group.

Placements, closures and the history's counts read taxonomy trees unless
a `trees` parameter says otherwise: the cladograms and diagrams under
`phylogenies` are entered less consistently and are a later concern.

`follows`: the source adopts a placement by citing another work for it
("Edrioasterida sensu Guensburg and Sprinkle (1994)", 2013). A source that
argues a placement from its own evidence is a decider; one that adopts
another's by citation is a follower. The distinction is carried on the
placement claim so that agreement can be counted both ways.

### `acceptance`

Emitted for each `synonyms` entry (the source accepts the cited usage as
this name) and each `non` entry (the source rejects it) (B1). Fields added:

- `stance`: `accepts | rejects`.
- `under`: the node whose name the entry is accepted or rejected under.
- `parents`: the original combination, as the list of keys under the
  entry's `parents`, in the file's order: from the nearest name outward
  (a genus; a subgenus then its genus; for a variety its species then
  the genus), and a source may go on above the genus. Each entry is read
  by the rank it sits at (the `rankAsPrinted` of its own usage at
  `parents/N`, else the rank its record leaves implicit), so the genus
  is the entry at genus rank wherever it stands (`Words.cited_chain`).
  The entries replace the tree's names at their own ranks only. What a
  chain leaves out above them, up to the genus, is as the tree has it at
  the node the entry hangs off, just as an entry with no `parents`
  replaces nothing: a subgenus given alone is in that node's genus. Above
  the genus nothing is implied either way, since higher taxa are
  rearranged too often for a chain to vouch for them.
- `pars`, `tentative` and `quotedParent` copied; `ownName: true` when the
  entry has no name of its own.
- `lapsusFor`: on an entry whose own name is a lapsus, the record the slip
  was printed for (the entry's `lapsusFor` node). The entry is listed as
  the source gives it, "Steganoblastus canadensis (in error for
  ottawaensis) Whiteaves 1898", but it is not a synonym: the closure does
  not follow it.

### `act`

Something this source does to a name. One claim per flag, `actKind` being:

| tree field | `actKind` |
|---|---|
| `new: true` on a named node | `new` (the protologue; F6 checks it) |
| `new: true` on a placeholder | `placeholder` (the source originates the placeholder; C4) |
| `isType: true` | `type` |
| `type: {taxon: y, …}` on the parent | `type`, at the `type` node, the subject being `y`: `typeOf` (the carrying node's record), `parents` (the names `y` is cited under, as an acceptance carries them), `fixation`, `fixedBy` and `fixedByPages` (the work that fixed it, with its pages), and `listed` (`true` when a `children` node of the carrying node has the same record). `inferred: true` when `editorial.inferred` is `true`; `inferredFields: [fixation]` when it lists `fixation` (the editor's method, not the paper's). It is a cited entry, so its `usage` is on axis `type`, and it emits no `acceptance`. |
| `emendedBy: [authority, …]` | `emended`, one per entry in printed order, each with `by` and `byPages`: an emendation the source follows from that work |
| `emended: true` | `emended`, this source's own emendation; after any `emendedBy` acts on the node |
| `restrictedBy: [authority, …]` | `restricted`, one per entry in printed order, each with `by` and `byPages`: a restriction the source follows from that work |
| `restricted: true` | `restricted`, this source's own restriction (a tightening of the definition, which some authors keep apart from an emendation); after any `restrictedBy` acts on the node |
| `recombined: true` or `recombined: {by}` on a species-group node | `combNov` (comb. nov.); `by` and `byPages` when the source follows another work's recombination |
| `transferred: true` or `transferred: {taxon: y, by?}` | `nomTransl`; `transferredFrom: y` when the earlier rank is named, `by`/`byPages` when another work made the act, `rankVariants` from the records' `altRankOf` links |
| `nudum: true` | `nomNudum` |
| `corrected: {taxon: y}` | `corrected`, `correctedFrom: y`; the node's own name is the corrected form |
| `substituted: {taxon: y}` | `substituted`, `substitutedFor: y`; the node's own name is the replacement name (nom. subst.), `y` the preoccupied or otherwise unavailable name it replaces |
| `lapsus: {taxon: y}` | `lapsus`, `lapsusAs: y`; the node's own name is the one intended, `y` the name printed in its place by a slip of the pen (lapsus calami) |
| `moved: {taxon: y}` | `moved`, `movedFrom: y` |
| `removed` entry | `removed`, `removedFrom` the group (the source takes the name out of it; B5), beside the `rejection` |
| `homonym: true` on the record | not a claim: key housekeeping |

A node under `transferred`, `corrected`, `substituted`, `moved` or `removed` is the
earlier state of the name as this source cites it: its own `authority`,
with the `pages` and `illustrations` inside it, locates that earlier use,
and it emits a `usage` claim on its axis like any cited entry. The change is
this source's act. `emended`, `restricted`, `recombined` and `transferred`
are the acts a source may follow rather than perform: `emendedBy` and
`restrictedBy` list the works whose emendations and restrictions it
follows, and `by` (a cited work: `source`, `auctt` or the printed credit) on `recombined` and
`transferred` names the work that performed the act. A classification line names that work
after the act's mark. Any of these authorities, and `fixedBy`, may be
`auctt` in place of a work: the act then carries `byAuctt` (or
`fixedByAuctt`) in place of `by` and `byPages`, and the mark reads
"emend. auctt.". A work with no record is cited by its printed credit
(`auth`, with `year` and `in` when printed): the act then carries those fields as
`byPrinted` (or `fixedByPrinted`) in place of `by`, with `byPages` as for
a source, and the mark reads "emend. Ubaghs, 1978", or
"emend. Ubaghs" when no year is printed.

`moved` and `recombined` say different things. `moved` is a change of
placement at any rank, often noted only in prose: the node left the group
under `moved`, with a `rejection` of that placement. `recombined` is the
printed nomenclatural act on a species-group name, "comb. nov.", and pairs
with `moved` when the source names the genus the name leaves. Otherwise a
combination is not a claim: the tools derive it from where each source
places the name.

A node under `lapsus` is not an earlier state: it is the name this
source printed by a slip of the pen for the node's own. Its citation
fields are this source's (they do not inherit), and it emits its `usage`
on its axis. A lapsus is not a nomenclatural act and makes no name: `y`
is not a synonym, emits no `acceptance`, and does not occupy the name,
which a later taxon may take without being a homonym. Its place under `lapsus` is its
protologue, so the record needs no `new: true`; it carries one only when
the slip also claimed the name as new, and then emits a `new` act.
Elsewhere a lapsus record appears only as a `synonyms` or `non` entry
carrying `lapsusFor`, where a later source lists the slip; the loader
reports any other place, and a `lapsusFor` anywhere but such an entry.

`corrected` and `substituted` imply the synonymy: the incorrect form and
the replaced name are synonyms of the node's name, and the closure follows
them as it follows `synonyms` entries. A `synonyms` entry repeats the name
only when the source prints a synonymy that lists it, as a revision may;
the synonymy a source prints is still only its `synonyms` and `non`
entries.

### `certainty`

Not a kind of its own. The C-axis markers (`provisional`, `mutable`,
`questionable`, `quotedParent`, `quoted`, `monophyly`, `tentative`,
`pars`, the `compared` link of a cf. or aff. form, `uncertain` and
`roleUncertain` on a specimen, `illustration.uncertain`) ride on the claim
they qualify, as fields. No separate table.

### `material`

Emitted from four node fields on a primary node; a cited entry (see
`pages`) emits none, since its `illustrations` are the cited work's and
its other material is not this source's. A field that is `null` emits
nothing. One node emits them in a fixed order, which fixes the claim ids
(`<n>` runs through the `material` claims in this order): `occurrences`
(with the pairings the `material` entries name), then `material`, then
`illustrations`, then `ranges`. `materialKind` says which.

- `occurrence` (field `occurrences`): one claim for each pairing of a
  horizon and a locality the node states. Each item of the node's
  `occurrences` makes one, in printed order; then each distinct
  (`horizon`, `locality`) pair that the node's `material` entries name, and
  that no earlier claim of the node names, makes one. Either side may be
  absent. `occurrence` holds the horizon and the locality records verbatim
  under `horizon` and `locality` (a side the pairing does not name is
  absent); `horizonKey` and `localityKey` are their keys, and `horizonScope`
  and `localityScope` (`node` or `file`) say where each was defined. A
  file-level record is emitted once for each node whose pairing names it.
  `localityKeys`, when the locality has `localityNumbers`, are
  `<register>:<folded number>` for each locality number that has a
  register: its `register`, else the tree file's `prefixes` map for its
  `prefix`, else the file's `localityRegister` when it has neither `prefix`
  nor `register`. The number is folded whole (an integer as its digits), one
  with no register gives no key, and each key is given once. A `tentative`
  a horizon or locality carries (`true` for the whole statement, a list of
  the fields whose values are queried) rides inside it as written; a
  `tentative` on the occurrence item (a list naming `horizon`, `locality` or
  both) is `tentativeFields`, and the item's `notes` are `occurrenceNotes`.
  `inferredFields` names, as `<side>.<field>` (`horizon.stage`,
  `locality.paleocontinent`), the fields the `editorial.inferred` of the
  horizon or the locality gives to the editor; the record's own field holds
  the editor's value and its `editorial` block, with the `basis`, rides
  inside it.
- `specimen` (field `material`): one claim per entry. `role` is the
  entry's role, absent when the source attaches none. `prefix`, `numbers`
  (a number a string or an integer, a range pair a two-element list) and
  `asPrinted` are kept as written, and nothing is read out of a string.
  `ids` are the numbers as display strings, `"<prefix> <number>"` when the
  entry has a `prefix`, else the number alone, a range pair staying a
  two-element list; an entry with no `numbers` has none. The *register* of
  a prefix is what the tree file's `prefixes` map gives it. `repository` is
  the entry's explicit `repository` (`repositoryVia: explicit`), else the
  register of its prefix (`repositoryVia: file`), else `null`. `joinKeys`
  are `<register>:<folded number>` for every number (both ends of a pair,
  with `rangeJoin: true`), the register being the prefix's, except that an
  explicit `repository` that is neither that register nor within it
  (`within`, as for a collection) replaces it, and the explicit
  `repository` alone when there is no prefix; an entry with only a
  `holder` has none. Two printed prefixes the file maps to one register
  give one key, and the same specimen in two sources shares a key. A
  collection's number printed with its institution's prefix keys under
  the institution (`prefix: USNM` with `repository: usnm-walcott` gives
  `usnm:165421`). `roleAct` is the entry's own value, else `designated` for
  a holotype, paratype, syntype or cotype on a `new: true` node, else
  absent. The entry's other fields are copied as written: `count`,
  `labels`, `holder`, `status`, `formerIds`, `fragmentOf`, `parts`,
  `examined`, `listComplete`, `preparation`, `castOf`, `sameAs`,
  `collectedBy`, `collectedDate`, `localityNumbers`, `uncertain` (the specimen is doubtfully assigned to the
  taxon), `roleUncertain` (the role word is queried in the source),
  `horizonKey` and `localityKey` (the entry's `horizon` and `locality`; a
  key of `null` is the entry's `horizon: null` or `locality: null`, the
  source giving none for the specimen, and such an entry adds none to a
  pairing),
  `tentativeFields` (the entry's `tentative`, naming `horizon`, `locality`
  or both), and the entry's `notes` as `materialNotes`.
  `labels`, one string or a list of distinct strings in the entry (an
  entry has `numbers` or `labels`, never both), is always a list on the
  claim; `ids` is absent for an entry without numbers.
  `localityKeys`, when the entry has `localityNumbers` (the specimen's own
  locality numbers within its locality), are built from them by the rule
  the occurrence claim uses for a locality's. `castOf` and `fragmentOf` are
  copied as written: a bare number or label, or the object form
  (`{number, prefix}` or `{label}`) that names one specimen of an entry on
  the same node, by a number within a prefix or by one of the entry's
  labels. An
  entry's `editorial` block becomes the claim's `editorial` (the claim is
  about the entry), with `inferredFields` listing the names in its
  `inferred`; the claim's own `inferred` flag is unchanged, because the
  entry is printed and only a field of it is the editor's. `sameAs`, one
  link or a list of links each tying specimens of this entry to an earlier
  source's entries (`{source, numbers[, prefix]}` or `{source, labels}`,
  with an optional `of`), is a list on the claim, copied as written, and is
  the source's own statement unless `inferredFields` lists it (which covers
  every link of the entry). Each value of `numbers` or `labels` names
  exactly one entry of the earlier source: a number exactly, else inside a
  printed run, within `prefix` when given; a label as one of that entry's
  labels, folded. With `of`, the link names one target and `of` is this
  entry's number or label for it. Without `of`, on an entry with several
  numbers or labels, each target value is also this entry's own number or
  label (the same number under another prefix) and must be one of them;
  on an entry with one number or label or only a `count`, the link names
  one target, whatever the earlier source called the specimen. The loader
  reports anything else as an error. `sameAsLinks` is a list with one
  `{key, claim, targetKey}` per pair that resolves: `claim` is the earlier
  specimen claim's id, `key` this claim's specimen and `targetKey` the
  earlier claim's specimen. A specimen's key is its join key
  (`<register>:<folded number>`), else `<claim id>#<folded number or
  label>`, or the claim id for an entry with only a `count`. It is set once
  every source's claims are built and absent when the target source is not
  among those extracted or no pair resolves (a target naming no entry or
  several is left out).
  `specimenIllustrations` lists the locators of the node's illustrations
  whose `of` names the entry, and `illustrationClaims` their claim ids.
  `figured: false` marks a specimen no figure names, set only when all
  six hold: the source's effective coverage for `illustrations` is `all`
  (so an unaudited tree, whose figure list may be partial, asserts
  nothing); the node carries `illustrations`, a value or a null; no
  illustration on the node names the entry through `of` (a number inside a
  range pair's run names it); the node has no illustration without an
  `of`, since an untied figure may show the specimen; the entry's `role` is
  not `figured` (the source calls it a figured specimen); and no figure
  names a cast of it (another entry whose `castOf` names this one), since
  a figure of the cast shows the original. It is never set to
  `true`: a figured specimen has `illustrationClaims`.
- `illustration` (field `illustrations`): one claim per entry, this
  source's own figure. `illustration` holds the locator fields (`plate`,
  `page`, `figures`, `textFigures`, `non`, `notes`, `uncertain`); `of`
  and `depicts` ride on the claim. `ofClaim` lists the ids of the specimen
  claims `of` names (a string or an integer, folded and compared with the
  folded numbers, a range endpoint included, and the folded `labels`; a
  number inside a pair's run also names it; an object `{number, prefix}`
  names by number among the entries of that prefix alone, and `{label}` by
  one of an entry's labels alone); a figure with no `of` is tied to no specimen.
- `range` (field `ranges`): one claim per element, `range` the element
  verbatim, a `tentative` or `editorial` it carries included. It counts under the `occurrences` coverage kind, and
  `statements(kind='occurrences')` returns it with the `occurrence` claims.

#### Corrections

A material entry or an illustration may carry its own `editorial` block,
and its `corrections` are a JSON Merge Patch over that entry: `numbers:
[57643]` on an entry the paper prints as 57644–57645, `of: 57643` on a
figure whose caption misprints the number. A node-level `corrections`
that names `material` or `illustrations` replaces the printed array whole,
the printed entries' editorial blocks with it, so the entry-level
corrections read are then those of the replacement's own entries; its
entries stand for the printed ones in order, and a printed entry past its
end is read as no entry.

Every reference to a material entry is matched corrected against
corrected: a figure's `of`, a `castOf`, a `fragmentOf` and a `sameAs`
link, on both of its sides, in the loader's checks and in the links the
claims carry (`ofClaim`, `specimenIllustrations`, `illustrationClaims`,
`figured: false`, `sameAsLinks`). A printed number the editor sets aside
names no entry.

The claims keep what the paper prints: `numbers`, `labels`, `ids`,
`joinKeys` and `of` are the printed ones, and the entry's block is the
claim's `editorial`. The editor's reading rides beside them:

- `corrected` on a specimen claim holds each of `prefix`, `numbers`,
  `labels`, `sameAs`, `castOf` and `fragmentOf` that the editor reads
  otherwise, a null for one the editor removes; on an illustration claim,
  `of`.
- `correctedJoinKeys` are the join keys of the numbers as corrected, when
  they are not the printed `joinKeys` (an empty list when the editor reads
  no number).

A specimen's key (`sameAsLinks`, the holotype comparison) is taken from
the corrected reading. The store files a claim under the join keys and
runs of both readings, so `specimen_history` finds it by the number the
paper prints and by the number the editor reads. A `statements` line
gives the printed words and then the editor's reading: `specimens: USNM
57644–57645 (printed in error; read as USNM 57643)`, `illustration: pl.
22, fig. 2 of 57644 (printed in error; read as 57643)`, and the same
after a corrected `castOf` or `fragmentOf`; `(printed in error)` alone
when the editor removes the words, `(read as …)` when the paper prints
none.

### `secondhand`

A source's statement about what another source did, accurate or not: "P.
octogona … was assigned to Rhenopyrgus by Dehm (1961)" (Holloway & Jell
1983 p. 1004). Fields: `about` (the cited source key), `says` (the act or
placement attributed to it), and `matches`, derived by comparing `says`
with the cited source's own claims (B19); here Dehm's tree does not bear
the statement out. Not emitted from any tree field today; reserved so that
"what did later authors say he did" has a home, and so the derived
comparison feeds the citation-error part of the eval.

### `editorial`

The node's `editorial` block emitted as a claim of its own, so a question
can ask whether a placement is the paper's or the editor's. Fields:
`inferred` (`true`, or the list of inferred fields), `corrections` (a JSON
Merge Patch over the node: every key it touches is printed in error, and
its value is what the editor reads instead; `null` deletes a printed field
that is wrong with nothing known to replace it; an array is restated
whole), `basis`. The patch follows the node's shape: Bell 1975 cites
"Bell, 1974" for a paper that appeared in 1976, so its corrections are
`authority: {auth: null, year: null, source: 1976_bell.b.m}`, deleting the
printed credit and naming the work. The claim it qualifies carries the
same block, so both directions are answerable.

### `absence`

An auditor's statement that the source prints none of a kind for a node:
a node's `null` (G11) made a claim, so the tools can answer for one taxon.
Emitted on a primary, non-cited, named node of any rank, after its
material claims, one per coverage kind the node nulls and carries no value
for, in this order:

| `absenceOf` | emitted when |
|---|---|
| `material` | `material` is null |
| `occurrences` | `occurrences` and/or `ranges` is null, neither has a value, and no `material` entry has a `horizon` or a `locality` |
| `illustrations` | `illustrations` is null |
| `synonymy` | `synonyms` is null |
| `types` | `type` is null |
| `skeleton` | `children` is null (on a node above the species level: the source places nothing under it) |

Fields: the shared record, `absenceOf`, and `fields`, the node's fields
that are null for that kind (`['occurrences', 'ranges']`). Nothing is emitted
for a file-level `unused`, which the source-level `na` already says. The
claim has no `audit.coverageKind`, so the manifest's per-kind counts and
cross-checks ignore it; it does appear in the per-kind `claims` counts.
Ids are numbered per kind, so no other claim's id depends on it.
`statements` words it ("no specimens cited", "no locality or range given",
"not figured", "no synonymy given", "no type stated", "nothing placed under
it") and selects it with the kind it speaks of: `specimens` and `material`
(material), `occurrences`, `illustrations`, `acceptance` (synonymy), `act`
(types, unless an `act_kind` other than `type` is asked), `placement`
(skeleton), and every one with
`kind='absence'`; with a source named, `kind='absence'` instead returns a
table of the source's content for the record, per node and kind. `synonymy` with a named source answers a node with that
absence by a `none` statement block, "<cite> gives no synonymy for <name>".

### `section`

An informal division of a formal group, such as Linnaeus 1758's "Integra",
"Stellatae" and "Radiatae" within *Asterias* or a descriptive heading in a
genus list. A section has no taxonomic status, so it is no placement; it is
a span of siblings in a taxonomy with a record of its own in
`data/sections.yaml`, keyed by its name like a genus (`integra`);
`needsQualification: true` adds the authority suffix
(`integra_linnaeus_1758`), since a section's first user is often
unknowable. The tree marks it with
`sectionStart` (an object: `section`, the record's key, and optionally
`citedAs`, `pages`, `new`, `designation`, `notes`) on its first sibling and `sectionEnd` (the key)
on its last, both in one `children` list, both markers on one node for a
one-sibling section. The span is those siblings from start to end,
inclusive, each with its subtree; a section never crosses a level. Within
one sibling list sections may nest but not interleave, and the loader and
the draft checker report an end with no open start, a start never closed, a
start for a key already open and an interleaving. A section is valid in a
taxonomy only. A marker flagged `new: true` is the section's protologue: the
record's `authority` must be that source. A section record that gives
`pages` is checked against its `new` marker, which must agree on `pages`,
`citedAs` and `designation` where it declares them.

One claim per span, emitted by the start node (a start the list never
closes emits none; the loader reports it). Fields: the shared record (`id`,
`source`, `path`, `tree`, `audit`; no `printedAttribution`) and

- `subject` and `section`: the section's key. The subject is no taxon's, so
  the manifest's per-taxon source lists and the store's `by_subject` index
  leave a `section` claim out.
- `name`: the record's `name`, or its `designation` when the name is null.
- `members`: the record keys of the named siblings in the span, in list
  order; a sibling with no `taxon`, `openTaxon` or `mineralTaxon` is a
  member by path only.
- `memberPaths`: the path of every sibling in the span, in list order (a
  sibling's subtree is no member).
- `endPath`: the path of the node that closes the span (the start node's
  own for a one-sibling span).
- `new` (`true`), `citedAs`, `designation`, `pages`, `notes`: from the
  `sectionStart` marker, when given.
- `editorial`: the marker's own block, which replaces the node's on this
  claim; `inferred: true` on it makes the claim `inferred`, and a list
  gives `inferredFields` (usually `[new]`: whether a source introduces a
  section is rarely explicit).

The claim has no `audit.coverageKind`; it appears in the per-kind `claims`
counts only. No tool reads it yet: the tools, `statements` included, leave
it out, and queries and output over sections are deferred.

## Derived coverage

`phylohist/table/manifest.json` holds, per source record (every key in
`sources.yaml`, whether or not a tree exists: `tree: false` is how "the
paper is recorded but not yet entered" is derived), the declared `audit`,
the counts of claims by kind, by `actKind` and by `materialKind`, the
counts by coverage kind (`derived`, editor-inferred claims excluded), and
`inconsistencies`. A source alias (`aliasOf`, a key citing a paper by
some of its authors) has a row with only its `citation` and `aliasOf`,
and the resolver answers it with its target. Per taxon, the sources with any claim about it, in
publication-year order. And `authors`, every author key with its
surname, so a printed attribution (`auth: [bell.b.m]`) renders by field,
and `holotypeConflicts`. Coverage is declared by a reviewer and counted by
the extractor; they are cross-checked, never conflated (G1): a source
declaring `all` or `partly` for a kind with no derived claims, or `none`
or `na` with any, is an inconsistency row for the editor to settle either
way. `scripts/claims.py --inconsistencies` prints the rows with the
claims behind them and the review file to check against, and
`tests/test_claims.py` fails while any row exists, so a new one cannot
land unnoticed.

Six kinds, `material`, `occurrences` (the node fields `occurrences` and
`ranges`), `illustrations`, `synonymy` (`synonyms` and `non`), `types`
(`type`) and `skeleton` (`children`), are also read from the tree itself (G11): `claims.derived_coverage(roots)` walks the
primary, non-cited, named nodes of a source's taxonomy trees (a cladogram
prints no material). A kind whose fields the file lists as `unused` is
`na` (for `synonymy`, `unused: [synonyms]`; for `types`, `unused: [type]`;
`skeleton` has no `unused` form and is never `na`).
Otherwise, when no node writes a `null` for the kind's fields, it is `None` and declares nothing: a value
records what the source prints, not that the file was audited for it. When
some node writes a null, the kind is `all` if no node lacks the fields
(`partly` if a material entry has `listComplete: false`), and `partly` if
some node does. Each node counts at the rank it sits at (the `rank` of
its placement claim, above). For `material` and `illustrations` only the
species-level nodes (species, subspecies, variety) are counted, since
specimens are cited and figures drawn for species; `occurrences` counts
every named
node, and a node whose `material` entry has a `horizon` or a `locality` counts as
carrying it; an entry's `horizon: null` or `locality: null` counts too, and
writes a null for the kind. `synonymy` counts every named node of every rank: a node carrying
`synonyms` or `non`, as a value or a null, is present (a `non` list is a
synonymy of rejected names), and only `synonyms: null` writes a null (the
loader rejects it beside a `non` list). `types` counts the named genus
and subgenus nodes only, since a species' type is a specimen: a
placeholder (an unnamed or open genus) has no type and is not counted, and
a family's `type` or `type: null` may be written and is not counted. A
genus is present when it carries `type`, a node or a null, or has a child
marked `isType` (the older form of the same statement); only `type: null`
writes a null. `skeleton` counts the named nodes above the species level,
genus and subgenus included (any rank but the species-level ones, so a
node at no rank, written or recorded, or a `section` node counts, and a placeholder, a bin with no members of its own,
does not): `children` as a list or as a null is present, and only
`children: null` writes a null. A genus with no `children` is a genus whose
species are not yet entered, since a source often lists no species; a
species-level node may not write the null, since infraspecific names are
rare enough to be entered when present, and absent `children` on a node
above the species level means the subtree is not entered.
Each source row carries `derivedCoverage` (this raw result)
and `coverage`, the effective map: the declared value for `newTaxa` and
`phylogeny`, and for the six node-state kinds the derived
value when there is one, else the declared one. Each claim's `audit.coverage` and the gap statements read
the effective map. A kind the tree derives is not declared as well: when
the derived value is not `None` and `audit.coverage` declares the kind at
all, an inconsistency row says "declared X but derived from the tree (Y);
remove the declaration", whether or not the two agree. A source whose
tree writes nulls therefore declares `newTaxa` and `phylogeny` only. The
three material kinds have no claim-count check; `synonymy`, `types` and
`skeleton` keep it for a source that writes no null of the kind and so
derives nothing, until a null derives it. `absence` claims are not
counted under any coverage kind.

`holotypeConflicts` is roadmap F5, a report and never a failure: one row
per taxon (`subject`) whose holotype is a different specimen in two
sources, `{taxon, holotypes: [{source, ids, joinKeys, claim}]}` with one
entry per holotype claim, in source year order (an unnumbered holotype's
`labels` ride beside). A holotype's identity is the set of its `joinKeys`,
else its `labels`, else its printed `ids`; two are the same specimen when
those sets intersect, or when a `sameAsLinks` pair ties them (directly or
through a chain, in either direction). A claim marked `uncertain` is ignored, and a source
that gives the taxon a `lectotype` or `neotype` does not enter the
comparison, since its selection supersedes the earlier holotype.
`scripts/claims.py --inconsistencies` prints the rows after the per-source
ones; they add nothing to its exit status and `tests/test_claims.py` does
not fail on them.

## What the vocabulary does not do

- No consensus and no "current name": every claim is one source's.
- No merging of spellings (B28): a lookup folds ligatures, diacritics,
  hyphens and spaces (G10) to find records, and the claims keep the key
  as cited.
- No rank inference beyond the genus or species a node leaves implicit:
  a node that writes `rank` sits at the rank written, and one that
  writes none is a genus or a species when its record is a named one of
  those groups, and otherwise takes its record's rank (`rank`, under the
  placement claim).
- No inference from absence: a kind with no claims for a source means
  "not captured", and only the declared coverage can say whether the paper
  prints any.
- No diagnoses (roadmap D10, done 2026-09-27): who published what
  systematic information where, with locators, is the data's scope;
  the text of a printed diagnosis is not.

## Reading the table

Three more generated files sit beside the claims.
`phylohist/table/repositories.json`
is `data/repositories.yaml` as the load read it (the corpus's
`repositories`), keys sorted,
each entry's `name`, `type`, `subject`, `within`, `prefixes`, `otherNames` and
`place` as present: the store reads it to split a catalog number a reader
types into its holder and its bare number.
`phylohist/table/names.json` has
one row per taxon record: name, rank (null for a record written `rank:
null`), kind (`primary`; for a derivative
the field naming its target, `altSpellingOf`, `altGenderOf`,
`latinSpellingOf`, `vulgarSpellingOf` or `altRankOf`, as
`phylohist/derivatives.py` lists them; `placeholder`), `mineral: true` on a
mineral formation's name, the record a variant derives from (`of`, one
link, which may itself be a variant), the authority as displayed and its resolved source, and the
folded lookup forms (`phylohist/names.py`). A section has no row there: its
record is in `data/sections.yaml` and only its `section` claim names it.
Each manifest source row
carries a `citation` so a source can be named as a reader cites it.

Answers are assembled from **blocks** (`phylohist/blocks.py`): data,
never text. A block has a type, an id (a hash of its content), the
parameters that produced it, the claim ids it rests on, and a payload
that keeps keys, names, ranks, sources, years and claim ids on every
node and cell. Six types, one per answer shape: `classification` (a
tree as a source prints it), `chains` (one line per source: the taxa
from a higher taxon down to a record), `timeline` (one line per source
in year order: what it does with a name), `table` (typed columns; a
cell holds several values when one source places a record twice),
`list` (a synonymy, the printed forms, the statements about a
record, or the citations of one specimen, under a heading), `statement` (a gap, an absence). `validate`
confirms every id and key against the store; `compose` makes an answer
of blocks with a one-line header and an optional question back.
Rendering is a registry of styles (`phylohist/render.py`): `text` and
`markdown`; `json` is the block. A new style is one function and a
registration.

The renderings follow the community's conventions. The listing is a
Systematic Paleontology section: rank words on the headings above the
species level (the paper's rank where it writes one, else the genus
its record leaves implicit or the record's own rank), the type species as its own line under the genus, a new
taxon marked by the rank's abbreviation (`fam. nov.`, `gen. nov.`,
`sp. nov.`), `emend.`, `restr.`, `nom. transl.`, `nom. correct.` and
`nom. subst.` after the name, `?` for a provisional or questionable
name, `=` lines for the synonymy:

    Family Rhenopyrgidae fam. nov.
      Genus Rhenopyrgus
        Type species. Rhenopyrgus coronaeformis
        Rhenopyrgus coronaeformis
          = Pyrgocystis coronaeformis
        Rhenopyrgus whitei sp. nov.

A listing is headed by its source, the tree indented under it, so a
list of listings reads source by source. An `or` entry (another name the
source prints for the node's position, choosing neither) reads on the
node's line, "Genus Pentacrinites or Pentacrinus", and the `or` name
matches wherever its node does: `contents`, `placements`, `history`,
`statements` and the closures treat the position as each name's own
(`placement`, `via: or`).

A block's heading names the combination that was asked for with the
recorded author, in parentheses when the corpus knows the name is a
recombination: "Pyrgocystis grayae Bather 1915", "Rhenopyrgus grayae
(Bather 1915)", "Rhenopyrgidae Holloway & Jell 1983". The original
combination is the record's placement in its authority's paper when
that tree is entered, else the one a synonymy entry gives, else the
parent recorded with it; when none is on record the author is shown
without parentheses. A placeholder reads in the source's words ("Order
uncertain", "Unnamed family", "Pyrgocystis sp. a"), never as a key.
Rank words otherwise appear only in a rank column or a heading; sources
are always the short citation; pages read "p. 118" or "pp. 120–122".

Species-group names are shown as the combination the source uses: the
nearest genus up the node's chain, a subgenus between in parentheses,
the species above a variety, then the epithet ("Rhenopyrgus grayae",
"Pyrgocystis (Rhenopyrgus) coronaeformis", "Genus species var.
epithet"); a subgenus reads "Genus (Subgenus)". A species recombined
into another genus appears once per combination in every table, since
each is a name of its own; a cited name takes its original combination
from the synonymy entry, or the genus of the name it is cited under.
Where a source lists a species with no genus above it (thirteen nodes in
eight old sources) the epithet alone is shown: the corpus does not
invent a genus; an unnamed species with a printed designation shows it
("Rhenopyrgus sp. indet. 1"). Every rendering is built from the
recorded fields: `citedAs`, the line as printed, is kept on the node
and every claim and is searchable, but it reaches a reader only through
`printed_forms`; what an answer needs from the printed line is captured
as a field. No authority is
appended. An epithet is not a name on its own: species-group records
relate to one another only through an explicit spelling link (*procera*
/ *procerum*), never by a shared epithet, so *Nolichuckia casteri* and
*Timeischytes casteri* are unrelated names.

The closures (`phylohist/closure.py`) are the execution layer:
descendants of a set across every source (transitive within a source,
through accepted synonyms and through the same name at other ranks),
ancestors with each source's chain (alternative placements and
placeholders marked), the sources partitioned by the placement they
give, and the measurement a trajectory asks for (positions and ranks
with papers, co-author sets and years; the latest; the last paper for
each earlier one).

The store (`phylohist/store.py`) reads only these files and builds
the blocks; `phylohist/resolve.py` turns printed names and citations
into keys, and `phylohist/words.py` phrases what the blocks carry. The
tools (`phylohist/tools.py`) are the surface over the store: they return
blocks; the CLI (`phylohist <tool>`, `--style`), the MCP server
(`phylohist-mcp`, `phylohist/mcp.py`, registered by `.mcp.json`) and the
eval runner all go through `tools.call`:

| tool | answers |
|---|---|
| `resolve_name(query, rank)` | which records a printed name can mean, with each record's variants (the same name at other ranks or spellings) and the count of sources with statements about it; empty is the closed-world answer. `rank` restricts the candidates to one rank word, the rank a record was published at or one a source uses it at (a genus first named as a subgenus is found as either), `not ranked` to the records written `rank: null` (`unranked` is the rank word `Unranked`). A mineral formation's name resolves like any named record and is marked `mineral`. Unnamed records (bins, open nomenclature) are never found by name: the words in their designation name other taxa. Keys are lowercase; every tool accepts a key in any case, or a printed name that resolves to one record ("Rhenopyrgus grayae", "Pyrgocystis (Rhenopyrgus) coronaeformis", "Pyrgocystis (Rhenopyrgus)"); a name that can mean several records is refused with the candidates |
| `resolve_source(query)` | the sources a citation can mean ("Dehm 1961", "Holloway & Jell 1983", "Sumrall et al. 2013", "Fay 1967a"): key, citation, year, authors, entered or not; empty means no source in the corpus is that paper. Every `source` parameter accepts a key or the citation as the blocks print it; a citation that can mean several papers is refused with their keys |
| `contents(source, record, depth, synonymy, sources, records, filter, lowest)` | a classification block of what a source places under a record; every source that places it when no source is given, and every tree of each source when no record is. `filter` says how much of the tree a record keeps: `descendants` (the default: the record and everything under it), `ancestors` (the line from the tree's root down to it), `branch` (both) or `all` (the whole tree). Of several records, one under another in the same tree is covered by the one nearest the root; records apart from each other are a block each as `descendants`, and one block per tree, cut to their branches, otherwise. `depth` counts the levels below the record, below the tree's root with `all`, and is refused with `ancestors`. `lowest` is the lowest rank shown, in any case: a taxon at that rank is printed without what is under it, one at a rank below it is left out with all under it, and one at an informal rank or with no rank word is printed and read through; it cuts every line of the tree, those above a record too |
| `placements(records, sources, years, …)` | the matrix: records as rows (variants folded) with their rank, sources as columns in year order, the parent each gives (a rejection marked "; not X"); the schemes measured in the header |
| `descendants(records, …)` | a table over the closure: everything any source places under the records, with how each was reached; what a source places under a position it prints several names for (`via: or`) is under each of them |
| `ancestors(records, …)` | a chains block: each source's chain of taxa above the records, one line per source and position, a position with several names shown with all of them |
| `placed_under(record, parent)` | a chains block of the sources that place the record under the parent, with the taxa between; first and last stated |
| `history(record, include_related, synonymy)` | a timeline: one line per source in year order with the name as used, its position, the acts and the page; the measurement as the heading (the papers, the positions given and the ranks used, each paper at the rank its node sits at); each source's synonymy with `synonymy`; with `years`, only the sources in that span: the parameters report the span asked, the heading the span found |
| `synonymy(record, source)` | the synonymy a source prints under a record, as a list |
| `statements(record, source, kind, act_kind)` | every claim about a record as a sentence with source, year and page, the drill-down; with a source named and nothing of that kind entered, the gap block for it ("nothing of this kind" when the source holds other claims about the record), and with no kind asked the gap names every kind of the source not yet entered; with a source and `kind='absence'`, a table of what the source gives for the record per content kind (members, specimens, occurrences, figures, synonymy, type; one group per node), each `N entered`, `none printed` (the auditor's `absence` claim, or a source coverage of `na` or `all` that leaves none to enter) or `not entered`; above species rank the specimens and figures rows appear only when the node carries some, since those kinds are cited for species, and the type row appears for a genus or subgenus, and at another rank only with a type statement (a `type` node, or a child marked `isType`) or a `types` absence, and the members row (the placements of the node's children, `N entered`, or a `skeleton` absence) appears for a named node above the species level, and at species level only with children entered or a `skeleton` absence; with no kind and an `act_kind` of `type`, or `kind='act'`, the `types` absence is selected too, and `kind='placement'` selects the `skeleton` absence; `kind` is one of the claim kinds other than `section` and `secondhand`, or `occurrences`, `illustrations`, `specimens` for one kind of material, and `act_kind` one of the act kinds: any other value is refused |
| `specimen_history(number, repository, source, label)` | every citation of one specimen, by catalog number as a paper prints it ("UQF 5404", "F. 5404"): a list of the specimen claims whose `joinKeys` hold the number's key (`<repository>:<folded bare number>`, built as the extractor builds it) and those whose printed range contains it, one line per claim in year order: the role ("holotype of X") or, with none, "cited under X", "(doubtfully assigned)", the number as printed when it is not the one asked about (or "in the run …"), and the figures tied to it (locator notes left out) or "not figured"; for an entry with a run or several numbers only the figures whose own `of` names the number asked about, and nothing about figures when none does unless the claim is `figured: false`. The prefix names the repository; a number without one, or with a shared prefix, takes `repository` (a registry key, name or prefix, or an institution with one specimen register within it; the block's parameter is the register's key), and without it the result is the `absent` statement, naming the competing repositories when the prefix is shared. A specimen with no number is asked for by `source` and `label` (the specimen claim of that source one of whose labels matches, folded; no match is the `absent` statement, worded `the specimen "A" of Bather 1914`); with neither a number nor both of them the call is refused. The heading names what was asked (`Specimen UQF 5404 (holder)` or `Specimen "A" of Bather 1914`). Either way every claim carrying the key asked for or a key tied to it is listed (a `sameAsLinks` pair in either direction, directly or through a chain; a join key is one specimen in every claim that carries it), with the claims whose printed run holds one of those join keys, still in year order. A line reached only through a link names the one number (with its prefix) or label (in double quotes) the link ties, as `as ELI HS18` or `as "A"`, shows only that specimen's figures when the claim lists several numbers or labels, and ends `(the same specimen according to Bather 1914)`, naming the source that carries the link, or `(the same specimen, editor's inference)` when the carrying claim's `inferredFields` lists `sameAs`. By source and label, a claim with several labels shows only the figures whose `of` names the label asked about. A claim whose numbers or labels the editor corrects (`corrected`) is found by either reading and gives both, `as USNM 57644–57645, printed in error; read as USNM 57643`, in place of the number or run wording; its figures are those of the corrected reading (a figure's `of` as corrected), so a line found by a number only the printed reading holds says nothing of figures |
| `gap(source, kind)` / `gap(name=…)` | the contract's sentence for what is not yet entered, or for a name no source carries |
| `printed_forms(record, source)` | each form a source prints, verbatim (folded to one line in text and markdown; the claim keeps its line breaks), with the page; the usages of the record's spelling variants, since a variant is itself a printed form of the name, whichever spelling is asked for; when the named source recorded no verbatim form, the heading as its listing is entered, marked as such |
| `source_coverage(key)` | the raw coverage view |

A **plan** (`phylohist/plan.py`) is an answer as data before it is
built: a one-line header stating the parameters chosen, the blocks in
order, each a tool and the parameters that matter, and a question back
when a parameter is genuinely ambiguous. `validate` checks a plan
against the tool surface; `execute` builds the composition, one tool
call per block, and reports what could not be built (an ambiguous name
or citation lists what it can mean; a block the corpus holds nothing for
says what to plan instead, the record a source lists a spelling under or
the gap for a source with nothing or part entered). `phylohist plan <file>` executes
a plan written by hand; the MCP server's `plan` tool executes one a
chat model states and returns the rendered answer; the eval's expected
answers are plans; in the runner's planner mode the model resolves
names and citations and then states a plan, never seeing the blocks.

`tests/test_tools.py`, `tests/test_closure.py`, `tests/test_blocks.py`
and `tests/test_cli.py` check the tools, the worked example of
`notes/development/structured-answers.md`, the renderings and the subcommands.

## Worked examples

### Holloway & Jell 1983, *Rhenopyrgus* (`data/trees/1983_holloway_jell.yaml`)

The node sits at `taxonomies/0/children/0/children/0/children/0`: class
Edrioasteroidea, placeholder "order uncertain", family Rhenopyrgidae,
genus *Rhenopyrgus*. It yields:

- `placement`: subject `rhenopyrgus`, parent `rhenopyrgidae`, position 0,
  `printedAttribution: as-record`; the genus node has no `pages`, so the
  claim has none.
- The parent yields `act` `new` (Rhenopyrgidae is `new: true`) and its own
  `placement` under `edrioasteroidea-order-uncertain_holloway_jell_1983`
  with `parentPlaceholder: uncertain`; the placeholder's own claims carry
  `placeholder: uncertain`.
- Under the genus, *coronaeformis* yields `act` `type`, and its `synonyms`
  entry yields a `usage` and an `acceptance` with `parents: [pyrgocystis]`:
  the original combination *Pyrgocystis coronaeformis*.
- `audit`: state `partial`; coverage `skeleton: all`, `synonymy: partly`,
  `material: none`.

### Ewin et al. 2020, *grayae* (`data/trees/2020_ewin_martin.m_isotalo_zamora.yaml`)

The species node has five `synonyms` entries, none with a name field, so
each is a usage of *grayae* by the cited source, and each is an
`acceptance` with `stance: accepts`, `citesSource` and the cited pages:
`1915b_bather` p. 58 with plate 3 figures 1–2, `1983_holloway_jell`
p. 1004, `1985_smith.a.b` p. 732 with text-figure 11, and two entries for
`2013_sumrall_heredia_rodríguez.c.m_mestre` (figure 1; p. 773). The first
and fourth carry `parents: [pyrgocystis]`. None carries the species
node's `pages`. The node's one pairing of horizon `farden-member` and locality
`lady-burn-starfish-bed` yields an `occurrence` claim, emitted first, and its `material` entries yield
`specimen` claims after it: the holotype claim has `role: holotype`,
`prefix: NHMUK E`, `numbers: [23470]`, `ids: [NHMUK E 23470]`,
`repository: nhmuk-e` with `repositoryVia: file` (the file's `prefixes` map),
`joinKeys: [nhmuk-e:23470]`, `horizonKey: farden-member` and
`localityKey: lady-burn-starfish-bed`; the next entry has no role, since the paper attaches none.

### Fay 1962, *ottawaensis* (`data/trees/1962_fay.yaml`)

`act` `type` on `ottawaensis_whiteaves_1897`, carrying `editorial:
{inferred: [isType], basis: "Fay never prints \"type species\"; the genus is
monotypic (p. 201)"}`, plus a separate `editorial` claim with the same
block. A question "does Fay fix the type species?" is answered from the
act claim's `inferred: true`: the flag is the editor's, and the paper
prints monotypy, so the manifest does not count it against the declared
`types: na`. The first `material` claim is the entry for No. 752: it has
`role: lectotype`, `numbers: [752]`, `repository: gsc` with
`repositoryVia: explicit` (the number is printed "Canadian Geological Survey
752", kept as `asPrinted`, with no prefix to map), `joinKeys: [gsc:752]`, and an entry-level
`editorial` block (`inferred: [role]`, with the basis) that is the claim's
`editorial`, with `inferredFields: [role]`; the paper prints "Holotype" in a
caption and "syntype" in the text, and the editor reads lectotype. The
second claim is the lost syntype lent to Hudson, which has `labels` and
`status: lost` and no catalog number, so `ids` is empty and there are no
`joinKeys`. Both carry the node's `notes` quoting "Holotype, 752" beside
"labelled a syntype", so both printed words are returned.
