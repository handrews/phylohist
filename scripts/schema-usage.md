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
| `eonothem` | `phylogeny#/$defs/eonothem` |
| `erathem` | `phylogeny#/$defs/erathem` |
| `figureLocatorFields` | `phylogeny#/$defs/figureLocatorFields/properties/non` |
| `horizon` | `phylogeny#/$defs/horizon/properties/biozones`<br>`phylogeny#/$defs/horizon/properties/biozones/items`<br>`phylogeny#/$defs/horizon/properties/sources`<br>`phylogeny#/$defs/horizon/properties/sources/items`<br>`phylogeny#/$defs/horizon/properties/tentative/oneOf/0` |
| `illustration` | `phylogeny#/$defs/illustration/properties/editorial` |
| `localTimeFields` | `phylogeny#/$defs/localTimeFields/properties/localStageBoundary` |
| `locality` | `phylogeny#/$defs/locality/properties/collectedDate`<br>`phylogeny#/$defs/locality/properties/sources`<br>`phylogeny#/$defs/locality/properties/sources/items`<br>`phylogeny#/$defs/locality/properties/tentative`<br>`phylogeny#/$defs/locality/properties/tentative/oneOf/0`<br>`phylogeny#/$defs/locality/properties/tentative/oneOf/1`<br>`phylogeny#/$defs/locality/properties/tentative/oneOf/1/items` |
| `localityNumber` | `phylogeny#/$defs/localityNumber/not` |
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
| `timeFields` | `phylogeny#/$defs/timeFields/properties/eonothem`<br>`phylogeny#/$defs/timeFields/properties/erathem`<br>`phylogeny#/$defs/timeFields/properties/seriesBoundary`<br>`phylogeny#/$defs/timeFields/properties/stageRange` |
| `typeNode` | `phylogeny#/$defs/typeNode/properties/fixedBy` |

## 2. Property frequency by `$defs`

`data %` is the share of that container's instances carrying the
property.

### `actAndModifierFields` -- 6799 instances in `data/`

| property | data | data % |
|---|---|---|
| `new` | 1791 | 26.3% |
| `isType` | 348 | 5.1% |
| `emended` | 62 | 0.9% |
| `pars` | 31 | 0.5% |
| `nudum` | 21 | 0.3% |
| `translated` | 20 | 0.3% |
| `emendedBy` | 19 | 0.3% |
| `group` | 14 | 0.2% |
| `term` | 13 | 0.2% |
| `recombined` | 5 | 0.1% |
| `restricted` | 2 | 0.0% |
| `restrictedBy` | 0 | 0.0% |

### `article` -- 463 instances in `data/`

| property | data | data % |
|---|---|---|
| `authors` | 463 | 100.0% |
| `pubDate` | 462 | 99.8% |
| `volume` | 363 | 78.4% |
| `title` | 336 | 72.6% |
| `identifiers` | 325 | 70.2% |
| `pages` | 307 | 66.3% |
| `journal` | 293 | 63.3% |
| `number` | 229 | 49.5% |
| `identifiers.url` | 218 | 67.1% |
| `book` | 169 | 36.5% |
| `processDates` | 110 | 23.8% |
| `identifiers.doi` | 85 | 26.2% |
| `notes` | 77 | 16.6% |
| `processDates.accepted` | 71 | 64.5% |
| `processDates.received` | 60 | 54.5% |
| `audit` | 48 | 10.4% |
| `audit.notes` | 48 | 100.0% |
| `audit.state` | 48 | 100.0% |
| `processDates.online` | 31 | 28.2% |
| `audit.coverage` | 30 | 62.5% |
| `plates` | 28 | 6.0% |
| `identifiers.jstor` | 26 | 8.0% |
| `processDates.revised` | 21 | 19.1% |
| `series` | 16 | 3.5% |
| `articleNumber` | 12 | 2.6% |
| `processDates.read` | 11 | 10.0% |
| `chapter` | 9 | 1.9% |
| `seen` | 5 | 1.1% |
| `processDates.submitted` | 4 | 3.6% |
| `processDates.transmitted` | 4 | 3.6% |
| `processDates.conferenceEnd` | 3 | 2.7% |
| `processDates.conferenceStart` | 3 | 2.7% |
| `processDates.issued` | 3 | 2.7% |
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

