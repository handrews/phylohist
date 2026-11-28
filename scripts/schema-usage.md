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
| `labels` | `phylogeny#/$defs/labels/oneOf/1`<br>`phylogeny#/$defs/labels/oneOf/1/items` |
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
| `taxonRecord` | `phylogeny#/$defs/taxonRecord/else/oneOf/3`<br>`phylogeny#/$defs/taxonRecord/else/oneOf/4`<br>`phylogeny#/$defs/taxonRecord/properties/altGenderOf`<br>`phylogeny#/$defs/taxonRecord/properties/authority/not`<br>`phylogeny#/$defs/taxonRecord/properties/holotype/additionalProperties/items/items`<br>`phylogeny#/$defs/taxonRecord/properties/latinSpellingOf` |
| `timeFields` | `phylogeny#/$defs/timeFields/properties/eon`<br>`phylogeny#/$defs/timeFields/properties/era`<br>`phylogeny#/$defs/timeFields/properties/seriesBoundary`<br>`phylogeny#/$defs/timeFields/properties/stageRange` |
| `typeNode` | `phylogeny#/$defs/typeNode/properties/fixedBy` |

## 2. Property frequency by `$defs`

`data %` is the share of that container's instances carrying the
property.

### `actAndModifierFields` -- 6008 instances in `data/`

| property | data | data % |
|---|---|---|
| `new` | 1666 | 27.7% |
| `isType` | 364 | 6.1% |
| `emended` | 57 | 0.9% |
| `pars` | 21 | 0.3% |
| `translated` | 19 | 0.3% |
| `emendedBy` | 9 | 0.1% |
| `nudum` | 6 | 0.1% |
| `term` | 6 | 0.1% |
| `group` | 4 | 0.1% |
| `recombined` | 3 | 0.0% |
| `restricted` | 1 | 0.0% |
| `restrictedBy` | 0 | 0.0% |

### `article` -- 412 instances in `data/`

| property | data | data % |
|---|---|---|
| `authors` | 412 | 100.0% |
| `pubDate` | 411 | 99.8% |
| `volume` | 324 | 78.6% |
| `title` | 296 | 71.8% |
| `identifiers` | 293 | 71.1% |
| `pages` | 265 | 64.3% |
| `journal` | 253 | 61.4% |
| `number` | 206 | 50.0% |
| `identifiers.url` | 202 | 68.9% |
| `book` | 158 | 38.3% |
| `processDates` | 104 | 25.2% |
| `notes` | 72 | 17.5% |
| `identifiers.doi` | 70 | 23.9% |
| `processDates.accepted` | 66 | 63.5% |
| `processDates.received` | 55 | 52.9% |
| `audit` | 48 | 11.7% |
| `audit.notes` | 48 | 100.0% |
| `audit.state` | 48 | 100.0% |
| `audit.coverage` | 30 | 62.5% |
| `processDates.online` | 28 | 26.9% |
| `plates` | 25 | 6.1% |
| `identifiers.jstor` | 24 | 8.2% |
| `processDates.revised` | 18 | 17.3% |
| `series` | 14 | 3.4% |
| `processDates.read` | 11 | 10.6% |
| `articleNumber` | 8 | 1.9% |
| `seen` | 5 | 1.2% |
| `processDates.transmitted` | 4 | 3.8% |
| `processDates.conferenceEnd` | 3 | 2.9% |
| `processDates.conferenceStart` | 3 | 2.9% |
| `processDates.issued` | 3 | 2.9% |
| `processDates.submitted` | 3 | 2.9% |
| `chapter` | 2 | 0.5% |
| `translationOf` | 2 | 0.5% |
| `translations` | 2 | 0.5% |
| `/oneOf/3.inPrep` | 1 | 100.0% |
| `editors` | 1 | 0.2% |
| `inPrep` | 1 | 0.2% |
| `processDates.printed` | 1 | 1.0% |
| `processDates.published` | 1 | 1.0% |
| `processDates.unknown` | 1 | 1.0% |
| `quotes` | 1 | 0.2% |
| `reading` | 0 | 0.0% |

