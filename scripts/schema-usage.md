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
| `illustration` | `phylogeny#/$defs/illustration/properties/editorial` |
| `localTimeFields` | `phylogeny#/$defs/localTimeFields/properties/localStageBoundary` |
| `locality` | `phylogeny#/$defs/locality/properties/collectedDate`<br>`phylogeny#/$defs/locality/properties/sources`<br>`phylogeny#/$defs/locality/properties/sources/items`<br>`phylogeny#/$defs/locality/properties/tentative`<br>`phylogeny#/$defs/locality/properties/tentative/oneOf/0`<br>`phylogeny#/$defs/locality/properties/tentative/oneOf/1`<br>`phylogeny#/$defs/locality/properties/tentative/oneOf/1/items` |
| `localityNumber` | `phylogeny#/$defs/localityNumber/not`<br>`phylogeny#/$defs/localityNumber/properties/register` |
| `materialEntry` | `phylogeny#/$defs/materialEntry/not`<br>`phylogeny#/$defs/materialEntry/properties/formerIds`<br>`phylogeny#/$defs/materialEntry/properties/formerIds/items`<br>`phylogeny#/$defs/materialEntry/properties/fragmentOf`<br>`phylogeny#/$defs/materialEntry/properties/horizon/oneOf/1`<br>`phylogeny#/$defs/materialEntry/properties/roleUncertain`<br>`phylogeny#/$defs/materialEntry/properties/sameAs/oneOf/1`<br>`phylogeny#/$defs/materialEntry/properties/sameAs/oneOf/1/items`<br>`phylogeny#/$defs/materialEntry/properties/tentative` |
| `occurrence` | `phylogeny#/$defs/occurrence/properties/notes`<br>`phylogeny#/$defs/occurrence/properties/tentative` |
| `occurrenceTentative` | `phylogeny#/$defs/occurrenceTentative`<br>`phylogeny#/$defs/occurrenceTentative/items` |
| `person` | `phylogeny#/$defs/person/properties/suffix` |
| `publication` | `phylogeny#/$defs/publication/properties/type` |
| `range` | `phylogeny#/$defs/range/properties/editorial` |
| `relationalFields` | `phylogeny#/$defs/relationalFields/properties/type/oneOf/1` |
| `sameAsLink` | `phylogeny#/$defs/sameAsLink/oneOf/0`<br>`phylogeny#/$defs/sameAsLink/properties/numbers`<br>`phylogeny#/$defs/sameAsLink/properties/numbers/items`<br>`phylogeny#/$defs/sameAsLink/properties/of`<br>`phylogeny#/$defs/sameAsLink/properties/prefix` |
| `sectionRecord` | `phylogeny#/$defs/sectionRecord/properties/authority/not` |
| `taxonRecord` | `phylogeny#/$defs/taxonRecord/properties/authority/not`<br>`phylogeny#/$defs/taxonRecord/properties/holotype/additionalProperties/items/items` |
| `timeFields` | `phylogeny#/$defs/timeFields/properties/eon`<br>`phylogeny#/$defs/timeFields/properties/era`<br>`phylogeny#/$defs/timeFields/properties/seriesBoundary`<br>`phylogeny#/$defs/timeFields/properties/stageRange` |
| `typeNode` | `phylogeny#/$defs/typeNode/properties/fixedBy` |

## 2. Property frequency by `$defs`

`data %` is the share of that container's instances carrying the
property.

### `actAndModifierFields` -- 6656 instances in `data/`

| property | data | data % |
|---|---|---|
| `new` | 1738 | 26.1% |
| `isType` | 348 | 5.2% |
| `emended` | 62 | 0.9% |
| `pars` | 31 | 0.5% |
| `translated` | 20 | 0.3% |
| `emendedBy` | 19 | 0.3% |
| `nudum` | 13 | 0.2% |
| `group` | 12 | 0.2% |
| `term` | 12 | 0.2% |
| `recombined` | 5 | 0.1% |
| `restricted` | 2 | 0.0% |
| `restrictedBy` | 0 | 0.0% |

