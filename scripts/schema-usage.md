# Schema usage census

**Generated** by `scripts/schema_audit.py` -- do not edit by hand.
Narrative analysis of these numbers is in `notes/audits/schema-audit.md`.

Counts are *distinct instance locations* that reached a given schema
location, measured from the `json-schema-engine` verbose output tree.

## 1. Unreached schema locations

Schema locations no data anywhere reaches. A nested location is listed
even when its parent is also unreached, so read parents first.

| `$defs` | unreached locations |
|---|---|
| `actAndModifierFields` | `phylogeny#/$defs/actAndModifierFields/properties/recombined/oneOf/1`<br>`phylogeny#/$defs/actAndModifierFields/properties/restrictedBy`<br>`phylogeny#/$defs/actAndModifierFields/properties/restrictedBy/items` |
| `article` | `phylogeny#/$defs/article/oneOf/2`<br>`phylogeny#/$defs/article/properties/reading` |
| `authority` | `phylogeny#/$defs/authority/oneOf/3/not`<br>`phylogeny#/$defs/authority/oneOf/3/not/anyOf/0`<br>`phylogeny#/$defs/authority/oneOf/3/not/anyOf/1`<br>`phylogeny#/$defs/authority/oneOf/3/not/anyOf/2`<br>`phylogeny#/$defs/authority/oneOf/3/not/anyOf/3`<br>`phylogeny#/$defs/authority/properties/auctt/oneOf/1` |
| `catalogNumber` | `phylogeny#/$defs/catalogNumber`<br>`phylogeny#/$defs/catalogNumber/oneOf/0`<br>`phylogeny#/$defs/catalogNumber/oneOf/1`<br>`phylogeny#/$defs/catalogNumber/oneOf/1/items` |
| `citedAct` | `phylogeny#/$defs/citedAct`<br>`phylogeny#/$defs/citedAct/properties/by` |
| `citedWork` | `phylogeny#/$defs/citedWork/anyOf/1` |
| `cladisticFields` | `phylogeny#/$defs/cladisticFields/properties/data`<br>`phylogeny#/$defs/cladisticFields/properties/data/additionalProperties` |
| `editorialObject` | `phylogeny#/$defs/editorialObject/properties/corrections/not`<br>`phylogeny#/$defs/editorialObject/properties/corrections/not/anyOf/0`<br>`phylogeny#/$defs/editorialObject/properties/corrections/not/anyOf/1`<br>`phylogeny#/$defs/editorialObject/properties/corrections/not/anyOf/2`<br>`phylogeny#/$defs/editorialObject/properties/corrections/properties/authority/properties/in`<br>`phylogeny#/$defs/editorialObject/properties/corrections/properties/authority/properties/in/items` |
| `entryRef` | `phylogeny#/$defs/entryRef`<br>`phylogeny#/$defs/entryRef/oneOf/0`<br>`phylogeny#/$defs/entryRef/oneOf/1`<br>`phylogeny#/$defs/entryRef/properties/label`<br>`phylogeny#/$defs/entryRef/properties/number`<br>`phylogeny#/$defs/entryRef/properties/prefix` |
| `entryRefOrNumber` | `phylogeny#/$defs/entryRefOrNumber/oneOf/1` |
| `eon` | `phylogeny#/$defs/eon` |
| `era` | `phylogeny#/$defs/era` |
| `figureLocatorFields` | `phylogeny#/$defs/figureLocatorFields/properties/non` |
| `horizon` | `phylogeny#/$defs/horizon/properties/biozones`<br>`phylogeny#/$defs/horizon/properties/biozones/items`<br>`phylogeny#/$defs/horizon/properties/sources`<br>`phylogeny#/$defs/horizon/properties/sources/items`<br>`phylogeny#/$defs/horizon/properties/tentative/oneOf/0` |
| `localTimeFields` | `phylogeny#/$defs/localTimeFields/properties/localStageBoundary` |
| `locality` | `phylogeny#/$defs/locality/properties/collectedDate`<br>`phylogeny#/$defs/locality/properties/sources`<br>`phylogeny#/$defs/locality/properties/sources/items`<br>`phylogeny#/$defs/locality/properties/tentative`<br>`phylogeny#/$defs/locality/properties/tentative/oneOf/0`<br>`phylogeny#/$defs/locality/properties/tentative/oneOf/1`<br>`phylogeny#/$defs/locality/properties/tentative/oneOf/1/items` |
| `localityNumber` | `phylogeny#/$defs/localityNumber/not`<br>`phylogeny#/$defs/localityNumber/properties/register` |
| `materialEntry` | `phylogeny#/$defs/materialEntry/not`<br>`phylogeny#/$defs/materialEntry/properties/formerIds`<br>`phylogeny#/$defs/materialEntry/properties/formerIds/items`<br>`phylogeny#/$defs/materialEntry/properties/fragmentOf`<br>`phylogeny#/$defs/materialEntry/properties/horizon/oneOf/1`<br>`phylogeny#/$defs/materialEntry/properties/roleUncertain`<br>`phylogeny#/$defs/materialEntry/properties/sameAs`<br>`phylogeny#/$defs/materialEntry/properties/sameAs/oneOf/0`<br>`phylogeny#/$defs/materialEntry/properties/sameAs/oneOf/1`<br>`phylogeny#/$defs/materialEntry/properties/sameAs/oneOf/1/items`<br>`phylogeny#/$defs/materialEntry/properties/tentative` |
| `occurrence` | `phylogeny#/$defs/occurrence/properties/notes`<br>`phylogeny#/$defs/occurrence/properties/tentative` |
| `occurrenceTentative` | `phylogeny#/$defs/occurrenceTentative`<br>`phylogeny#/$defs/occurrenceTentative/items` |
| `person` | `phylogeny#/$defs/person/properties/suffix` |
| `publication` | `phylogeny#/$defs/publication/properties/type` |
| `range` | `phylogeny#/$defs/range/properties/editorial` |
| `relationalFields` | `phylogeny#/$defs/relationalFields/properties/type/oneOf/1` |
| `sameAsLink` | `phylogeny#/$defs/sameAsLink`<br>`phylogeny#/$defs/sameAsLink/oneOf/0`<br>`phylogeny#/$defs/sameAsLink/oneOf/1`<br>`phylogeny#/$defs/sameAsLink/properties/labels`<br>`phylogeny#/$defs/sameAsLink/properties/numbers`<br>`phylogeny#/$defs/sameAsLink/properties/numbers/items`<br>`phylogeny#/$defs/sameAsLink/properties/of`<br>`phylogeny#/$defs/sameAsLink/properties/prefix`<br>`phylogeny#/$defs/sameAsLink/properties/source` |
| `sectionRecord` | `phylogeny#/$defs/sectionRecord/properties/authority/not` |
| `taxonRecord` | `phylogeny#/$defs/taxonRecord/properties/authority/not`<br>`phylogeny#/$defs/taxonRecord/properties/holotype/additionalProperties/items/items` |
| `timeFields` | `phylogeny#/$defs/timeFields/properties/eon`<br>`phylogeny#/$defs/timeFields/properties/era`<br>`phylogeny#/$defs/timeFields/properties/seriesBoundary`<br>`phylogeny#/$defs/timeFields/properties/stageRange` |
| `typeNode` | `phylogeny#/$defs/typeNode/properties/fixedBy` |