### `authority` -- 3029 instances in `data/`

| property | data | data % |
|---|---|---|
| `source` | 2132 | 70.4% |
| `auth` | 873 | 28.8% |
| `year` | 870 | 28.7% |
| `pages` | 450 | 14.9% |
| `illustrations` | 102 | 3.4% |
| `attributedTo` | 28 | 0.9% |
| `in` | 27 | 0.9% |
| `ex` | 15 | 0.5% |
| `notes` | 4 | 0.1% |
| `auctt` | 2 | 0.1% |

### `citationFields` -- 9734 instances in `data/`

| property | data | data % |
|---|---|---|
| `citedAs` | 1149 | 11.8% |

### `cladisticFields` -- 793 instances in `data/`

| property | data | data % |
|---|---|---|
| `outgroup` | 19 | 2.4% |
| `matrix` | 8 | 1.0% |
| `bootstrap` | 6 | 0.8% |
| `data` | 0 | 0.0% |

### `editorialObject` -- 99 instances in `data/`

| property | data | data % |
|---|---|---|
| `basis` | 99 | 100.0% |
| `inferred` | 83 | 83.8% |
| `corrections` | 16 | 16.2% |
| `corrections.authority` | 11 | 68.8% |
| `corrections.authority.source` | 9 | 81.8% |
| `corrections.authority.auth` | 8 | 72.7% |
| `corrections.authority.year` | 8 | 72.7% |
| `corrections.authority.in` | 0 | 0.0% |

### `figureLocatorFields` -- 667 instances in `data/`

| property | data | data % |
|---|---|---|
| `figures` | 592 | 88.8% |
| `plate` | 415 | 62.2% |
| `page` | 236 | 35.4% |
| `textFigures` | 69 | 10.3% |
| `notes` | 35 | 5.2% |
| `non` | 0 | 0.0% |

### `horizon` -- 106 instances in `data/`

| property | data | data % |
|---|---|---|
| `unit` | 103 | 97.2% |
| `biozone` | 42 | 39.6% |
| `notes` | 15 | 14.2% |
| `biota` | 11 | 10.4% |
| `biozoneRange` | 6 | 5.7% |
| `tentative` | 2 | 1.9% |
| `editorial` | 1 | 0.9% |
| `fauna` | 1 | 0.9% |
| `biozones` | 0 | 0.0% |
| `sources` | 0 | 0.0% |

### `identificationFields` -- 6801 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxon` | 6145 | 90.4% |
| `openTaxon` | 288 | 4.2% |
| `cf` | 16 | 0.2% |
| `aff` | 14 | 0.2% |
| `designation` | 2 | 0.0% |
| `mineralTaxon` | 2 | 0.0% |

### `illustration` -- 667 instances in `data/`

| property | data | data % |
|---|---|---|
| `of` | 356 | 53.4% |
| `depicts` | 288 | 43.2% |
| `uncertain` | 2 | 0.3% |

### `localTimeFields` -- 183 instances in `data/`

| property | data | data % |
|---|---|---|
| `localSeries` | 54 | 29.5% |
| `localSeriesModifier` | 19 | 10.4% |
| `localSeriesRange` | 9 | 4.9% |
| `localStage` | 7 | 3.8% |
| `localPeriod` | 3 | 1.6% |
| `localStageRange` | 2 | 1.1% |
| `localSeriesBoundary` | 1 | 0.5% |
| `localStageModifier` | 1 | 0.5% |
| `localStageBoundary` | 0 | 0.0% |

### `locality` -- 125 instances in `data/`

| property | data | data % |
|---|---|---|
| `location` | 125 | 100.0% |
| `localityNumbers` | 46 | 36.8% |
| `mapSheet` | 31 | 24.8% |
| `landSurvey` | 12 | 9.6% |
| `notes` | 9 | 7.2% |
| `collectedBy` | 2 | 1.6% |
| `coordinatesAsPrinted` | 2 | 1.6% |
| `editorial` | 1 | 0.8% |
| `paleocontinent` | 1 | 0.8% |
| `collectedDate` | 0 | 0.0% |
| `sources` | 0 | 0.0% |
| `tentative` | 0 | 0.0% |