### `article` -- 460 instances in `data/`

| property | data | data % |
|---|---|---|
| `authors` | 460 | 100.0% |
| `pubDate` | 459 | 99.8% |
| `volume` | 361 | 78.5% |
| `title` | 334 | 72.6% |
| `identifiers` | 325 | 70.7% |
| `pages` | 305 | 66.3% |
| `journal` | 291 | 63.3% |
| `number` | 228 | 49.6% |
| `identifiers.url` | 218 | 67.1% |
| `book` | 168 | 36.5% |
| `processDates` | 109 | 23.7% |
| `identifiers.doi` | 85 | 26.2% |
| `notes` | 76 | 16.5% |
| `processDates.accepted` | 70 | 64.2% |
| `processDates.received` | 59 | 54.1% |
| `audit` | 48 | 10.4% |
| `audit.notes` | 48 | 100.0% |
| `audit.state` | 48 | 100.0% |
| `audit.coverage` | 30 | 62.5% |
| `processDates.online` | 30 | 27.5% |
| `plates` | 28 | 6.1% |
| `identifiers.jstor` | 26 | 8.0% |
| `processDates.revised` | 20 | 18.3% |
| `series` | 16 | 3.5% |
| `articleNumber` | 12 | 2.6% |
| `processDates.read` | 11 | 10.1% |
| `chapter` | 9 | 2.0% |
| `seen` | 5 | 1.1% |
| `processDates.submitted` | 4 | 3.7% |
| `processDates.transmitted` | 4 | 3.7% |
| `processDates.conferenceEnd` | 3 | 2.8% |
| `processDates.conferenceStart` | 3 | 2.8% |
| `processDates.issued` | 3 | 2.8% |
| `translationOf` | 2 | 0.4% |
| `translations` | 2 | 0.4% |
| `/oneOf/3.inPrep` | 1 | 100.0% |
| `editors` | 1 | 0.2% |
| `inPrep` | 1 | 0.2% |
| `processDates.printed` | 1 | 0.9% |
| `processDates.published` | 1 | 0.9% |
| `processDates.resubmitted` | 1 | 0.9% |
| `processDates.unknown` | 1 | 0.9% |
| `quotes` | 1 | 0.2% |
| `reading` | 0 | 0.0% |

### `authority` -- 3352 instances in `data/`

| property | data | data % |
|---|---|---|
| `source` | 2302 | 68.7% |
| `auth` | 1027 | 30.6% |
| `year` | 1018 | 30.4% |
| `pages` | 585 | 17.5% |
| `illustrations` | 184 | 5.5% |
| `attributedTo` | 41 | 1.2% |
| `in` | 29 | 0.9% |
| `notes` | 19 | 0.6% |
| `ex` | 15 | 0.4% |
| `auctt` | 3 | 0.1% |

### `citationFields` -- 10612 instances in `data/`

| property | data | data % |
|---|---|---|
| `citedAs` | 1625 | 15.3% |

### `cladisticFields` -- 793 instances in `data/`

| property | data | data % |
|---|---|---|
| `outgroup` | 19 | 2.4% |
| `matrix` | 8 | 1.0% |
| `bootstrap` | 6 | 0.8% |
| `data` | 0 | 0.0% |

### `editorialObject` -- 150 instances in `data/`

| property | data | data % |
|---|---|---|
| `basis` | 150 | 100.0% |
| `inferred` | 118 | 78.7% |
| `corrections` | 33 | 22.0% |
| `corrections.authority` | 24 | 72.7% |
| `corrections.authority.source` | 22 | 91.7% |
| `corrections.authority.auth` | 10 | 41.7% |
| `corrections.authority.year` | 10 | 41.7% |
| `corrections.authority.in` | 0 | 0.0% |

### `figureLocatorFields` -- 1082 instances in `data/`