## 2. Property frequency by `$defs`

`data %` is the share of that container's instances carrying the
property.

### `actAndModifierFields` -- 6372 instances in `data/`

| property | data | data % |
|---|---|---|
| `new` | 1722 | 27.0% |
| `isType` | 348 | 5.5% |
| `emended` | 62 | 1.0% |
| `pars` | 21 | 0.3% |
| `translated` | 19 | 0.3% |
| `emendedBy` | 15 | 0.2% |
| `term` | 11 | 0.2% |
| `group` | 10 | 0.2% |
| `nudum` | 10 | 0.2% |
| `recombined` | 5 | 0.1% |
| `restricted` | 2 | 0.0% |
| `restrictedBy` | 0 | 0.0% |

### `article` -- 440 instances in `data/`

| property | data | data % |
|---|---|---|
| `authors` | 440 | 100.0% |
| `pubDate` | 439 | 99.8% |
| `volume` | 347 | 78.9% |
| `title` | 320 | 72.7% |
| `identifiers` | 310 | 70.5% |
| `pages` | 286 | 65.0% |
| `journal` | 277 | 63.0% |
| `number` | 219 | 49.8% |
| `identifiers.url` | 208 | 67.1% |
| `book` | 162 | 36.8% |
| `processDates` | 107 | 24.3% |
| `identifiers.doi` | 80 | 25.8% |
| `notes` | 74 | 16.8% |
| `processDates.accepted` | 69 | 64.5% |
| `processDates.received` | 57 | 53.3% |
| `audit` | 48 | 10.9% |
| `audit.notes` | 48 | 100.0% |
| `audit.state` | 48 | 100.0% |
| `audit.coverage` | 30 | 62.5% |
| `processDates.online` | 29 | 27.1% |
| `plates` | 28 | 6.4% |
| `identifiers.jstor` | 25 | 8.1% |
| `processDates.revised` | 19 | 17.8% |
| `series` | 16 | 3.6% |
| `articleNumber` | 11 | 2.5% |
| `processDates.read` | 11 | 10.3% |
| `seen` | 5 | 1.1% |
| `processDates.submitted` | 4 | 3.7% |
| `processDates.transmitted` | 4 | 3.7% |
| `chapter` | 3 | 0.7% |
| `processDates.conferenceEnd` | 3 | 2.8% |
| `processDates.conferenceStart` | 3 | 2.8% |
| `processDates.issued` | 3 | 2.8% |
| `translationOf` | 2 | 0.5% |
| `translations` | 2 | 0.5% |
| `/oneOf/3.inPrep` | 1 | 100.0% |
| `editors` | 1 | 0.2% |
| `inPrep` | 1 | 0.2% |
| `processDates.printed` | 1 | 0.9% |
| `processDates.published` | 1 | 0.9% |
| `processDates.resubmitted` | 1 | 0.9% |
| `processDates.unknown` | 1 | 0.9% |
| `quotes` | 1 | 0.2% |
| `reading` | 0 | 0.0% |

### `authority` -- 3172 instances in `data/`

| property | data | data % |
|---|---|---|
| `source` | 2265 | 71.4% |
| `auth` | 884 | 27.9% |
| `year` | 875 | 27.6% |
| `pages` | 532 | 16.8% |
| `illustrations` | 151 | 4.8% |
| `attributedTo` | 37 | 1.2% |
| `in` | 29 | 0.9% |
| `ex` | 15 | 0.5% |
| `notes` | 15 | 0.5% |
| `auctt` | 3 | 0.1% |