### `authority` -- 3415 instances in `data/`

| property | data | data % |
|---|---|---|
| `source` | 2353 | 68.9% |
| `auth` | 1039 | 30.4% |
| `year` | 1030 | 30.2% |
| `pages` | 636 | 18.6% |
| `illustrations` | 202 | 5.9% |
| `attributedTo` | 41 | 1.2% |
| `in` | 30 | 0.9% |
| `notes` | 20 | 0.6% |
| `ex` | 15 | 0.4% |
| `auctt` | 3 | 0.1% |

### `citationFields` -- 10817 instances in `data/`

| property | data | data % |
|---|---|---|
| `citedAs` | 1747 | 16.2% |

### `cladisticFields` -- 793 instances in `data/`

| property | data | data % |
|---|---|---|
| `outgroup` | 19 | 2.4% |
| `matrix` | 8 | 1.0% |
| `bootstrap` | 6 | 0.8% |
| `data` | 0 | 0.0% |

### `editorialObject` -- 155 instances in `data/`

| property | data | data % |
|---|---|---|
| `basis` | 155 | 100.0% |
| `inferred` | 121 | 78.1% |
| `corrections` | 35 | 22.6% |
| `corrections.authority` | 24 | 68.6% |
| `corrections.authority.source` | 22 | 91.7% |
| `corrections.authority.auth` | 10 | 41.7% |
| `corrections.authority.year` | 10 | 41.7% |
| `corrections.authority.in` | 0 | 0.0% |

### `figureLocatorFields` -- 1172 instances in `data/`

| property | data | data % |
|---|---|---|
| `figures` | 1051 | 89.7% |
| `plate` | 624 | 53.2% |
| `page` | 504 | 43.0% |
| `textFigures` | 91 | 7.8% |
| `notes` | 51 | 4.4% |
| `non` | 0 | 0.0% |

### `horizon` -- 161 instances in `data/`

| property | data | data % |
|---|---|---|
| `unit` | 157 | 97.5% |
| `biozone` | 62 | 38.5% |
| `notes` | 20 | 12.4% |
| `biota` | 14 | 8.7% |
| `biozoneRange` | 6 | 3.7% |
| `editorial` | 3 | 1.9% |
| `tentative` | 2 | 1.2% |
| `fauna` | 1 | 0.6% |
| `biozones` | 0 | 0.0% |
| `sources` | 0 | 0.0% |

### `identificationFields` -- 7592 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxon` | 6830 | 90.0% |
| `openTaxon` | 326 | 4.3% |
| `cf` | 19 | 0.3% |
| `aff` | 18 | 0.2% |
| `designation` | 2 | 0.0% |
| `mineralTaxon` | 2 | 0.0% |

### `illustration` -- 1172 instances in `data/`

| property | data | data % |
|---|---|---|
| `of` | 758 | 64.7% |
| `depicts` | 697 | 59.5% |
| `uncertain` | 2 | 0.2% |
| `editorial` | 0 | 0.0% |

### `localTimeFields` -- 238 instances in `data/`

| property | data | data % |
|---|---|---|
| `localSeries` | 56 | 23.5% |
| `localSeriesModifier` | 19 | 8.0% |
| `localStage` | 16 | 6.7% |
| `localSeriesRange` | 9 | 3.8% |
| `localSystem` | 4 | 1.7% |
| `localStageModifier` | 3 | 1.3% |
| `localStageRange` | 2 | 0.8% |
| `localSeriesBoundary` | 1 | 0.4% |
| `localStageBoundary` | 0 | 0.0% |

### `locality` -- 183 instances in `data/`