| property | data | data % |
|---|---|---|
| `figures` | 961 | 88.8% |
| `plate` | 551 | 50.9% |
| `page` | 487 | 45.0% |
| `textFigures` | 91 | 8.4% |
| `notes` | 48 | 4.4% |
| `non` | 0 | 0.0% |

### `horizon` -- 152 instances in `data/`

| property | data | data % |
|---|---|---|
| `unit` | 148 | 97.4% |
| `biozone` | 57 | 37.5% |
| `notes` | 20 | 13.2% |
| `biota` | 14 | 9.2% |
| `biozoneRange` | 6 | 3.9% |
| `editorial` | 3 | 2.0% |
| `tentative` | 2 | 1.3% |
| `fauna` | 1 | 0.7% |
| `biozones` | 0 | 0.0% |
| `sources` | 0 | 0.0% |

### `identificationFields` -- 7449 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxon` | 6699 | 89.9% |
| `openTaxon` | 318 | 4.3% |
| `cf` | 19 | 0.3% |
| `aff` | 18 | 0.2% |
| `designation` | 2 | 0.0% |
| `mineralTaxon` | 2 | 0.0% |

### `illustration` -- 1082 instances in `data/`

| property | data | data % |
|---|---|---|
| `of` | 670 | 61.9% |
| `depicts` | 610 | 56.4% |
| `uncertain` | 2 | 0.2% |
| `editorial` | 0 | 0.0% |

### `localTimeFields` -- 229 instances in `data/`

| property | data | data % |
|---|---|---|
| `localSeries` | 56 | 24.5% |
| `localSeriesModifier` | 19 | 8.3% |
| `localStage` | 13 | 5.7% |
| `localSeriesRange` | 9 | 3.9% |
| `localPeriod` | 4 | 1.7% |
| `localStageModifier` | 3 | 1.3% |
| `localStageRange` | 2 | 0.9% |
| `localSeriesBoundary` | 1 | 0.4% |
| `localStageBoundary` | 0 | 0.0% |

### `locality` -- 174 instances in `data/`

| property | data | data % |
|---|---|---|
| `location` | 174 | 100.0% |
| `localityNumbers` | 46 | 26.4% |
| `mapSheet` | 31 | 17.8% |
| `notes` | 19 | 10.9% |
| `landSurvey` | 14 | 8.0% |
| `coordinatesAsPrinted` | 5 | 2.9% |
| `collectedBy` | 2 | 1.1% |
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

### `locationFields` -- 7449 instances in `data/`

| property | data | data % |
|---|---|---|
| `illustrations` | 257 | 3.5% |

### `materialEntry` -- 410 instances in `data/`

| property | data | data % |
|---|---|---|
| `numbers` | 357 | 87.1% |
| `prefix` | 344 | 83.9% |
| `locality` | 255 | 62.2% |
| `horizon` | 252 | 61.5% |
| `role` | 252 | 61.5% |
| `asPrinted` | 87 | 21.2% |
| `notes` | 85 | 20.7% |
| `repository` | 33 | 8.0% |
| `labels` | 31 | 7.6% |
| `count` | 30 | 7.3% |
| `preparation` | 17 | 4.1% |
| `editorial` | 11 | 2.7% |
| `collectedBy` | 10 | 2.4% |
| `localityNumbers` | 8 | 2.0% |
| `collectedDate` | 7 | 1.7% |
| `holder` | 6 | 1.5% |
| `parts` | 6 | 1.5% |
| `castOf` | 3 | 0.7% |
| `sameAs` | 2 | 0.5% |
| `uncertain` | 2 | 0.5% |
| `examined` | 1 | 0.2% |
| `listComplete` | 1 | 0.2% |
| `roleAct` | 1 | 0.2% |
| `status` | 1 | 0.2% |
| `formerIds` | 0 | 0.0% |
| `fragmentOf` | 0 | 0.0% |
| `roleUncertain` | 0 | 0.0% |
| `tentative` | 0 | 0.0% |