### `citationFields` -- 10162 instances in `data/`

| property | data | data % |
|---|---|---|
| `citedAs` | 1456 | 14.3% |

### `cladisticFields` -- 793 instances in `data/`

| property | data | data % |
|---|---|---|
| `outgroup` | 19 | 2.4% |
| `matrix` | 8 | 1.0% |
| `bootstrap` | 6 | 0.8% |
| `data` | 0 | 0.0% |

### `editorialObject` -- 144 instances in `data/`

| property | data | data % |
|---|---|---|
| `basis` | 144 | 100.0% |
| `inferred` | 112 | 77.8% |
| `corrections` | 32 | 22.2% |
| `corrections.authority` | 24 | 75.0% |
| `corrections.authority.source` | 22 | 91.7% |
| `corrections.authority.auth` | 10 | 41.7% |
| `corrections.authority.year` | 10 | 41.7% |
| `corrections.authority.in` | 0 | 0.0% |

### `figureLocatorFields` -- 988 instances in `data/`

| property | data | data % |
|---|---|---|
| `figures` | 887 | 89.8% |
| `plate` | 510 | 51.6% |
| `page` | 443 | 44.8% |
| `textFigures` | 79 | 8.0% |
| `notes` | 37 | 3.7% |
| `non` | 0 | 0.0% |

### `horizon` -- 144 instances in `data/`

| property | data | data % |
|---|---|---|
| `unit` | 140 | 97.2% |
| `biozone` | 55 | 38.2% |
| `notes` | 19 | 13.2% |
| `biota` | 14 | 9.7% |
| `biozoneRange` | 6 | 4.2% |
| `editorial` | 3 | 2.1% |
| `tentative` | 2 | 1.4% |
| `fauna` | 1 | 0.7% |
| `biozones` | 0 | 0.0% |
| `sources` | 0 | 0.0% |

### `identificationFields` -- 7165 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxon` | 6457 | 90.1% |
| `openTaxon` | 306 | 4.3% |
| `aff` | 18 | 0.3% |
| `cf` | 16 | 0.2% |
| `designation` | 2 | 0.0% |
| `mineralTaxon` | 2 | 0.0% |

### `illustration` -- 988 instances in `data/`

| property | data | data % |
|---|---|---|
| `of` | 616 | 62.3% |
| `depicts` | 547 | 55.4% |
| `uncertain` | 2 | 0.2% |

### `localTimeFields` -- 221 instances in `data/`

| property | data | data % |
|---|---|---|
| `localSeries` | 55 | 24.9% |
| `localSeriesModifier` | 19 | 8.6% |
| `localStage` | 10 | 4.5% |
| `localSeriesRange` | 9 | 4.1% |
| `localPeriod` | 4 | 1.8% |
| `localStageRange` | 2 | 0.9% |
| `localSeriesBoundary` | 1 | 0.5% |
| `localStageModifier` | 1 | 0.5% |
| `localStageBoundary` | 0 | 0.0% |

### `locality` -- 165 instances in `data/`

| property | data | data % |
|---|---|---|
| `location` | 165 | 100.0% |
| `localityNumbers` | 46 | 27.9% |
| `mapSheet` | 31 | 18.8% |
| `notes` | 18 | 10.9% |
| `landSurvey` | 13 | 7.9% |
| `coordinatesAsPrinted` | 4 | 2.4% |
| `collectedBy` | 2 | 1.2% |
| `editorial` | 1 | 0.6% |
| `paleocontinent` | 1 | 0.6% |
| `collectedDate` | 0 | 0.0% |
| `sources` | 0 | 0.0% |
| `tentative` | 0 | 0.0% |

### `localityNumber` -- 60 instances in `data/`

| property | data | data % |
|---|---|---|
| `number` | 60 | 100.0% |
| `prefix` | 29 | 48.3% |
| `register` | 0 | 0.0% |

### `locationFields` -- 7165 instances in `data/`

| property | data | data % |
|---|---|---|
| `illustrations` | 246 | 3.4% |

### `materialEntry` -- 393 instances in `data/`

| property | data | data % |
|---|---|---|
| `numbers` | 343 | 87.3% |
| `prefix` | 332 | 84.5% |
| `role` | 244 | 62.1% |
| `locality` | 243 | 61.8% |
| `horizon` | 240 | 61.1% |
| `asPrinted` | 87 | 22.1% |
| `notes` | 83 | 21.1% |
| `repository` | 31 | 7.9% |
| `count` | 29 | 7.4% |
| `labels` | 29 | 7.4% |
| `preparation` | 17 | 4.3% |
| `collectedBy` | 10 | 2.5% |
| `editorial` | 8 | 2.0% |
| `localityNumbers` | 8 | 2.0% |
| `collectedDate` | 7 | 1.8% |
| `holder` | 6 | 1.5% |
| `parts` | 6 | 1.5% |
| `castOf` | 3 | 0.8% |
| `uncertain` | 2 | 0.5% |
| `examined` | 1 | 0.3% |
| `listComplete` | 1 | 0.3% |
| `roleAct` | 1 | 0.3% |
| `status` | 1 | 0.3% |
| `formerIds` | 0 | 0.0% |
| `fragmentOf` | 0 | 0.0% |
| `roleUncertain` | 0 | 0.0% |
| `sameAs` | 0 | 0.0% |
| `tentative` | 0 | 0.0% |

