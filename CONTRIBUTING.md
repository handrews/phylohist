# Contributing to the Phylohist Project

This project began as a hobby project, and is gradually becoming
more rigorous.  It may or may not ever be of interest to others,
but this document sets out conventions to which I am trying to adhere.

As of late 2026, I am working to bring the data up to a uniform standard,
where the level of completion is reasonably clear from the data itself.

## Identifier ranges, including page numbers.

Many fields, most notably `pages` (except in `sources.py`) take
a very flexible format, allowing either integers or strings
(but not non-integer numbers as they are usually dotted notation
and not floating-point numbers).  Written in terms of page numbers:

* A single page number indicates just that page
    * "page 42" becomes `pages: 42`
* A single-level array indicates _disjoint pages_:
    * "pages 5, 7, 23" becomes `pages: [5, 7, 23]`
* A nested array is a _page range_:
    * "pages 1–10" becomes `pages: [[1, 10]]`
* This also allows disjoint pages and page ranges:
    * "pages 1–3, 8, 10–12" becomes `pages: [[1, 3], 8, [10, 12]]`

Style guidance:
  * Use YAML's block structure for the first array level, inline for the second.
  * Use the range syntax whenever possible.

```yaml
pages:
- [1, 2]
- 10
- [20, 40]
```

## Entering complete lists of child taxa

While `children: null` indicates (on taxa higher than species level)
that no children are given in the tree, there is no way to express
that only some of the listed children have been entered.  Therefore:

* If one child is listed, all children MUST be listed.
* If a species is listed, all subspecies and varieties MUST be listed.

## Pre-Linnaean synonyms can be omitted.

When two adjacent numbers could either be `[1, 2]` or `[[1, 2]]`,
+prefer `[[1, 2]]` to 
Its origins are a set of text files with markdown-ish
trees to organize notes as I researched various taxonomic questions.

These became YAML files, and then gained quirkily-defined relational
keys to enfoce some level of data integrity at load time, without
me having to manage a database schema.