### `localityNumber` -- 60 instances in `data/`

| property | data | data % |
|---|---|---|
| `number` | 60 | 100.0% |
| `prefix` | 29 | 48.3% |
| `register` | 0 | 0.0% |

### `locationFields` -- 6801 instances in `data/`

| property | data | data % |
|---|---|---|
| `illustrations` | 216 | 3.2% |

### `materialEntry` -- 328 instances in `data/`

| property | data | data % |
|---|---|---|
| `numbers` | 305 | 93.0% |
| `prefix` | 302 | 92.1% |
| `role` | 230 | 70.1% |
| `locality` | 179 | 54.6% |
| `horizon` | 176 | 53.7% |
| `asPrinted` | 87 | 26.5% |
| `notes` | 71 | 21.6% |
| `labels` | 20 | 6.1% |
| `preparation` | 17 | 5.2% |
| `repository` | 14 | 4.3% |
| `count` | 11 | 3.4% |
| `collectedBy` | 10 | 3.0% |
| `localityNumbers` | 8 | 2.4% |
| `collectedDate` | 7 | 2.1% |
| `parts` | 6 | 1.8% |
| `holder` | 5 | 1.5% |
| `castOf` | 3 | 0.9% |
| `uncertain` | 2 | 0.6% |
| `editorial` | 1 | 0.3% |
| `examined` | 1 | 0.3% |
| `listComplete` | 1 | 0.3% |
| `roleAct` | 1 | 0.3% |
| `status` | 1 | 0.3% |
| `formerIds` | 0 | 0.0% |
| `fragmentOf` | 0 | 0.0% |
| `roleUncertain` | 0 | 0.0% |
| `sameAs` | 0 | 0.0% |
| `tentative` | 0 | 0.0% |

### `materialsFields` -- 6008 instances in `data/`

| property | data | data % |
|---|---|---|
| `material` | 141 | 2.3% |
| `ranges` | 113 | 1.9% |
| `occurrences` | 69 | 1.1% |
| `localities` | 58 | 1.0% |
| `horizons` | 56 | 0.9% |

### `metaFields` -- 6801 instances in `data/`

| property | data | data % |
|---|---|---|
| `notes` | 537 | 7.9% |
| `editorial` | 95 | 1.4% |

### `modularDate` -- 411 instances in `data/`

| property | data | data % |
|---|---|---|
| `year` | 411 | 100.0% |
| `month` | 96 | 23.4% |
| `day` | 38 | 9.2% |
| `/then/oneOf/2.day` | 23 | 100.0% |
| `/then/oneOf/2.month` | 23 | 100.0% |
| `/then/oneOf/1.day` | 13 | 100.0% |
| `/then/oneOf/1.month` | 13 | 100.0% |
| `months` | 6 | 1.5% |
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

### `person` -- 347 instances in `data/`

| property | data | data % |
|---|---|---|
| `given` | 347 | 100.0% |
| `surname` | 347 | 100.0% |
| `birth` | 116 | 33.4% |
| `death` | 114 | 32.9% |
| `suffix` | 0 | 0.0% |

### `phylogeny` -- 36 instances in `data/`

| property | data | data % |
|---|---|---|
| `tree` | 36 | 100.0% |
| `treeType` | 36 | 100.0% |
| `methodology` | 18 | 50.0% |
| `notes` | 7 | 19.4% |
| `characteristics` | 1 | 2.8% |

### `publication` -- 182 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 182 | 100.0% |
| `editors` | 10 | 5.5% |
| `place` | 8 | 4.4% |
| `publisher` | 8 | 4.4% |
| `notes` | 5 | 2.7% |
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

### `relationalFields` -- 6008 instances in `data/`