### `materialsFields` -- 6656 instances in `data/`

| property | data | data % |
|---|---|---|
| `material` | 191 | 2.9% |
| `ranges` | 113 | 1.7% |
| `occurrences` | 69 | 1.0% |
| `localities` | 58 | 0.9% |
| `horizons` | 56 | 0.8% |

### `metaFields` -- 7449 instances in `data/`

| property | data | data % |
|---|---|---|
| `notes` | 595 | 8.0% |
| `editorial` | 134 | 1.8% |

### `modularDate` -- 459 instances in `data/`

| property | data | data % |
|---|---|---|
| `year` | 459 | 100.0% |
| `month` | 109 | 23.7% |
| `day` | 45 | 9.8% |
| `/then/oneOf/2.day` | 25 | 100.0% |
| `/then/oneOf/2.month` | 25 | 100.0% |
| `/then/oneOf/1.day` | 17 | 100.0% |
| `/then/oneOf/1.month` | 17 | 100.0% |
| `months` | 6 | 1.3% |
| `/then/oneOf/0.day` | 3 | 100.0% |
| `/then/oneOf/0.month` | 3 | 100.0% |
| `season` | 1 | 0.2% |

### `occurrence` -- 30 instances in `data/`

| property | data | data % |
|---|---|---|
| `locality` | 30 | 100.0% |
| `horizon` | 27 | 90.0% |
| `notes` | 0 | 0.0% |
| `tentative` | 0 | 0.0% |

### `person` -- 423 instances in `data/`

| property | data | data % |
|---|---|---|
| `given` | 423 | 100.0% |
| `surname` | 423 | 100.0% |
| `birth` | 133 | 31.4% |
| `death` | 131 | 31.0% |
| `suffix` | 0 | 0.0% |

### `phylogeny` -- 36 instances in `data/`

| property | data | data % |
|---|---|---|
| `tree` | 36 | 100.0% |
| `treeType` | 36 | 100.0% |
| `methodology` | 18 | 50.0% |
| `notes` | 7 | 19.4% |
| `characteristics` | 1 | 2.8% |

### `publication` -- 206 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 206 | 100.0% |
| `editors` | 11 | 5.3% |
| `place` | 8 | 3.9% |
| `publisher` | 8 | 3.9% |
| `notes` | 6 | 2.9% |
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

### `rankExceptions` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/items.name` | 9 | 100.0% |
| `/items.note` | 9 | 100.0% |
| `/items.rank` | 9 | 100.0% |

### `ranks` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `ranks/items.name` | 33 | 100.0% |
| `ranks/items.informal` | 10 | 30.3% |
| `suffixes/items.ranks` | 6 | 100.0% |
| `suffixes/items.suffix` | 6 | 100.0% |
| `ranks/items.group` | 5 | 15.2% |
| `ranks/items.endings/items.suffix` | 4 | 100.0% |
| `ranks/items.endings` | 3 | 9.1% |
| `checkedFrom` | 1 | 100.0% |
| `ranks` | 1 | 100.0% |
| `ranks/items.endings/items.before` | 1 | 25.0% |
| `suffixes` | 1 | 100.0% |

### `relationalFields` -- 6656 instances in `data/`

| property | data | data % |
|---|---|---|
| `synonyms` | 432 | 6.5% |
| `moved` | 89 | 1.3% |
| `type` | 74 | 1.1% |
| `corrected` | 15 | 0.2% |
| `non` | 10 | 0.2% |
| `lapsus` | 9 | 0.1% |
| `or` | 6 | 0.1% |
| `removed` | 6 | 0.1% |
| `substituted` | 3 | 0.0% |
| `lapsusFor` | 1 | 0.0% |

