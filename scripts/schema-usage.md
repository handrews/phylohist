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

### `actAndModifierFields` -- 6113 instances in `data/`

| property | data | data % |
|---|---|---|
| `new` | 1677 | 27.4% |
| `isType` | 348 | 5.7% |
| `emended` | 56 | 0.9% |
| `pars` | 21 | 0.3% |
| `translated` | 19 | 0.3% |
| `emendedBy` | 14 | 0.2% |
| `nudum` | 6 | 0.1% |
| `term` | 6 | 0.1% |
| `recombined` | 5 | 0.1% |
| `group` | 4 | 0.1% |
| `restricted` | 2 | 0.0% |
| `restrictedBy` | 0 | 0.0% |

### `article` -- 417 instances in `data/`

| property | data | data % |
|---|---|---|
| `authors` | 417 | 100.0% |
| `pubDate` | 416 | 99.8% |
| `volume` | 327 | 78.4% |
| `title` | 300 | 71.9% |
| `identifiers` | 295 | 70.7% |
| `pages` | 268 | 64.3% |
| `journal` | 257 | 61.6% |
| `number` | 208 | 49.9% |
| `identifiers.url` | 204 | 69.2% |
| `book` | 159 | 38.1% |
| `processDates` | 104 | 24.9% |
| `notes` | 74 | 17.7% |
| `identifiers.doi` | 70 | 23.7% |
| `processDates.accepted` | 66 | 63.5% |
| `processDates.received` | 55 | 52.9% |
| `audit` | 48 | 11.5% |
| `audit.notes` | 48 | 100.0% |
| `audit.state` | 48 | 100.0% |
| `audit.coverage` | 30 | 62.5% |
| `processDates.online` | 28 | 26.9% |
| `plates` | 26 | 6.2% |
| `identifiers.jstor` | 24 | 8.1% |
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

### `authority` -- 3047 instances in `data/`

| property | data | data % |
|---|---|---|
| `source` | 2181 | 71.6% |
| `auth` | 843 | 27.7% |
| `year` | 837 | 27.5% |
| `pages` | 463 | 15.2% |
| `illustrations` | 105 | 3.4% |
| `in` | 29 | 1.0% |
| `attributedTo` | 28 | 0.9% |
| `ex` | 15 | 0.5% |
| `notes` | 4 | 0.1% |
| `auctt` | 3 | 0.1% |

### `citationFields` -- 9802 instances in `data/`

| property | data | data % |
|---|---|---|
| `citedAs` | 1303 | 13.3% |

### `cladisticFields` -- 793 instances in `data/`

| property | data | data % |
|---|---|---|
| `outgroup` | 19 | 2.4% |
| `matrix` | 8 | 1.0% |
| `bootstrap` | 6 | 0.8% |
| `data` | 0 | 0.0% |

### `editorialObject` -- 124 instances in `data/`

| property | data | data % |
|---|---|---|
| `basis` | 124 | 100.0% |
| `inferred` | 96 | 77.4% |
| `corrections` | 28 | 22.6% |
| `corrections.authority` | 22 | 78.6% |
| `corrections.authority.source` | 20 | 90.9% |
| `corrections.authority.auth` | 8 | 36.4% |
| `corrections.authority.year` | 8 | 36.4% |
| `corrections.authority.in` | 0 | 0.0% |

### `figureLocatorFields` -- 687 instances in `data/`

| property | data | data % |
|---|---|---|
| `figures` | 605 | 88.1% |
| `plate` | 434 | 63.2% |
| `page` | 237 | 34.5% |
| `textFigures` | 69 | 10.0% |
| `notes` | 35 | 5.1% |
| `non` | 0 | 0.0% |

### `horizon` -- 108 instances in `data/`

| property | data | data % |
|---|---|---|
| `unit` | 105 | 97.2% |
| `biozone` | 43 | 39.8% |
| `notes` | 16 | 14.8% |
| `biota` | 11 | 10.2% |
| `biozoneRange` | 6 | 5.6% |
| `tentative` | 2 | 1.9% |
| `editorial` | 1 | 0.9% |
| `fauna` | 1 | 0.9% |
| `biozones` | 0 | 0.0% |
| `sources` | 0 | 0.0% |

### `identificationFields` -- 6906 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxon` | 6232 | 90.2% |
| `openTaxon` | 289 | 4.2% |
| `cf` | 16 | 0.2% |
| `aff` | 15 | 0.2% |
| `designation` | 2 | 0.0% |
| `mineralTaxon` | 2 | 0.0% |