| property | data | data % |
|---|---|---|
| `location` | 183 | 100.0% |
| `localityNumbers` | 48 | 26.2% |
| `mapSheet` | 31 | 16.9% |
| `notes` | 19 | 10.4% |
| `landSurvey` | 14 | 7.7% |
| `coordinatesAsPrinted` | 5 | 2.7% |
| `collectedBy` | 2 | 1.1% |
| `editorial` | 1 | 0.5% |
| `paleocontinent` | 1 | 0.5% |
| `collectedDate` | 0 | 0.0% |
| `sources` | 0 | 0.0% |
| `tentative` | 0 | 0.0% |

### `localityNumber` -- 62 instances in `data/`

| property | data | data % |
|---|---|---|
| `number` | 62 | 100.0% |
| `prefix` | 29 | 46.8% |
| `register` | 2 | 3.2% |

### `locationFields` -- 7592 instances in `data/`

| property | data | data % |
|---|---|---|
| `illustrations` | 278 | 3.7% |

### `materialEntry` -- 436 instances in `data/`

| property | data | data % |
|---|---|---|
| `numbers` | 380 | 87.2% |
| `prefix` | 351 | 80.5% |
| `locality` | 279 | 64.0% |
| `horizon` | 276 | 63.3% |
| `role` | 253 | 58.0% |
| `notes` | 89 | 20.4% |
| `asPrinted` | 87 | 20.0% |
| `repository` | 52 | 11.9% |
| `count` | 33 | 7.6% |
| `labels` | 31 | 7.1% |
| `preparation` | 17 | 3.9% |
| `editorial` | 13 | 3.0% |
| `collectedBy` | 10 | 2.3% |
| `localityNumbers` | 8 | 1.8% |
| `collectedDate` | 7 | 1.6% |
| `holder` | 6 | 1.4% |
| `parts` | 6 | 1.4% |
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

### `materialsFields` -- 6799 instances in `data/`

| property | data | data % |
|---|---|---|
| `material` | 215 | 3.2% |
| `ranges` | 113 | 1.7% |
| `occurrences` | 72 | 1.1% |
| `localities` | 58 | 0.9% |
| `horizons` | 56 | 0.8% |

### `metaFields` -- 7592 instances in `data/`

| property | data | data % |
|---|---|---|
| `notes` | 604 | 8.0% |
| `editorial` | 137 | 1.8% |

### `modularDate` -- 462 instances in `data/`

| property | data | data % |
|---|---|---|
| `year` | 462 | 100.0% |
| `month` | 109 | 23.6% |
| `day` | 45 | 9.7% |
| `/then/oneOf/2.day` | 25 | 100.0% |
| `/then/oneOf/2.month` | 25 | 100.0% |
| `/then/oneOf/1.day` | 17 | 100.0% |
| `/then/oneOf/1.month` | 17 | 100.0% |
| `months` | 6 | 1.3% |
| `/then/oneOf/0.day` | 3 | 100.0% |
| `/then/oneOf/0.month` | 3 | 100.0% |
| `season` | 1 | 0.2% |

### `occurrence` -- 33 instances in `data/`

| property | data | data % |
|---|---|---|
| `locality` | 33 | 100.0% |
| `horizon` | 30 | 90.9% |
| `notes` | 0 | 0.0% |
| `tentative` | 0 | 0.0% |

### `person` -- 432 instances in `data/`

| property | data | data % |
|---|---|---|
| `given` | 432 | 100.0% |
| `surname` | 432 | 100.0% |
| `birth` | 135 | 31.2% |
| `death` | 133 | 30.8% |
| `suffix` | 0 | 0.0% |

### `phylogeny` -- 36 instances in `data/`

| property | data | data % |
|---|---|---|
| `tree` | 36 | 100.0% |
| `treeType` | 36 | 100.0% |
| `methodology` | 18 | 50.0% |
| `notes` | 7 | 19.4% |
| `characteristics` | 1 | 2.8% |

### `publication` -- 207 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 207 | 100.0% |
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

### `relationalFields` -- 6799 instances in `data/`