| property | data | data % |
|---|---|---|
| `synonyms` | 377 | 6.3% |
| `moved` | 81 | 1.3% |
| `type` | 11 | 0.2% |
| `corrected` | 5 | 0.1% |
| `lapsus` | 5 | 0.1% |
| `non` | 5 | 0.1% |
| `or` | 5 | 0.1% |
| `removed` | 2 | 0.0% |
| `substituted` | 2 | 0.0% |
| `lapsusFor` | 1 | 0.0% |

### `repositories` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/additionalProperties.name` | 66 | 100.0% |
| `/additionalProperties.type` | 66 | 100.0% |
| `/additionalProperties.prefixes` | 56 | 84.8% |
| `/additionalProperties.place` | 39 | 59.1% |
| `/additionalProperties.within` | 17 | 25.8% |
| `/additionalProperties.subject` | 15 | 22.7% |
| `/additionalProperties.notes` | 11 | 16.7% |
| `/additionalProperties.otherNames` | 3 | 4.5% |

### `roles` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/additionalProperties.meaning` | 12 | 100.0% |
| `/additionalProperties.regulated` | 12 | 100.0% |
| `/additionalProperties.article` | 6 | 50.0% |
| `/additionalProperties.notes` | 6 | 50.0% |
| `/additionalProperties.equivalent` | 2 | 16.7% |

### `sectionFields` -- 6008 instances in `data/`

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

### `taxonRecord` -- 2933 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 2903 | 99.0% |
| `authority` | 2707 | 92.3% |
| `/if.authority` | 2706 | 100.0% |
| `rank` | 1079 | 36.8% |
| `notes` | 262 | 8.9% |
| `altSpellingOf` | 149 | 5.1% |
| `lang` | 78 | 2.7% |
| `originalParent` | 71 | 2.4% |
| `altRankOf` | 52 | 1.8% |
| `vulgarSpellingOf` | 47 | 1.6% |
| `homonym` | 19 | 0.6% |
| `needsQualification` | 18 | 0.6% |
| `bracket` | 9 | 0.3% |
| `designation` | 6 | 0.2% |
| `holotype` | 1 | 0.0% |
| `mineral` | 1 | 0.0% |
| `status` | 1 | 0.0% |
| `altGenderOf` | 0 | 0.0% |
| `latinSpellingOf` | 0 | 0.0% |

### `timeFields` -- 183 instances in `data/`

| property | data | data % |
|---|---|---|
| `period` | 91 | 49.7% |
| `series` | 63 | 34.4% |
| `seriesRange` | 25 | 13.7% |
| `stage` | 25 | 13.7% |
| `seriesModifier` | 7 | 3.8% |
| `stageModifier` | 4 | 2.2% |
| `stageBoundary` | 1 | 0.5% |
| `eon` | 0 | 0.0% |
| `era` | 0 | 0.0% |
| `seriesBoundary` | 0 | 0.0% |
| `stageRange` | 0 | 0.0% |

### `translatedNode` -- 16 instances in `data/`

| property | data | data % |
|---|---|---|
| `by` | 1 | 6.2% |

### `tree` -- 6801 instances in `data/`

| property | data | data % |
|---|---|---|
| `children` | 2284 | 33.6% |
| `pages` | 1277 | 18.8% |
| `rank` | 669 | 9.8% |
| `authority` | 366 | 5.4% |
| `parents` | 335 | 4.9% |
| `bracketEnd` | 28 | 0.4% |
| `bracketStart` | 28 | 0.4% |
| `mergeInto` | 14 | 0.2% |
| `altPlacements` | 6 | 0.1% |

### `treeDocument` -- 234 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxonomies` | 230 | 98.3% |
| `prefixes` | 37 | 15.8% |
| `phylogenies` | 25 | 10.7% |
| `notes` | 20 | 8.5% |
| `horizons` | 8 | 3.4% |
| `localities` | 8 | 3.4% |
| `unused` | 5 | 2.1% |
| `assumptions` | 1 | 0.4% |
| `localityRegister` | 1 | 0.4% |

### `typeNode` -- 11 instances in `data/`