### `repositories` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/additionalProperties.name` | 73 | 100.0% |
| `/additionalProperties.type` | 73 | 100.0% |
| `/additionalProperties.prefixes` | 62 | 84.9% |
| `/additionalProperties.place` | 44 | 60.3% |
| `/additionalProperties.within` | 20 | 27.4% |
| `/additionalProperties.subject` | 15 | 20.5% |
| `/additionalProperties.notes` | 12 | 16.4% |
| `/additionalProperties.otherNames` | 3 | 4.1% |

### `roles` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/additionalProperties.meaning` | 12 | 100.0% |
| `/additionalProperties.regulated` | 12 | 100.0% |
| `/additionalProperties.article` | 6 | 50.0% |
| `/additionalProperties.notes` | 6 | 50.0% |
| `/additionalProperties.equivalent` | 2 | 16.7% |

### `sameAsLink` -- 2 instances in `data/`

| property | data | data % |
|---|---|---|
| `labels` | 2 | 100.0% |
| `source` | 2 | 100.0% |
| `numbers` | 0 | 0.0% |
| `of` | 0 | 0.0% |
| `prefix` | 0 | 0.0% |

### `sectionFields` -- 6656 instances in `data/`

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

### `taxonRecord` -- 3163 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 3163 | 100.0% |
| `authority` | 2907 | 91.9% |
| `/if.authority` | 2906 | 100.0% |
| `rank` | 1261 | 39.9% |
| `notes` | 313 | 9.9% |
| `altSpellingOf` | 168 | 5.3% |
| `lang` | 97 | 3.1% |
| `originalParent` | 67 | 2.1% |
| `vulgarSpellingOf` | 45 | 1.4% |
| `needsQualification` | 30 | 0.9% |
| `altRankOf` | 27 | 0.9% |
| `latinSpellingOf` | 27 | 0.9% |
| `homonym` | 20 | 0.6% |
| `bracket` | 9 | 0.3% |
| `altGenderOf` | 7 | 0.2% |
| `designation` | 6 | 0.2% |
| `holotype` | 1 | 0.0% |
| `mineral` | 1 | 0.0% |
| `status` | 1 | 0.0% |

### `timeFields` -- 229 instances in `data/`

| property | data | data % |
|---|---|---|
| `period` | 99 | 43.2% |
| `series` | 91 | 39.7% |
| `stage` | 33 | 14.4% |
| `seriesRange` | 27 | 11.8% |
| `seriesModifier` | 7 | 3.1% |
| `stageModifier` | 6 | 2.6% |
| `stageBoundary` | 3 | 1.3% |
| `stageSlices` | 1 | 0.4% |
| `eon` | 0 | 0.0% |
| `era` | 0 | 0.0% |
| `seriesBoundary` | 0 | 0.0% |
| `stageRange` | 0 | 0.0% |

### `translatedNode` -- 17 instances in `data/`

| property | data | data % |
|---|---|---|
| `by` | 1 | 5.9% |

### `tree` -- 7449 instances in `data/`

| property | data | data % |
|---|---|---|
| `children` | 2493 | 33.5% |
| `pages` | 1554 | 20.9% |
| `rank` | 1068 | 14.3% |
| `authority` | 522 | 7.0% |
| `parents` | 397 | 5.3% |
| `bracketEnd` | 28 | 0.4% |
| `bracketStart` | 28 | 0.4% |
| `mergeInto` | 17 | 0.2% |
| `altPlacements` | 12 | 0.2% |

### `treeDocument` -- 272 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxonomies` | 268 | 98.5% |
| `prefixes` | 54 | 19.9% |
| `horizons` | 33 | 12.1% |
| `localities` | 33 | 12.1% |
| `notes` | 28 | 10.3% |
| `phylogenies` | 25 | 9.2% |
| `unused` | 5 | 1.8% |
| `assumptions` | 1 | 0.4% |
| `localityRegister` | 1 | 0.4% |

### `typeNode` -- 74 instances in `data/`

| property | data | data % |
|---|---|---|
| `fixation` | 2 | 2.7% |
| `fixedBy` | 0 | 0.0% |

### `uncertaintyFields` -- 7449 instances in `data/`