| property | data | data % |
|---|---|---|
| `synonyms` | 435 | 6.4% |
| `type` | 100 | 1.5% |
| `moved` | 89 | 1.3% |
| `corrected` | 15 | 0.2% |
| `non` | 11 | 0.2% |
| `lapsus` | 9 | 0.1% |
| `removed` | 7 | 0.1% |
| `or` | 6 | 0.1% |
| `substituted` | 5 | 0.1% |
| `lapsusFor` | 1 | 0.0% |

### `repositories` -- 1 instances in `data/`

| property | data | data % |
|---|---|---|
| `/additionalProperties.name` | 77 | 100.0% |
| `/additionalProperties.type` | 77 | 100.0% |
| `/additionalProperties.prefixes` | 65 | 84.4% |
| `/additionalProperties.place` | 45 | 58.4% |
| `/additionalProperties.within` | 20 | 26.0% |
| `/additionalProperties.subject` | 16 | 20.8% |
| `/additionalProperties.notes` | 14 | 18.2% |
| `/additionalProperties.otherNames` | 3 | 3.9% |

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

### `sectionFields` -- 6799 instances in `data/`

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

### `taxonRecord` -- 3225 instances in `data/`

| property | data | data % |
|---|---|---|
| `name` | 3225 | 100.0% |
| `authority` | 2966 | 92.0% |
| `/if.authority` | 2965 | 100.0% |
| `rank` | 1321 | 41.0% |
| `notes` | 323 | 10.0% |
| `altSpellingOf` | 169 | 5.2% |
| `lang` | 98 | 3.0% |
| `originalParent` | 67 | 2.1% |
| `vulgarSpellingOf` | 45 | 1.4% |
| `needsQualification` | 35 | 1.1% |
| `latinSpellingOf` | 29 | 0.9% |
| `altRankOf` | 27 | 0.8% |
| `homonym` | 20 | 0.6% |
| `bracket` | 9 | 0.3% |
| `altGenderOf` | 7 | 0.2% |
| `designation` | 6 | 0.2% |
| `holotype` | 1 | 0.0% |
| `mineral` | 1 | 0.0% |
| `status` | 1 | 0.0% |

### `timeFields` -- 238 instances in `data/`

| property | data | data % |
|---|---|---|
| `series` | 99 | 41.6% |
| `system` | 99 | 41.6% |
| `stage` | 33 | 13.9% |
| `seriesRange` | 28 | 11.8% |
| `seriesModifier` | 7 | 2.9% |
| `stageModifier` | 6 | 2.5% |
| `stageBoundary` | 3 | 1.3% |
| `stageSlices` | 1 | 0.4% |
| `eonothem` | 0 | 0.0% |
| `erathem` | 0 | 0.0% |
| `seriesBoundary` | 0 | 0.0% |
| `stageRange` | 0 | 0.0% |

### `translatedNode` -- 17 instances in `data/`

| property | data | data % |
|---|---|---|
| `by` | 1 | 5.9% |

### `tree` -- 7592 instances in `data/`

| property | data | data % |
|---|---|---|
| `children` | 2549 | 33.6% |
| `pages` | 1630 | 21.5% |
| `rank` | 1088 | 14.3% |
| `authority` | 533 | 7.0% |
| `parents` | 402 | 5.3% |
| `bracketEnd` | 28 | 0.4% |
| `bracketStart` | 28 | 0.4% |
| `mergeInto` | 17 | 0.2% |
| `altPlacements` | 13 | 0.2% |

### `treeDocument` -- 277 instances in `data/`

| property | data | data % |
|---|---|---|
| `taxonomies` | 273 | 98.6% |
| `prefixes` | 57 | 20.6% |
| `horizons` | 37 | 13.4% |
| `localities` | 37 | 13.4% |
| `notes` | 29 | 10.5% |
| `phylogenies` | 25 | 9.0% |
| `unused` | 5 | 1.8% |
| `assumptions` | 1 | 0.4% |
| `localityRegister` | 1 | 0.4% |