### `materialsFields` -- 6372 instances in `data/`

| property | data | data % |
|---|---|---|
| `material` | 182 | 2.9% |
| `ranges` | 113 | 1.8% |
| `occurrences` | 69 | 1.1% |
| `localities` | 58 | 0.9% |
| `horizons` | 56 | 0.9% |

### `metaFields` -- 7165 instances in `data/`

| property | data | data % |
|---|---|---|
| `notes` | 586 | 8.2% |
| `editorial` | 131 | 1.8% |

### `modularDate` -- 439 instances in `data/`

| property | data | data % |
|---|---|---|
| `year` | 439 | 100.0% |
| `month` | 104 | 23.7% |
| `day` | 42 | 9.6% |
| `/then/oneOf/2.day` | 24 | 100.0% |
| `/then/oneOf/2.month` | 24 | 100.0% |
| `/then/oneOf/1.day` | 16 | 100.0% |
| `/then/oneOf/1.month` | 16 | 100.0% |
| `months` | 6 | 1.4% |
| `/then/oneOf/0.day` | 2 | 100.0% |
| `/then/oneOf/0.month` | 2 | 100.0% |
| `season` | 1 | 0.2% |

### `occurrence` -- 30 instances in `data/`

| property | data | data % |
|---|---|---|
| `locality` | 30 | 100.0% |
| `horizon` | 27 | 90.0% |
| `notes` | 0 | 0.0% |
| `tentative` | 0 | 0.0% |

### `person` -- 400 instances in `data/`

| property | data | data % |
|---|---|---|
| `given` | 400 | 100.0% |
| `surname` | 400 | 100.0% |
| `birth` | 125 | 31.2% |
| `death` | 123 | 30.8% |
| `suffix` | 0 | 0.0% |

### `phylogeny` -- 36 instances in `data/`

| property | data | data % |
|---|---|---|
| `tree` | 36 | 100.0% |
| `treeType` | 36 | 100.0% |
| `methodology` | 18 | 50.0% |
| `notes` | 7 | 19.4% |
| `characteristics` | 1 | 2.8% |

### `publication` -- 197 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 197 | 100.0% |
| `editors` | 10 | 5.1% |
| `place` | 8 | 4.1% |
| `publisher` | 8 | 4.1% |
| `notes` | 6 | 3.0% |
| `type` | 0 | 0.0% |

### `range` -- 77 instances in `data/`

| property | data | data % |
|---|---|---|
| `regions` | 37 | 48.1% |
| `asPrinted` | 35 | 45.5% |
| `notes` | 10 | 13.0% |
| `tentative` | 7 | 9.1% |
| `regions/items/oneOf/1.tentative` | 2 | 100.0% |
| `regions/items/oneOf/1.value` | 2 | 100.0% |
| `editorial` | 0 | 0.0% |

### `ranks` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `ranks/items.name` | 32 | 100.0% |
| `ranks/items.informal` | 9 | 28.1% |
| `exceptions/items.name` | 7 | 100.0% |
| `exceptions/items.note` | 7 | 100.0% |
| `exceptions/items.rank` | 7 | 100.0% |
| `suffixes/items.ranks` | 6 | 100.0% |
| `suffixes/items.suffix` | 6 | 100.0% |
| `ranks/items.group` | 5 | 15.6% |
| `ranks/items.endings/items.suffix` | 4 | 100.0% |
| `ranks/items.endings` | 3 | 9.4% |
| `checkedFrom` | 1 | 100.0% |
| `exceptions` | 1 | 100.0% |
| `ranks` | 1 | 100.0% |
| `ranks/items.endings/items.before` | 1 | 25.0% |
| `suffixes` | 1 | 100.0% |

### `relationalFields` -- 6372 instances in `data/`

| property | data | data % |
|---|---|---|
| `synonyms` | 407 | 6.4% |
| `moved` | 83 | 1.3% |
| `type` | 55 | 0.9% |
| `lapsus` | 9 | 0.1% |
| `non` | 7 | 0.1% |
| `or` | 6 | 0.1% |
| `corrected` | 5 | 0.1% |
| `removed` | 5 | 0.1% |
| `substituted` | 3 | 0.0% |
| `lapsusFor` | 1 | 0.0% |

### `repositories` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/additionalProperties.name` | 71 | 100.0% |
| `/additionalProperties.type` | 71 | 100.0% |
| `/additionalProperties.prefixes` | 61 | 85.9% |
| `/additionalProperties.place` | 42 | 59.2% |
| `/additionalProperties.within` | 20 | 28.2% |
| `/additionalProperties.subject` | 15 | 21.1% |
| `/additionalProperties.notes` | 12 | 16.9% |
| `/additionalProperties.otherNames` | 3 | 4.2% |

### `roles` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/additionalProperties.meaning` | 12 | 100.0% |
| `/additionalProperties.regulated` | 12 | 100.0% |
| `/additionalProperties.article` | 6 | 50.0% |
| `/additionalProperties.notes` | 6 | 50.0% |
| `/additionalProperties.equivalent` | 2 | 16.7% |

### `sectionFields` -- 6372 instances in `data/`