### `illustration` -- 687 instances in `data/`

| property | data | data % |
|---|---|---|
| `of` | 374 | 54.4% |
| `depicts` | 304 | 44.3% |
| `uncertain` | 2 | 0.3% |

### `localTimeFields` -- 185 instances in `data/`

| property | data | data % |
|---|---|---|
| `localSeries` | 54 | 29.2% |
| `localSeriesModifier` | 19 | 10.3% |
| `localSeriesRange` | 9 | 4.9% |
| `localStage` | 7 | 3.8% |
| `localPeriod` | 3 | 1.6% |
| `localStageRange` | 2 | 1.1% |
| `localSeriesBoundary` | 1 | 0.5% |
| `localStageModifier` | 1 | 0.5% |
| `localStageBoundary` | 0 | 0.0% |

### `locality` -- 127 instances in `data/`

| property | data | data % |
|---|---|---|
| `location` | 127 | 100.0% |
| `localityNumbers` | 46 | 36.2% |
| `mapSheet` | 31 | 24.4% |
| `landSurvey` | 12 | 9.4% |
| `notes` | 9 | 7.1% |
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

### `locationFields` -- 6906 instances in `data/`

| property | data | data % |
|---|---|---|
| `illustrations` | 218 | 3.2% |

### `materialEntry` -- 331 instances in `data/`

| property | data | data % |
|---|---|---|
| `numbers` | 305 | 92.1% |
| `prefix` | 302 | 91.2% |
| `role` | 230 | 69.5% |
| `locality` | 182 | 55.0% |
| `horizon` | 179 | 54.1% |
| `asPrinted` | 87 | 26.3% |
| `notes` | 73 | 22.1% |
| `labels` | 23 | 6.9% |
| `preparation` | 17 | 5.1% |
| `repository` | 17 | 5.1% |
| `count` | 11 | 3.3% |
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

### `materialsFields` -- 6113 instances in `data/`

| property | data | data % |
|---|---|---|
| `material` | 143 | 2.3% |
| `ranges` | 113 | 1.8% |
| `occurrences` | 69 | 1.1% |
| `localities` | 58 | 0.9% |
| `horizons` | 56 | 0.9% |

### `metaFields` -- 6906 instances in `data/`

| property | data | data % |
|---|---|---|
| `notes` | 569 | 8.2% |
| `editorial` | 120 | 1.7% |

### `modularDate` -- 416 instances in `data/`

| property | data | data % |
|---|---|---|
| `year` | 416 | 100.0% |
| `month` | 97 | 23.3% |
| `day` | 38 | 9.1% |
| `/then/oneOf/2.day` | 23 | 100.0% |
| `/then/oneOf/2.month` | 23 | 100.0% |
| `/then/oneOf/1.day` | 13 | 100.0% |
| `/then/oneOf/1.month` | 13 | 100.0% |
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

### `person` -- 350 instances in `data/`

| property | data | data % |
|---|---|---|
| `given` | 350 | 100.0% |
| `surname` | 350 | 100.0% |
| `birth` | 120 | 34.3% |
| `death` | 118 | 33.7% |
| `suffix` | 0 | 0.0% |

### `phylogeny` -- 36 instances in `data/`

| property | data | data % |
|---|---|---|
| `tree` | 36 | 100.0% |
| `treeType` | 36 | 100.0% |
| `methodology` | 18 | 50.0% |
| `notes` | 7 | 19.4% |
| `characteristics` | 1 | 2.8% |

### `publication` -- 186 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 186 | 100.0% |
| `editors` | 10 | 5.4% |
| `place` | 8 | 4.3% |
| `publisher` | 8 | 4.3% |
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

### `relationalFields` -- 6113 instances in `data/`

| property | data | data % |
|---|---|---|
| `synonyms` | 391 | 6.4% |
| `moved` | 83 | 1.4% |
| `type` | 41 | 0.7% |
| `lapsus` | 7 | 0.1% |
| `non` | 7 | 0.1% |
| `or` | 6 | 0.1% |
| `corrected` | 5 | 0.1% |
| `removed` | 3 | 0.0% |
| `substituted` | 3 | 0.0% |
| `lapsusFor` | 1 | 0.0% |