| property | data | data % |
|---|---|---|
| `provisional` | 168 | 2.3% |
| `tentative` | 20 | 0.3% |
| `questionable` | 15 | 0.2% |
| `quotedParent` | 14 | 0.2% |
| `sensu` | 10 | 0.1% |
| `quoted` | 8 | 0.1% |
| `mutable` | 3 | 0.0% |
| `monophyly` | 1 | 0.0% |

## 3. Enum member usage

### `phylogeny#/$defs/actAndModifierFields/properties/group`

3 of 4 members used, 12 occurrences.

| value | count |
|---|---|
| `'informal'` | 5 |
| `'total'` | 4 |
| `'stem'` | 3 |

**Never used (1):** `'crown'`

### `phylogeny#/$defs/actAndModifierFields/properties/term`

3 of 4 members used, 12 occurrences.

| value | count |
|---|---|
| `'stem'` | 7 |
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

4 of 4 members used, 610 occurrences.

| value | count |
|---|---|
| `'specimen'` | 328 |
| `'cast'` | 132 |
| `'drawing'` | 130 |
| `'reconstruction'` | 20 |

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

29 of 33 members used, 2197 occurrences.

| value | count |
|---|---|
| `'Order'` | 409 |
| `'Class'` | 388 |
| `'species'` | 355 |
| `'Family'` | 321 |
| `'genus'` | 215 |
| `'variety'` | 103 |
| `'Phylum'` | 75 |
| `'Subphylum'` | 64 |
| `'Suborder'` | 40 |
| `'Superfamily'` | 38 |
| `'Subclass'` | 34 |
| `'Subfamily'` | 28 |
| `'Division'` | 27 |
| `'subgenus'` | 23 |
| `'Grade'` | 15 |
| `'section'` | 14 |
| `'Group'` | 10 |
| `'Kingdom'` | 9 |
| `'Unranked'` | 6 |
| `'Subtypus'` | 5 |
| `'Superorder'` | 4 |
| `'Subkingdom'` | 3 |
| `'Superphylum'` | 3 |
| `'Typus'` | 2 |
| `'Branch'` | 2 |
| `'Sous-Embranchement'` | 1 |
| `'Parvclass'` | 1 |
| `'Embranchement'` | 1 |
| `'Superclass'` | 1 |

**Never used (4):** `'Domain'`, `'Infraphylum'`, `'Infraclass'`, `'subspecies'`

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

3 of 4 members used, 73 occurrences.

| value | count |
|---|---|
| `'institution'` | 51 |
| `'collection'` | 17 |
| `'person'` | 5 |

**Never used (1):** `'unknown'`

### `phylogeny#/$defs/role`

12 of 12 members used, 266 occurrences.

| value | count |
|---|---|
| `'paratype'` | 102 |
| `'holotype'` | 102 |
| `'plesiotype'` | 32 |
| `'syntype'` | 8 |
| `'lectotype'` | 7 |
| `'figured'` | 3 |
| `'hypotype'` | 3 |
| `'topotype'` | 3 |
| `'paralectotype'` | 3 |
| `'chirotype'` | 1 |
| `'cotype'` | 1 |
| `'neotype'` | 1 |

### `phylogeny#/$defs/series`

21 of 48 members used, 145 occurrences.

| value | count |
|---|---|
| `'Middle Ordovician'` | 35 |
| `'Middle Cambrian'` | 27 |
| `'Lower Ordovician'` | 21 |
| `'Lower Cambrian'` | 15 |
| `'Lower Devonian'` | 8 |
| `'Cambrian Series 3'` | 6 |
| `'Middle Devonian'` | 5 |
| `'Holocene'` | 5 |
| `'Upper Devonian'` | 4 |
| `'Lower Silurian'` | 4 |
| `'Upper Ordovician'` | 4 |
| `'Terrenuevian'` | 2 |
| `'Upper Cambrian'` | 1 |
| `'Lower Mississippian'` | 1 |
| `'Middle Permian'` | 1 |
| `'Upper Permian'` | 1 |
| `'Middle Silurian'` | 1 |
| `'Upper Silurian'` | 1 |
| `'Ludlow'` | 1 |
| `'Llandovery'` | 1 |
| `'Cambrian Series 2'` | 1 |