| property | data | data % |
|---|---|---|
| `sectionEnd` | 25 | 0.4% |
| `sectionStart` | 25 | 0.4% |
| `sectionStart.section` | 25 | 100.0% |
| `sectionStart.new` | 14 | 56.0% |
| `sectionStart.pages` | 14 | 56.0% |
| `sectionStart.citedAs` | 12 | 48.0% |
| `sectionStart.notes` | 5 | 20.0% |
| `sectionStart.designation` | 3 | 12.0% |
| `sectionStart.editorial` | 1 | 4.0% |

### `sectionRecord` -- 14 instances in `data/`

| property | data | data % |
|---|---|---|
| `authority` | 14 | 100.0% |
| `citedAs` | 14 | 100.0% |
| `name` | 14 | 100.0% |
| `notes` | 5 | 35.7% |
| `/if.name` | 3 | 100.0% |
| `designation` | 3 | 21.4% |
| `needsQualification` | 1 | 7.1% |

### `sourceAlias` -- 4 instances in `data/`

| property | data | data % |
|---|---|---|
| `aliasOf` | 4 | 100.0% |

### `taxonRecord` -- 2997 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 2997 | 100.0% |
| `authority` | 2785 | 92.9% |
| `/if.authority` | 2784 | 100.0% |
| `rank` | 1127 | 37.6% |
| `notes` | 279 | 9.3% |
| `altSpellingOf` | 146 | 4.9% |
| `lang` | 81 | 2.7% |
| `originalParent` | 67 | 2.2% |
| `vulgarSpellingOf` | 40 | 1.3% |
| `needsQualification` | 23 | 0.8% |
| `altRankOf` | 20 | 0.7% |
| `homonym` | 19 | 0.6% |
| `latinSpellingOf` | 19 | 0.6% |
| `bracket` | 9 | 0.3% |
| `designation` | 6 | 0.2% |
| `altGenderOf` | 5 | 0.2% |
| `holotype` | 1 | 0.0% |
| `mineral` | 1 | 0.0% |
| `status` | 1 | 0.0% |

### `timeFields` -- 221 instances in `data/`

| property | data | data % |
|---|---|---|
| `period` | 99 | 44.8% |
| `series` | 86 | 38.9% |
| `stage` | 30 | 13.6% |
| `seriesRange` | 27 | 12.2% |
| `seriesModifier` | 7 | 3.2% |
| `stageModifier` | 4 | 1.8% |
| `stageBoundary` | 2 | 0.9% |
| `eon` | 0 | 0.0% |
| `era` | 0 | 0.0% |
| `seriesBoundary` | 0 | 0.0% |
| `stageRange` | 0 | 0.0% |

### `translatedNode` -- 16 instances in `data/`

| property | data | data % |
|---|---|---|
| `by` | 1 | 6.2% |

### `tree` -- 7165 instances in `data/`

| property | data | data % |
|---|---|---|
| `children` | 2428 | 33.9% |
| `pages` | 1484 | 20.7% |
| `rank` | 1007 | 14.1% |
| `authority` | 460 | 6.4% |
| `parents` | 384 | 5.4% |
| `bracketEnd` | 28 | 0.4% |
| `bracketStart` | 28 | 0.4% |
| `mergeInto` | 16 | 0.2% |
| `altPlacements` | 8 | 0.1% |

### `treeDocument` -- 258 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxonomies` | 254 | 98.4% |
| `prefixes` | 49 | 19.0% |
| `horizons` | 28 | 10.9% |
| `localities` | 28 | 10.9% |
| `phylogenies` | 25 | 9.7% |
| `notes` | 24 | 9.3% |
| `unused` | 5 | 1.9% |
| `assumptions` | 1 | 0.4% |
| `localityRegister` | 1 | 0.4% |

### `typeNode` -- 55 instances in `data/`

| property | data | data % |
|---|---|---|
| `fixation` | 2 | 3.6% |
| `fixedBy` | 0 | 0.0% |

### `uncertaintyFields` -- 7165 instances in `data/`

| property | data | data % |
|---|---|---|
| `provisional` | 160 | 2.2% |
| `tentative` | 18 | 0.3% |
| `questionable` | 14 | 0.2% |
| `quotedParent` | 14 | 0.2% |
| `sensu` | 10 | 0.1% |
| `mutable` | 3 | 0.0% |
| `quoted` | 3 | 0.0% |
| `monophyly` | 1 | 0.0% |

## 3. Enum member usage

### `phylogeny#/$defs/actAndModifierFields/properties/group`

3 of 4 members used, 10 occurrences.

| value | count |
|---|---|
| `'total'` | 4 |
| `'informal'` | 3 |
| `'stem'` | 3 |

**Never used (1):** `'crown'`

### `phylogeny#/$defs/actAndModifierFields/properties/term`

3 of 4 members used, 11 occurrences.

| value | count |
|---|---|
| `'stem'` | 6 |
| `'plesion'` | 3 |
| `'clade'` | 2 |

**Never used (1):** `'scion'`

### `phylogeny#/$defs/article/properties/audit/properties/coverage/additionalProperties`

4 of 4 members used, 237 occurrences.

| value | count |
|---|---|
| `'none'` | 75 |
| `'all'` | 68 |
| `'partly'` | 49 |
| `'na'` | 45 |

### `phylogeny#/$defs/article/properties/audit/properties/coverage/propertyNames`

8 of 8 members used, 237 occurrences.