| property | data | data % |
|---|---|---|
| `fixation` | 2 | 18.2% |
| `fixedBy` | 0 | 0.0% |

### `uncertaintyFields` -- 6801 instances in `data/`

| property | data | data % |
|---|---|---|
| `provisional` | 145 | 2.1% |
| `tentative` | 17 | 0.2% |
| `questionable` | 14 | 0.2% |
| `quotedParent` | 14 | 0.2% |
| `sensu` | 8 | 0.1% |
| `mutable` | 3 | 0.0% |
| `quoted` | 2 | 0.0% |
| `monophyly` | 1 | 0.0% |

## 3. Enum member usage

### `phylogeny#/$defs/actAndModifierFields/properties/group`

2 of 3 members used, 4 occurrences.

| value | count |
|---|---|
| `'total'` | 3 |
| `'stem'` | 1 |

**Never used (1):** `'crown'`

### `phylogeny#/$defs/actAndModifierFields/properties/term`

2 of 4 members used, 6 occurrences.

| value | count |
|---|---|
| `'plesion'` | 3 |
| `'stem'` | 3 |

**Never used (2):** `'scion'`, `'clade'`

### `phylogeny#/$defs/article/properties/audit/properties/coverage/additionalProperties`

4 of 4 members used, 239 occurrences.

| value | count |
|---|---|
| `'none'` | 75 |
| `'all'` | 70 |
| `'partly'` | 49 |
| `'na'` | 45 |

### `phylogeny#/$defs/article/properties/audit/properties/coverage/propertyNames`

8 of 8 members used, 239 occurrences.

| value | count |
|---|---|
| `'phylogeny'` | 30 |
| `'illustrations'` | 30 |
| `'material'` | 30 |
| `'synonymy'` | 30 |
| `'types'` | 30 |
| `'newTaxa'` | 30 |
| `'skeleton'` | 30 |
| `'occurrences'` | 29 |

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

4 of 4 members used, 288 occurrences.

| value | count |
|---|---|
| `'cast'` | 132 |
| `'specimen'` | 79 |
| `'drawing'` | 72 |
| `'reconstruction'` | 5 |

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

3 of 22 members used, 91 occurrences.

| value | count |
|---|---|
| `'Cambrian'` | 50 |
| `'Ordovician'` | 38 |
| `'Silurian'` | 3 |

**Never used (19):** `'Siderian'`, `'Rhyacian'`, `'Orosirian'`, `'Statherian'`, `'Calymmian'`, `'Ectasian'`, `'Stenian'`, `'Tonian'`, `'Cryogenian'`, `'Ediacaran'`, `'Devonian'`, `'Carboniferous'`, `'Permian'`, `'Triassic'`, `'Jurassic'`, `'Cretaceous'`, `'Paleogene'`, `'Neogene'`, `'Quaternary'`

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

25 of 32 members used, 1678 occurrences.

| value | count |
|---|---|
| `'Order'` | 312 |
| `'Class'` | 295 |
| `'species'` | 289 |
| `'Family'` | 233 |
| `'genus'` | 166 |
| `'Phylum'` | 66 |
| `'variety'` | 65 |
| `'Subphylum'` | 52 |
| `'Superfamily'` | 33 |
| `'Subfamily'` | 26 |
| `'Subclass'` | 24 |
| `'Suborder'` | 23 |
| `'subgenus'` | 17 |
| `'Grade'` | 16 |
| `'section'` | 14 |
| `'Group'` | 12 |
| `'Division'` | 11 |
| `'Kingdom'` | 6 |
| `'Subtypus'` | 5 |
| `'Superorder'` | 4 |
| `'Subkingdom'` | 3 |
| `'Typus'` | 2 |
| `'Branch'` | 2 |
| `'Parvclass'` | 1 |
| `'Superphylum'` | 1 |

**Never used (7):** `'Domain'`, `'Infraphylum'`, `'Superclass'`, `'Infraclass'`, `'subspecies'`, `'Embranchement'`, `'Unranked'`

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

3 of 4 members used, 66 occurrences.