### `typeNode` -- 100 instances in `data/`

| property | data | data % |
|---|---|---|
| `fixation` | 2 | 2.0% |
| `fixedBy` | 0 | 0.0% |

### `uncertaintyFields` -- 7592 instances in `data/`

| property | data | data % |
|---|---|---|
| `provisional` | 175 | 2.3% |
| `tentative` | 20 | 0.3% |
| `questionable` | 15 | 0.2% |
| `quotedParent` | 14 | 0.2% |
| `quoted` | 10 | 0.1% |
| `sensu` | 10 | 0.1% |
| `mutable` | 3 | 0.0% |
| `monophyly` | 1 | 0.0% |

## 3. Enum member usage

### `phylogeny#/$defs/actAndModifierFields/properties/group`

3 of 4 members used, 14 occurrences.

| value | count |
|---|---|
| `'informal'` | 6 |
| `'total'` | 5 |
| `'stem'` | 3 |

**Never used (1):** `'crown'`

### `phylogeny#/$defs/actAndModifierFields/properties/term`

3 of 4 members used, 13 occurrences.

| value | count |
|---|---|
| `'stem'` | 8 |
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

### `phylogeny#/$defs/eonothem`

0 of 4 members used, 0 occurrences.

**Never used (4):** `'Hadean'`, `'Archean'`, `'Proterozoic'`, `'Phanerozoic'`

### `phylogeny#/$defs/erathem`

0 of 10 members used, 0 occurrences.

**Never used (10):** `'Eoarchean'`, `'Paleoarchean'`, `'Mesoarchean'`, `'Neoarchean'`, `'Paleoproterozoic'`, `'Mesoproterozoic'`, `'Neoproterozoic'`, `'Paleozoic'`, `'Mesozoic'`, `'Cenozoic'`

### `phylogeny#/$defs/illustration/properties/depicts`

4 of 4 members used, 697 occurrences.

| value | count |
|---|---|
| `'specimen'` | 412 |
| `'drawing'` | 133 |
| `'cast'` | 132 |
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

29 of 33 members used, 2274 occurrences.

| value | count |
|---|---|
| `'Order'` | 415 |
| `'Class'` | 395 |
| `'species'` | 381 |
| `'Family'` | 339 |
| `'genus'` | 233 |
| `'variety'` | 103 |
| `'Phylum'` | 75 |
| `'Subphylum'` | 64 |
| `'Suborder'` | 40 |
| `'Superfamily'` | 38 |
| `'Subclass'` | 35 |
| `'Subfamily'` | 28 |
| `'Division'` | 27 |
| `'subgenus'` | 23 |
| `'Grade'` | 15 |
| `'section'` | 14 |
| `'Group'` | 10 |
| `'Kingdom'` | 9 |
| `'Unranked'` | 7 |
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

2 of 4 members used, 16 occurrences.

| value | count |
|---|---|
| `'localities'` | 8 |
| `'specimens'` | 8 |

**Never used (2):** `'samples'`, `'unknown'`

### `phylogeny#/$defs/repositories/additionalProperties/properties/type`

3 of 4 members used, 77 occurrences.

| value | count |
|---|---|
| `'institution'` | 54 |
| `'collection'` | 17 |
| `'person'` | 6 |

**Never used (1):** `'unknown'`

### `phylogeny#/$defs/role`

12 of 12 members used, 267 occurrences.

| value | count |
|---|---|
| `'holotype'` | 103 |
| `'paratype'` | 102 |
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

21 of 48 members used, 155 occurrences.

| value | count |
|---|---|
| `'Middle Ordovician'` | 35 |
| `'Middle Cambrian'` | 31 |
| `'Lower Ordovician'` | 21 |
| `'Lower Cambrian'` | 17 |
| `'Lower Devonian'` | 8 |
| `'Middle Devonian'` | 6 |
| `'Cambrian Series 3'` | 6 |
| `'Upper Devonian'` | 5 |
| `'Holocene'` | 5 |
| `'Lower Silurian'` | 4 |
| `'Upper Ordovician'` | 4 |
| `'Upper Cambrian'` | 3 |
| `'Terrenuevian'` | 2 |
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