### `repositories` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/additionalProperties.name` | 65 | 100.0% |
| `/additionalProperties.type` | 65 | 100.0% |
| `/additionalProperties.prefixes` | 56 | 86.2% |
| `/additionalProperties.place` | 39 | 60.0% |
| `/additionalProperties.within` | 17 | 26.2% |
| `/additionalProperties.subject` | 15 | 23.1% |
| `/additionalProperties.notes` | 12 | 18.5% |
| `/additionalProperties.otherNames` | 3 | 4.6% |

### `roles` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/additionalProperties.meaning` | 12 | 100.0% |
| `/additionalProperties.regulated` | 12 | 100.0% |
| `/additionalProperties.article` | 6 | 50.0% |
| `/additionalProperties.notes` | 6 | 50.0% |
| `/additionalProperties.equivalent` | 2 | 16.7% |

### `sectionFields` -- 6113 instances in `data/`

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

### `taxonRecord` -- 2896 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 2896 | 100.0% |
| `authority` | 2695 | 93.1% |
| `/if.authority` | 2694 | 100.0% |
| `rank` | 1037 | 35.8% |
| `notes` | 263 | 9.1% |
| `altSpellingOf` | 144 | 5.0% |
| `lang` | 75 | 2.6% |
| `originalParent` | 67 | 2.3% |
| `vulgarSpellingOf` | 37 | 1.3% |
| `needsQualification` | 22 | 0.8% |
| `altRankOf` | 19 | 0.7% |
| `homonym` | 19 | 0.7% |
| `latinSpellingOf` | 15 | 0.5% |
| `bracket` | 9 | 0.3% |
| `designation` | 6 | 0.2% |
| `altGenderOf` | 4 | 0.1% |
| `holotype` | 1 | 0.0% |
| `mineral` | 1 | 0.0% |
| `status` | 1 | 0.0% |

### `timeFields` -- 185 instances in `data/`

| property | data | data % |
|---|---|---|
| `period` | 91 | 49.2% |
| `series` | 63 | 34.1% |
| `seriesRange` | 26 | 14.1% |
| `stage` | 25 | 13.5% |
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

### `tree` -- 6906 instances in `data/`

| property | data | data % |
|---|---|---|
| `children` | 2306 | 33.4% |
| `pages` | 1348 | 19.5% |
| `rank` | 950 | 13.8% |
| `authority` | 393 | 5.7% |
| `parents` | 366 | 5.3% |
| `bracketEnd` | 28 | 0.4% |
| `bracketStart` | 28 | 0.4% |
| `mergeInto` | 14 | 0.2% |
| `altPlacements` | 6 | 0.1% |

### `treeDocument` -- 238 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxonomies` | 234 | 98.3% |
| `prefixes` | 37 | 15.5% |
| `phylogenies` | 25 | 10.5% |
| `notes` | 23 | 9.7% |
| `horizons` | 10 | 4.2% |
| `localities` | 10 | 4.2% |
| `unused` | 5 | 2.1% |
| `assumptions` | 1 | 0.4% |
| `localityRegister` | 1 | 0.4% |

### `typeNode` -- 41 instances in `data/`

| property | data | data % |
|---|---|---|
| `fixation` | 2 | 4.9% |
| `fixedBy` | 0 | 0.0% |

### `uncertaintyFields` -- 6906 instances in `data/`

| property | data | data % |
|---|---|---|
| `provisional` | 149 | 2.2% |
| `tentative` | 18 | 0.3% |
| `questionable` | 14 | 0.2% |
| `quotedParent` | 14 | 0.2% |
| `sensu` | 10 | 0.1% |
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

4 of 4 members used, 304 occurrences.

| value | count |
|---|---|
| `'cast'` | 132 |
| `'specimen'` | 93 |
| `'drawing'` | 74 |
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

26 of 32 members used, 1884 occurrences.

| value | count |
|---|---|
| `'Order'` | 354 |
| `'Class'` | 353 |
| `'species'` | 293 |
| `'Family'` | 268 |
| `'genus'` | 170 |
| `'variety'` | 103 |
| `'Phylum'` | 63 |
| `'Subphylum'` | 56 |
| `'Superfamily'` | 35 |
| `'Subclass'` | 27 |
| `'Subfamily'` | 26 |
| `'Division'` | 26 |
| `'Suborder'` | 24 |
| `'subgenus'` | 21 |
| `'Grade'` | 15 |
| `'section'` | 14 |
| `'Group'` | 10 |
| `'Kingdom'` | 8 |
| `'Subtypus'` | 5 |
| `'Superorder'` | 4 |
| `'Subkingdom'` | 2 |
| `'Typus'` | 2 |
| `'Branch'` | 2 |
| `'Parvclass'` | 1 |
| `'Embranchement'` | 1 |
| `'Superphylum'` | 1 |