| value | count |
|---|---|
| `'institution'` | 43 |
| `'collection'` | 17 |
| `'person'` | 6 |

**Never used (1):** `'unknown'`

### `phylogeny#/$defs/role`

12 of 12 members used, 244 occurrences.

| value | count |
|---|---|
| `'paratype'` | 99 |
| `'holotype'` | 88 |
| `'plesiotype'` | 32 |
| `'syntype'` | 8 |
| `'lectotype'` | 4 |
| `'figured'` | 3 |
| `'hypotype'` | 3 |
| `'topotype'` | 3 |
| `'chirotype'` | 1 |
| `'cotype'` | 1 |
| `'neotype'` | 1 |
| `'paralectotype'` | 1 |

### `phylogeny#/$defs/series`

20 of 48 members used, 113 occurrences.

| value | count |
|---|---|
| `'Middle Ordovician'` | 35 |
| `'Lower Ordovician'` | 21 |
| `'Middle Cambrian'` | 13 |
| `'Lower Devonian'` | 8 |
| `'Cambrian Series 3'` | 6 |
| `'Middle Devonian'` | 5 |
| `'Holocene'` | 5 |
| `'Upper Devonian'` | 3 |
| `'Lower Cambrian'` | 3 |
| `'Lower Silurian'` | 2 |
| `'Upper Ordovician'` | 2 |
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

13 of 101 members used, 27 occurrences.

| value | count |
|---|---|
| `'Cambrian Stage 5'` | 6 |
| `'Wuliuan'` | 3 |
| `'Emsian'` | 2 |
| `'Tremadocian'` | 2 |
| `'Eifelian'` | 2 |
| `'Floian'` | 2 |
| `'Katian'` | 2 |
| `'Telychian'` | 2 |
| `'Cambrian Stage 3'` | 2 |
| `'Givetian'` | 1 |
| `'Drumian'` | 1 |
| `'Jiangshanian'` | 1 |
| `'Fortunian'` | 1 |

**Never used (88):** `'Cambrian Stage 2'`, `'Cambrian Stage 4'`, `'Guzhangian'`, `'Paibian'`, `'Cambrian Stage 10'`, `'Dapingian'`, `'Darriwilian'`, `'Sandbian'`, `'Hirnantian'`, `'Rhuddanian'`, `'Aeronian'`, `'Sheinwoodian'`, `'Homerian'`, `'Gorstian'`, `'Ludfordian'`, `'Lochkovian'`, `'Pragian'`, `'Frasnian'`, `'Famennian'`, `'Touraisian'`, `'Viséan'`, `'Serpukhovian'`, `'Baskirian'`, `'Moscovian'`, `'Kasimovian'`, `'Gzhelian'`, `'Asselian'`, `'Sakmarian'`, `'Artinskian'`, `'Kungurian'`, `'Roadian'`, `'Wordian'`, `'Capitanian'`, `'Wuchiapingian'`, `'Changhsingian'`, `'Induan'`, `'Olenekian'`, `'Anisian'`, `'Ladinian'`, `'Carnian'`, `'Norian'`, `'Rhaetian'`, `'Hettangian'`, `'Sinemurian'`, `'Toarcian'`, `'Aalenian'`, `'Bajocian'`, `'Bathonian'`, `'Callovian'`, `'Oxfordian'`, `'Kimmeridgian'`, `'Tithonian'`, `'Berriasian'`, `'Valanginian'`, `'Hauterivian'`, `'Barremian'`, `'Aptian'`, `'Albian'`, `'Cenomanian'`, `'Turonian'`, `'Coniacian'`, `'Santonian'`, `'Campanian'`, `'Maastrichtian'`, `'Danian'`, `'Selanian'`, `'Thanetian'`, `'Ypresian'`, `'Lutetian'`, `'Bartonian'`, `'Priabonian'`, `'Rupelian'`, `'Chattian'`, `'Aquitanian'`, `'Burdigalian'`, `'Langhian'`, `'Serravallian'`, `'Tortonian'`, `'Messinian'`, `'Zanclean'`, `'Piacenzian'`, `'Gelasian'`, `'Calabrian'`, `'Chibanian'`, `'Upper Pleistocene'`, `'Greenlandian'`, `'Northgrippian'`, `'Meghalayan'`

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