### `phylogeny#/$defs/system`

5 of 22 members used, 99 occurrences.

| value | count |
|---|---|
| `'Cambrian'` | 50 |
| `'Ordovician'` | 41 |
| `'Silurian'` | 5 |
| `'Devonian'` | 2 |
| `'Ediacaran'` | 1 |

**Never used (17):** `'Siderian'`, `'Rhyacian'`, `'Orosirian'`, `'Statherian'`, `'Calymmian'`, `'Ectasian'`, `'Stenian'`, `'Tonian'`, `'Cryogenian'`, `'Carboniferous'`, `'Permian'`, `'Triassic'`, `'Jurassic'`, `'Cretaceous'`, `'Paleogene'`, `'Neogene'`, `'Quaternary'`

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
| `phylogeny#/$defs/article/properties/number` | integer/string | intx214, strx15 | `II`, `Supplement`, `1/2`, `Part 4, No. 220` | - |
| `phylogeny#/$defs/article/properties/pages/items` | integer/string | intx568, strx60 | `supplementary 17`, `supplementary 1`, `S637`, `S634` | - |
| `phylogeny#/$defs/article/properties/plates/items` | integer/string | intx33, strx21 | `II`, `I`, `IX`, `IV` | - |
| `phylogeny#/$defs/article/properties/series` | integer/string | intx10, strx6 | `A`, `N.S.`, `new series`, `New Series` | - |
| `phylogeny#/$defs/article/properties/volume` | integer/string | intx335, strx28 | `New Series`, `3: Echinoderms: Notes fo...`, `29 B`, `Jahrgang 1905` | - |
| `phylogeny#/$defs/citationNumber` | integer/string | intx4236, strx885 | `5f`, `3g`, `3d`, `3f` | - |
| `phylogeny#/$defs/cladisticFields/properties/matrix/items` | integer/string | intx139, strx5 | `?` | - |
| `phylogeny#/$defs/editorialObject/properties/corrections/properties/authority/properties/auth` | array/null | nullx9, listx1 | - | - |
| `phylogeny#/$defs/editorialObject/properties/inferred` | boolean/array | listx64, boolx57 | - | - |
| `phylogeny#/$defs/locationFields/properties/illustrations` | array/null | listx265, nullx13 | - | - |
| `phylogeny#/$defs/materialsFields/properties/material` | array/null | listx206, nullx9 | - | - |
| `phylogeny#/$defs/materialsFields/properties/occurrences` | array/null | nullx41, listx31 | - | - |
| `phylogeny#/$defs/materialsFields/properties/ranges` | array/null | listx72, nullx41 | - | - |
| `phylogeny#/$defs/person/properties/death` | integer/null | intx132, nullx1 | - | - |
| `phylogeny#/$defs/phylogeny/properties/characteristics/items/additionalProperties/additionalProperties` | integer/string | intx40 | - | string |
| `phylogeny#/$defs/printedNumber` | string/integer | intx1017, strx764 | `HS81`, `R 54916`, `Ech-04-009`, `Ech-04-008` | - |
| `phylogeny#/$defs/relationalFields/properties/synonyms` | array/null | listx435 | - | null |
| `phylogeny#/$defs/sectionRecord/properties/name` | string/null | strx11, nullx3 | `Stellatae`, `Radiatae`, `Multivalvia`, `Lunatae` | - |
| `phylogeny#/$defs/taxonRecord/properties/holotype/additionalProperties/items` | array/string/integer | strx1 | `E23470` | array, integer |
| `phylogeny#/$defs/taxonRecord/properties/name` | string/null | strx2933, nullx292 | `Zoophyta`, `Zoophytes`, `Zoophites`, `Zoanthida` | - |
| `tree#/properties/children` | array/null | listx2505, nullx44 | - | - |