**Never used (6):** `'Domain'`, `'Infraphylum'`, `'Superclass'`, `'Infraclass'`, `'subspecies'`, `'Unranked'`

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

3 of 4 members used, 65 occurrences.

| value | count |
|---|---|
| `'institution'` | 43 |
| `'collection'` | 17 |
| `'person'` | 5 |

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

20 of 48 members used, 115 occurrences.

| value | count |
|---|---|
| `'Middle Ordovician'` | 35 |
| `'Lower Ordovician'` | 21 |
| `'Middle Cambrian'` | 13 |
| `'Lower Devonian'` | 8 |
| `'Cambrian Series 3'` | 6 |
| `'Middle Devonian'` | 5 |
| `'Holocene'` | 5 |
| `'Upper Devonian'` | 4 |
| `'Lower Silurian'` | 3 |
| `'Lower Cambrian'` | 3 |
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
| `phylogeny#/$defs/article/properties/articleNumber` | integer/string | intx6, strx2 | `e1465`, `e38296` | - |
| `phylogeny#/$defs/article/properties/chapter` | integer/string | strx2 | `III. Stamm. Echinodermat...`, `Report of E. Billings, E...` | integer |
| `phylogeny#/$defs/article/properties/number` | integer/string | intx195, strx13 | `Supplement`, `1/2`, `Part 4, No. 220`, `Adv. Pr.` | - |
| `phylogeny#/$defs/article/properties/pages/items` | integer/string | intx502, strx48 | `supplementary 17`, `supplementary 1`, `S637`, `S634` | - |
| `phylogeny#/$defs/article/properties/plates/items` | integer/string | intx33, strx17 | `II`, `I`, `XXXVII`, `VI` | - |
| `phylogeny#/$defs/article/properties/series` | integer/string | intx10, strx4 | `A`, `New Series` | - |
| `phylogeny#/$defs/article/properties/volume` | integer/string | intx301, strx26 | `New Series`, `3: Echinoderms: Notes fo...`, `Report of the 68th Meeti...`, `Eighty-Three Plates to A...` | - |
| `phylogeny#/$defs/citationNumber` | integer/string | intx3108, strx474 | `5f`, `3g`, `3d`, `3f` | - |
| `phylogeny#/$defs/cladisticFields/properties/matrix/items` | integer/string | intx139, strx5 | `?` | - |
| `phylogeny#/$defs/editorialObject/properties/corrections/properties/authority/properties/auth` | array/null | nullx7, listx1 | - | - |
| `phylogeny#/$defs/editorialObject/properties/inferred` | boolean/array | boolx50, listx46 | - | - |
| `phylogeny#/$defs/locationFields/properties/illustrations` | array/null | listx205, nullx13 | - | - |
| `phylogeny#/$defs/materialsFields/properties/material` | array/null | listx134, nullx9 | - | - |
| `phylogeny#/$defs/materialsFields/properties/occurrences` | array/null | nullx41, listx28 | - | - |
| `phylogeny#/$defs/materialsFields/properties/ranges` | array/null | listx72, nullx41 | - | - |
| `phylogeny#/$defs/person/properties/death` | integer/null | intx117, nullx1 | - | - |
| `phylogeny#/$defs/phylogeny/properties/characteristics/items/additionalProperties/additionalProperties` | integer/string | intx40 | - | string |
| `phylogeny#/$defs/printedNumber` | string/integer | intx691, strx501 | `HS81`, `Ech-04-009`, `Ech-04-008`, `Ech-04-007` | - |
| `phylogeny#/$defs/relationalFields/properties/synonyms` | array/null | listx391 | - | null |
| `phylogeny#/$defs/sectionRecord/properties/name` | string/null | strx11, nullx3 | `Stellatae`, `Radiatae`, `Multivalvia`, `Lunatae` | - |
| `phylogeny#/$defs/taxonRecord/properties/holotype/additionalProperties/items` | array/string/integer | strx1 | `E23470` | array, integer |
| `phylogeny#/$defs/taxonRecord/properties/name` | string/null | strx2637, nullx259 | `Zoophyta`, `Zoophytes`, `Zoophites`, `Zoanthida` | - |
| `tree#/properties/children` | array/null | listx2271, nullx35 | - | - |