| value | count |
|---|---|
| `'phylogeny'` | 30 |
| `'illustrations'` | 30 |
| `'material'` | 30 |
| `'synonymy'` | 30 |
| `'types'` | 30 |
| `'newTaxa'` | 30 |
| `'occurrences'` | 29 |
| `'skeleton'` | 28 |

### `phylogeny#/$defs/article/properties/audit/properties/state`

1 of 5 members used, 48 occurrences.

| value | count |
|---|---|
| `'partial'` | 48 |

**Never used (4):** `'complete'`, `'unaudited'`, `'unauditable'`, `'unobtainable'`

### `phylogeny#/$defs/eon`

0 of 4 members used, 0 occurrences.

**Never used (4):** `'Hadean'`, `'Archean'`, `'Proterozoic'`, `'Phanerozoic'`

### `phylogeny#/$defs/era`

0 of 10 members used, 0 occurrences.

**Never used (10):** `'Eoarchean'`, `'Paleoarchean'`, `'Mesoarchean'`, `'Neoarchean'`, `'Paleoproterozoic'`, `'Mesoproterozoic'`, `'Neoproterozoic'`, `'Paleozoic'`, `'Mesozoic'`, `'Cenozoic'`

### `phylogeny#/$defs/illustration/properties/depicts`

4 of 4 members used, 547 occurrences.

| value | count |
|---|---|
| `'specimen'` | 278 |
| `'cast'` | 132 |
| `'drawing'` | 123 |
| `'reconstruction'` | 14 |

### `phylogeny#/$defs/materialEntry/properties/roleAct`

1 of 2 members used, 1 occurrences.

| value | count |
|---|---|
| `'designated'` | 1 |

**Never used (1):** `'reported'`

### `phylogeny#/$defs/materialEntry/properties/status`

1 of 2 members used, 1 occurrences.

| value | count |
|---|---|
| `'lost'` | 1 |

**Never used (1):** `'untraced'`

### `phylogeny#/$defs/modularDate/properties/season`

1 of 5 members used, 1 occurrences.

| value | count |
|---|---|
| `'summer'` | 1 |

**Never used (4):** `'spring'`, `'fall'`, `'autumn'`, `'winter'`

### `phylogeny#/$defs/occurrenceTentative/items`

0 of 2 members used, 0 occurrences.

**Never used (2):** `'horizon'`, `'locality'`

### `phylogeny#/$defs/period`

5 of 22 members used, 99 occurrences.

| value | count |
|---|---|
| `'Cambrian'` | 50 |
| `'Ordovician'` | 41 |
| `'Silurian'` | 5 |
| `'Devonian'` | 2 |
| `'Ediacaran'` | 1 |

**Never used (17):** `'Siderian'`, `'Rhyacian'`, `'Orosirian'`, `'Statherian'`, `'Calymmian'`, `'Ectasian'`, `'Stenian'`, `'Tonian'`, `'Cryogenian'`, `'Carboniferous'`, `'Permian'`, `'Triassic'`, `'Jurassic'`, `'Cretaceous'`, `'Paleogene'`, `'Neogene'`, `'Quaternary'`

### `phylogeny#/$defs/phylogeny/properties/treeType`

3 of 4 members used, 36 occurrences.

| value | count |
|---|---|
| `'cladogram'` | 27 |
| `'diagram'` | 8 |
| `'other'` | 1 |

**Never used (1):** `'taxonomy'`

### `phylogeny#/$defs/publication/properties/type`

0 of 2 members used, 0 occurrences.

**Never used (2):** `'journal'`, `'book'`

### `phylogeny#/$defs/rank`

27 of 32 members used, 2012 occurrences.

| value | count |
|---|---|
| `'Order'` | 368 |
| `'Class'` | 365 |
| `'species'` | 326 |
| `'Family'` | 293 |
| `'genus'` | 196 |
| `'variety'` | 103 |
| `'Phylum'` | 69 |
| `'Subphylum'` | 58 |
| `'Superfamily'` | 35 |
| `'Subclass'` | 29 |
| `'Subfamily'` | 27 |
| `'Division'` | 26 |
| `'Suborder'` | 24 |
| `'subgenus'` | 21 |
| `'Grade'` | 15 |
| `'section'` | 14 |
| `'Group'` | 10 |
| `'Kingdom'` | 8 |
| `'Unranked'` | 5 |
| `'Subtypus'` | 5 |
| `'Superorder'` | 4 |
| `'Superphylum'` | 3 |
| `'Subkingdom'` | 2 |
| `'Typus'` | 2 |
| `'Branch'` | 2 |
| `'Parvclass'` | 1 |
| `'Embranchement'` | 1 |

**Never used (5):** `'Domain'`, `'Infraphylum'`, `'Superclass'`, `'Infraclass'`, `'subspecies'`

### `phylogeny#/$defs/ranks/properties/ranks/items/properties/group`

2 of 2 members used, 5 occurrences.

| value | count |
|---|---|
| `'species'` | 3 |
| `'genus'` | 2 |

### `phylogeny#/$defs/repositories/additionalProperties/properties/subject`

2 of 4 members used, 15 occurrences.

| value | count |
|---|---|
| `'specimens'` | 8 |
| `'localities'` | 7 |

**Never used (2):** `'samples'`, `'unknown'`

### `phylogeny#/$defs/repositories/additionalProperties/properties/type`