**Never used (27):** `'Miaolingian'`, `'Furongian'`, `'Wenlock'`, `'Přídolí'`, `'Middle Mississippian'`, `'Upper Mississippian'`, `'Lower Pennsylvanian'`, `'Middle Pennsylvanian'`, `'Upper Pennsylvanian'`, `'Lower Permian'`, `'Cisuralian'`, `'Guadalupian'`, `'Lopingian'`, `'Lower Triassic'`, `'Middle Triassic'`, `'Upper Triassic'`, `'Lower Jurassic'`, `'Middle Jurassic'`, `'Upper Jurassic'`, `'Lower Cretaceous'`, `'Upper Cretaceous'`, `'Paleocene'`, `'Eocene'`, `'Oligocene'`, `'Miocene'`, `'Pliocene'`, `'Pleistocene'`

### `phylogeny#/$defs/stage`

15 of 101 members used, 39 occurrences.

| value | count |
|---|---|
| `'Cambrian Stage 5'` | 7 |
| `'Katian'` | 5 |
| `'Cambrian Stage 4'` | 4 |
| `'Wuliuan'` | 3 |
| `'Sandbian'` | 3 |
| `'Cambrian Stage 3'` | 3 |
| `'Emsian'` | 2 |
| `'Tremadocian'` | 2 |
| `'Eifelian'` | 2 |
| `'Floian'` | 2 |
| `'Telychian'` | 2 |
| `'Givetian'` | 1 |
| `'Drumian'` | 1 |
| `'Jiangshanian'` | 1 |
| `'Fortunian'` | 1 |

**Never used (86):** `'Cambrian Stage 2'`, `'Guzhangian'`, `'Paibian'`, `'Cambrian Stage 10'`, `'Dapingian'`, `'Darriwilian'`, `'Hirnantian'`, `'Rhuddanian'`, `'Aeronian'`, `'Sheinwoodian'`, `'Homerian'`, `'Gorstian'`, `'Ludfordian'`, `'Lochkovian'`, `'Pragian'`, `'Frasnian'`, `'Famennian'`, `'Touraisian'`, `'Viséan'`, `'Serpukhovian'`, `'Baskirian'`, `'Moscovian'`, `'Kasimovian'`, `'Gzhelian'`, `'Asselian'`, `'Sakmarian'`, `'Artinskian'`, `'Kungurian'`, `'Roadian'`, `'Wordian'`, `'Capitanian'`, `'Wuchiapingian'`, `'Changhsingian'`, `'Induan'`, `'Olenekian'`, `'Anisian'`, `'Ladinian'`, `'Carnian'`, `'Norian'`, `'Rhaetian'`, `'Hettangian'`, `'Sinemurian'`, `'Toarcian'`, `'Aalenian'`, `'Bajocian'`, `'Bathonian'`, `'Callovian'`, `'Oxfordian'`, `'Kimmeridgian'`, `'Tithonian'`, `'Berriasian'`, `'Valanginian'`, `'Hauterivian'`, `'Barremian'`, `'Aptian'`, `'Albian'`, `'Cenomanian'`, `'Turonian'`, `'Coniacian'`, `'Santonian'`, `'Campanian'`, `'Maastrichtian'`, `'Danian'`, `'Selanian'`, `'Thanetian'`, `'Ypresian'`, `'Lutetian'`, `'Bartonian'`, `'Priabonian'`, `'Rupelian'`, `'Chattian'`, `'Aquitanian'`, `'Burdigalian'`, `'Langhian'`, `'Serravallian'`, `'Tortonian'`, `'Messinian'`, `'Zanclean'`, `'Piacenzian'`, `'Gelasian'`, `'Calabrian'`, `'Chibanian'`, `'Upper Pleistocene'`, `'Greenlandian'`, `'Northgrippian'`, `'Meghalayan'`