3 of 4 members used, 8 occurrences.

| value | count |
|---|---|
| `'lato'` | 4 |
| `'stricto'` | 3 |
| `'extenso'` | 1 |

**Never used (1):** `'emendato'`

## 4. Observed value types where the schema allows a union

Tests whether each multi-type declaration is actually needed.

| location | declared | observed | string examples | declared but unseen |
|---|---|---|---|---|
| `phylogeny#/$defs/article/properties/articleNumber` | integer/string | intx6, strx2 | `e1465`, `e38296` | - |
| `phylogeny#/$defs/article/properties/chapter` | integer/string | strx2 | `III. Stamm. Echinodermat...`, `Report of E. Billings, E...` | integer |
| `phylogeny#/$defs/article/properties/number` | integer/string | intx193, strx13 | `Supplement`, `1/2`, `Part 4, No. 220`, `Adv. Pr.` | - |
| `phylogeny#/$defs/article/properties/pages/items` | integer/string | intx496, strx48 | `supplementary 17`, `supplementary 1`, `S637`, `S634` | - |
| `phylogeny#/$defs/article/properties/plates/items` | integer/string | intx31, strx17 | `II`, `I`, `XXXVII`, `VI` | - |
| `phylogeny#/$defs/article/properties/series` | integer/string | intx10, strx4 | `A`, `New Series` | - |
| `phylogeny#/$defs/article/properties/volume` | integer/string | intx298, strx26 | `New Series`, `3: Echinoderms: Notes fo...`, `Report of the 68th Meeti...`, `Eighty-Three Plates to A...` | - |
| `phylogeny#/$defs/citationNumber` | integer/string | intx2993, strx471 | `5f`, `3g`, `3d`, `3f` | - |
| `phylogeny#/$defs/cladisticFields/properties/matrix/items` | integer/string | intx139, strx5 | `?` | - |
| `phylogeny#/$defs/editorialObject/properties/corrections/properties/authority/properties/auth` | array/null | nullx7, listx1 | - | - |
| `phylogeny#/$defs/editorialObject/properties/inferred` | boolean/array | boolx48, listx35 | - | - |
| `phylogeny#/$defs/locationFields/properties/illustrations` | array/null | listx203, nullx13 | - | - |
| `phylogeny#/$defs/materialsFields/properties/material` | array/null | listx132, nullx9 | - | - |
| `phylogeny#/$defs/materialsFields/properties/occurrences` | array/null | nullx41, listx28 | - | - |
| `phylogeny#/$defs/materialsFields/properties/ranges` | array/null | listx72, nullx41 | - | - |
| `phylogeny#/$defs/person/properties/death` | integer/null | intx113, nullx1 | - | - |
| `phylogeny#/$defs/phylogeny/properties/characteristics/items/additionalProperties/additionalProperties` | integer/string | intx40 | - | string |
| `phylogeny#/$defs/printedNumber` | string/integer | intx691, strx483 | `HS81`, `Ech-04-009`, `Ech-04-008`, `Ech-04-007` | - |
| `phylogeny#/$defs/relationalFields/properties/synonyms` | array/null | listx377 | - | null |
| `phylogeny#/$defs/sectionRecord/properties/name` | string/null | strx11, nullx3 | `Stellatae`, `Radiatae`, `Multivalvia`, `Lunatae` | - |
| `phylogeny#/$defs/taxonRecord/properties/holotype/additionalProperties/items` | array/string/integer | strx1 | `E23470` | array, integer |
| `phylogeny#/$defs/taxonRecord/properties/name` | string/null | strx2647, nullx256 | `Zoophytes`, `Zoophyta`, `Zoophites`, `Zoanthida` | - |
| `tree#/properties/children` | array/null | listx2271, nullx13 | - | - |