3 of 4 members used, 71 occurrences.

| value | count |
|---|---|
| `'institution'` | 49 |
| `'collection'` | 17 |
| `'person'` | 5 |

**Never used (1):** `'unknown'`

### `phylogeny#/$defs/role`

12 of 12 members used, 258 occurrences.

| value | count |
|---|---|
| `'paratype'` | 102 |
| `'holotype'` | 98 |
| `'plesiotype'` | 32 |
| `'syntype'` | 8 |
| `'lectotype'` | 5 |
| `'figured'` | 3 |
| `'hypotype'` | 3 |
| `'topotype'` | 3 |
| `'chirotype'` | 1 |
| `'cotype'` | 1 |
| `'neotype'` | 1 |
| `'paralectotype'` | 1 |

### `phylogeny#/$defs/series`

20 of 48 members used, 140 occurrences.

| value | count |
|---|---|
| `'Middle Ordovician'` | 35 |
| `'Middle Cambrian'` | 26 |
| `'Lower Ordovician'` | 21 |
| `'Lower Cambrian'` | 13 |
| `'Lower Devonian'` | 8 |
| `'Cambrian Series 3'` | 6 |
| `'Middle Devonian'` | 5 |
| `'Holocene'` | 5 |
| `'Upper Devonian'` | 4 |
| `'Lower Silurian'` | 4 |
| `'Upper Ordovician'` | 3 |
| `'Terrenuevian'` | 2 |
| `'Upper Cambrian'` | 1 |
| `'Lower Mississippian'` | 1 |
| `'Middle Permian'` | 1 |
| `'Upper Permian'` | 1 |
| `'Middle Silurian'` | 1 |
| `'Upper Silurian'` | 1 |
| `'Llandovery'` | 1 |
| `'Cambrian Series 2'` | 1 |

**Never used (28):** `'Miaolingian'`, `'Furongian'`, `'Wenlock'`, `'Ludlow'`, `'Přídolí'`, `'Middle Mississippian'`, `'Upper Mississippian'`, `'Lower Pennsylvanian'`, `'Middle Pennsylvanian'`, `'Upper Pennsylvanian'`, `'Lower Permian'`, `'Cisuralian'`, `'Guadalupian'`, `'Lopingian'`, `'Lower Triassic'`, `'Middle Triassic'`, `'Upper Triassic'`, `'Lower Jurassic'`, `'Middle Jurassic'`, `'Upper Jurassic'`, `'Lower Cretaceous'`, `'Upper Cretaceous'`, `'Paleocene'`, `'Eocene'`, `'Oligocene'`, `'Miocene'`, `'Pliocene'`, `'Pleistocene'`

### `phylogeny#/$defs/stage`

15 of 101 members used, 34 occurrences.

| value | count |
|---|---|
| `'Cambrian Stage 5'` | 7 |
| `'Cambrian Stage 4'` | 3 |
| `'Wuliuan'` | 3 |
| `'Katian'` | 3 |
| `'Cambrian Stage 3'` | 3 |
| `'Emsian'` | 2 |
| `'Tremadocian'` | 2 |
| `'Eifelian'` | 2 |
| `'Floian'` | 2 |
| `'Telychian'` | 2 |
| `'Givetian'` | 1 |
| `'Sandbian'` | 1 |
| `'Drumian'` | 1 |
| `'Jiangshanian'` | 1 |
| `'Fortunian'` | 1 |

**Never used (86):** `'Cambrian Stage 2'`, `'Guzhangian'`, `'Paibian'`, `'Cambrian Stage 10'`, `'Dapingian'`, `'Darriwilian'`, `'Hirnantian'`, `'Rhuddanian'`, `'Aeronian'`, `'Sheinwoodian'`, `'Homerian'`, `'Gorstian'`, `'Ludfordian'`, `'Lochkovian'`, `'Pragian'`, `'Frasnian'`, `'Famennian'`, `'Touraisian'`, `'Viséan'`, `'Serpukhovian'`, `'Baskirian'`, `'Moscovian'`, `'Kasimovian'`, `'Gzhelian'`, `'Asselian'`, `'Sakmarian'`, `'Artinskian'`, `'Kungurian'`, `'Roadian'`, `'Wordian'`, `'Capitanian'`, `'Wuchiapingian'`, `'Changhsingian'`, `'Induan'`, `'Olenekian'`, `'Anisian'`, `'Ladinian'`, `'Carnian'`, `'Norian'`, `'Rhaetian'`, `'Hettangian'`, `'Sinemurian'`, `'Toarcian'`, `'Aalenian'`, `'Bajocian'`, `'Bathonian'`, `'Callovian'`, `'Oxfordian'`, `'Kimmeridgian'`, `'Tithonian'`, `'Berriasian'`, `'Valanginian'`, `'Hauterivian'`, `'Barremian'`, `'Aptian'`, `'Albian'`, `'Cenomanian'`, `'Turonian'`, `'Coniacian'`, `'Santonian'`, `'Campanian'`, `'Maastrichtian'`, `'Danian'`, `'Selanian'`, `'Thanetian'`, `'Ypresian'`, `'Lutetian'`, `'Bartonian'`, `'Priabonian'`, `'Rupelian'`, `'Chattian'`, `'Aquitanian'`, `'Burdigalian'`, `'Langhian'`, `'Serravallian'`, `'Tortonian'`, `'Messinian'`, `'Zanclean'`, `'Piacenzian'`, `'Gelasian'`, `'Calabrian'`, `'Chibanian'`, `'Upper Pleistocene'`, `'Greenlandian'`, `'Northgrippian'`, `'Meghalayan'`