### `phylogeny#/$defs/stageModifier`

5 of 6 members used, 35 occurrences.

| value | count |
|---|---|
| `'upper'` | 17 |
| `'lower'` | 13 |
| `'middle'` | 3 |
| `'uppermost'` | 1 |
| `'basal'` | 1 |

**Never used (1):** `'lowermost'`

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
| `phylogeny#/$defs/article/properties/articleNumber` | integer/string | intx8, strx4 | `e1465`, `e3312`, `e38296`, `e9586` | - |
| `phylogeny#/$defs/article/properties/chapter` | integer/string | strx9 | `Is fossil evidence consi...`, `Medusae incertae sedis a...`, `Siphonophorida`, `Scyphomedusae` | integer |
| `phylogeny#/$defs/article/properties/number` | integer/string | intx213, strx15 | `II`, `Supplement`, `1/2`, `Part 4, No. 220` | - |
| `phylogeny#/$defs/article/properties/pages/items` | integer/string | intx564, strx60 | `supplementary 17`, `supplementary 1`, `S637`, `S634` | - |
| `phylogeny#/$defs/article/properties/plates/items` | integer/string | intx33, strx21 | `II`, `I`, `IX`, `IV` | - |
| `phylogeny#/$defs/article/properties/series` | integer/string | intx10, strx6 | `A`, `N.S.`, `new series`, `New Series` | - |
| `phylogeny#/$defs/article/properties/volume` | integer/string | intx333, strx28 | `New Series`, `3: Echinoderms: Notes fo...`, `29 B`, `Jahrgang 1905` | - |
| `phylogeny#/$defs/citationNumber` | integer/string | intx3944, strx860 | `5f`, `3g`, `3d`, `3f` | - |
| `phylogeny#/$defs/cladisticFields/properties/matrix/items` | integer/string | intx139, strx5 | `?` | - |
| `phylogeny#/$defs/editorialObject/properties/corrections/properties/authority/properties/auth` | array/null | nullx9, listx1 | - | - |
| `phylogeny#/$defs/editorialObject/properties/inferred` | boolean/array | listx62, boolx56 | - | - |
| `phylogeny#/$defs/locationFields/properties/illustrations` | array/null | listx244, nullx13 | - | - |
| `phylogeny#/$defs/materialsFields/properties/material` | array/null | listx182, nullx9 | - | - |
| `phylogeny#/$defs/materialsFields/properties/occurrences` | array/null | nullx41, listx28 | - | - |
| `phylogeny#/$defs/materialsFields/properties/ranges` | array/null | listx72, nullx41 | - | - |
| `phylogeny#/$defs/person/properties/death` | integer/null | intx130, nullx1 | - | - |
| `phylogeny#/$defs/phylogeny/properties/characteristics/items/additionalProperties/additionalProperties` | integer/string | intx40 | - | string |
| `phylogeny#/$defs/printedNumber` | string/integer | intx916, strx735 | `HS81`, `R 54916`, `Ech-04-009`, `Ech-04-008` | - |
| `phylogeny#/$defs/relationalFields/properties/synonyms` | array/null | listx432 | - | null |
| `phylogeny#/$defs/sectionRecord/properties/name` | string/null | strx11, nullx3 | `Stellatae`, `Radiatae`, `Multivalvia`, `Lunatae` | - |
| `phylogeny#/$defs/taxonRecord/properties/holotype/additionalProperties/items` | array/string/integer | strx1 | `E23470` | array, integer |
| `phylogeny#/$defs/taxonRecord/properties/name` | string/null | strx2878, nullx285 | `Zoophyta`, `Zoophytes`, `Zoophites`, `Zoanthida` | - |
| `tree#/properties/children` | array/null | listx2449, nullx44 | - | - |