### `phylogeny#/$defs/stageModifier`

3 of 3 members used, 31 occurrences.

| value | count |
|---|---|
| `'upper'` | 15 |
| `'lower'` | 13 |
| `'middle'` | 3 |

### `phylogeny#/$defs/treeDocument/properties/unused/items`

2 of 6 members used, 9 occurrences.

| value | count |
|---|---|
| `'type'` | 5 |
| `'illustrations'` | 4 |

**Never used (4):** `'material'`, `'occurrences'`, `'ranges'`, `'synonyms'`

### `phylogeny#/$defs/typeNode/properties/fixation`

1 of 8 members used, 2 occurrences.

| value | count |
|---|---|
| `'originalDesignation'` | 2 |

**Never used (7):** `'monotypy'`, `'subsequentDesignation'`, `'subsequentMonotypy'`, `'objectiveSynonymy'`, `'tautonymy'`, `'typus'`, `'iczn'`

### `phylogeny#/$defs/uncertaintyFields/properties/monophyly`

1 of 4 members used, 1 occurrences.

| value | count |
|---|---|
| `'nonMonophyletic'` | 1 |

**Never used (3):** `'monophyletic'`, `'paraphyletic'`, `'polyphyletic'`

### `phylogeny#/$defs/uncertaintyFields/properties/sensu`

4 of 4 members used, 10 occurrences.

| value | count |
|---|---|
| `'lato'` | 5 |
| `'stricto'` | 3 |
| `'emendato'` | 1 |
| `'extenso'` | 1 |

## 4. Observed value types where the schema allows a union

Tests whether each multi-type declaration is actually needed.

| location | declared | observed | string examples | declared but unseen |
|---|---|---|---|---|
| `phylogeny#/$defs/article/properties/articleNumber` | integer/string | intx8, strx3 | `e1465`, `e38296`, `e9586` | - |
| `phylogeny#/$defs/article/properties/chapter` | integer/string | strx3 | `Is fossil evidence consi...`, `III. Stamm. Echinodermat...`, `Report of E. Billings, E...` | integer |
| `phylogeny#/$defs/article/properties/number` | integer/string | intx204, strx15 | `II`, `Supplement`, `1/2`, `Part 4, No. 220` | - |
| `phylogeny#/$defs/article/properties/pages/items` | integer/string | intx538, strx48 | `supplementary 17`, `supplementary 1`, `S637`, `S634` | - |
| `phylogeny#/$defs/article/properties/plates/items` | integer/string | intx33, strx21 | `II`, `I`, `IX`, `IV` | - |
| `phylogeny#/$defs/article/properties/series` | integer/string | intx10, strx6 | `A`, `N.S.`, `new series`, `New Series` | - |
| `phylogeny#/$defs/article/properties/volume` | integer/string | intx321, strx26 | `New Series`, `3: Echinoderms: Notes fo...`, `Report of the 68th Meeti...`, `Eighty-Three Plates to A...` | - |
| `phylogeny#/$defs/citationNumber` | integer/string | intx3707, strx741 | `5f`, `3g`, `3d`, `3f` | - |
| `phylogeny#/$defs/cladisticFields/properties/matrix/items` | integer/string | intx139, strx5 | `?` | - |
| `phylogeny#/$defs/editorialObject/properties/corrections/properties/authority/properties/auth` | array/null | nullx9, listx1 | - | - |
| `phylogeny#/$defs/editorialObject/properties/inferred` | boolean/array | listx57, boolx55 | - | - |
| `phylogeny#/$defs/locationFields/properties/illustrations` | array/null | listx233, nullx13 | - | - |
| `phylogeny#/$defs/materialsFields/properties/material` | array/null | listx173, nullx9 | - | - |
| `phylogeny#/$defs/materialsFields/properties/occurrences` | array/null | nullx41, listx28 | - | - |
| `phylogeny#/$defs/materialsFields/properties/ranges` | array/null | listx72, nullx41 | - | - |
| `phylogeny#/$defs/person/properties/death` | integer/null | intx122, nullx1 | - | - |
| `phylogeny#/$defs/phylogeny/properties/characteristics/items/additionalProperties/additionalProperties` | integer/string | intx40 | - | string |
| `phylogeny#/$defs/printedNumber` | string/integer | intx867, strx706 | `HS81`, `Ech-04-009`, `Ech-04-008`, `Ech-04-007` | - |
| `phylogeny#/$defs/relationalFields/properties/synonyms` | array/null | listx407 | - | null |
| `phylogeny#/$defs/sectionRecord/properties/name` | string/null | strx11, nullx3 | `Stellatae`, `Radiatae`, `Multivalvia`, `Lunatae` | - |
| `phylogeny#/$defs/taxonRecord/properties/holotype/additionalProperties/items` | array/string/integer | strx1 | `E23470` | array, integer |
| `phylogeny#/$defs/taxonRecord/properties/name` | string/null | strx2723, nullx274 | `Zoophyta`, `Zoophytes`, `Zoophites`, `Zoanthida` | - |
| `tree#/properties/children` | array/null | listx2384, nullx44 | - | - |

