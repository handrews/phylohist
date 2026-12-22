"""MCP server exposing the read-only block tools over the claim table.

    phylohist-mcp

Speaks MCP over stdio; `.mcp.json` at the repository root registers the
command for Claude Code, and an installed copy offers it to any MCP
client. Every tool reads the claim table (`store.claims_dir`) and nothing
can write. The descriptions a model sees are `tools.TOOL_DESCRIPTIONS`,
shared with the CLI and the eval runner, and speak of sources, names and
statements, not of files. Block-returning tools carry `rendered`, the
text to reproduce verbatim; every call goes through `tools.call`, so the
parameters are the specs' and the rendering is text. The `plan` tool is
the other route: the model states the blocks an answer is made of and
code builds them (`phylohist.plan`), so a chat can answer without reading
a block.
"""

import importlib.metadata

from mcp.server.mcpserver import MCPServer

from . import plan as plans
from . import tools
from .render import render_composition


def version():
  """The installed package's version, which a client shows beside the
  server's name and which says which snapshot of the table answers; empty
  in a checkout that was never installed."""
  try:
    return importlib.metadata.version('phylohist')
  except importlib.metadata.PackageNotFoundError:
    return ''


server = MCPServer(
  'phylohist',
  version=version(),
  instructions=(
    'A corpus of published taxonomic opinions on Palaeozoic echinoderms, '
    'recorded source by source exactly as printed. Resolve a name first; '
    'then ask for the contents of a source, the placements of a set of '
    'records, their descendants or ancestors across the corpus, or the '
    'history of a name. Every tool returns a block with a rendered form '
    'to reproduce verbatim; a gap is stated with the gap tool. Every '
    'answer must come from what these tools return; a gap in the corpus '
    'is not a gap in the literature. Or resolve the names and papers the '
    'question mentions and state a plan: the plan tool builds the blocks '
    'and returns the rendered answer to reproduce verbatim.'
  ),
)

D = tools.TOOL_DESCRIPTIONS


def _call(tool, **arguments):
  return tools.call(tool, arguments)


@server.tool(description=D['resolve_name'])
def resolve_name(query: str, rank: str | None = None) -> list[dict]:
  return _call('resolve_name', query=query, rank=rank)


@server.tool(description=D['resolve_source'])
def resolve_source(query: str) -> list[dict]:
  return _call('resolve_source', query=query)


@server.tool(description=D['contents'])
def contents(
  record: str | None = None,
  source: str | None = None,
  depth: int | None = None,
  synonymy: bool = False,
  records: list[str] | None = None,
  sources: list[str] | None = None,
  filter: str = 'descendants',
  lowest: str | None = None,
) -> list[dict]:
  return _call(
    'contents',
    source=source,
    record=record,
    depth=depth,
    synonymy=synonymy,
    records=records,
    sources=sources,
    filter=filter,
    lowest=lowest,
  )


@server.tool(description=D['placements'])
def placements(
  records: list[str],
  sources: list[str] | None = None,
  years: list[int | None] | None = None,
  include_variants: bool = True,
  include_synonyms: bool = True,
  trees: list[str] | None = None,
) -> dict:
  return _call(
    'placements',
    records=records,
    sources=sources,
    years=years,
    include_variants=include_variants,
    include_synonyms=include_synonyms,
    trees=trees,
  )


@server.tool(description=D['descendants'])
def descendants(
  records: list[str],
  include_synonyms: bool = True,
  include_variants: bool = True,
  trees: list[str] | None = None,
  years: list[int | None] | None = None,
) -> dict:
  return _call(
    'descendants',
    records=records,
    include_synonyms=include_synonyms,
    include_variants=include_variants,
    trees=trees,
    years=years,
  )


@server.tool(description=D['ancestors'])
def ancestors(
  records: list[str],
  include_variants: bool = True,
  trees: list[str] | None = None,
  years: list[int | None] | None = None,
) -> dict:
  return _call(
    'ancestors', records=records, include_variants=include_variants, trees=trees, years=years
  )


@server.tool(description=D['placed_under'])
def placed_under(
  record: str,
  parent: str,
  include_variants: bool = True,
  trees: list[str] | None = None,
  years: list[int | None] | None = None,
) -> dict:
  return _call(
    'placed_under',
    record=record,
    parent=parent,
    include_variants=include_variants,
    trees=trees,
    years=years,
  )


@server.tool(description=D['history'])
def history(
  record: str,
  include_related: bool = True,
  synonymy: bool = False,
  trees: list[str] | None = None,
  years: list[int | None] | None = None,
) -> dict:
  return _call(
    'history',
    record=record,
    include_related=include_related,
    synonymy=synonymy,
    trees=trees,
    years=years,
  )


@server.tool(description=D['synonymy'])
def synonymy(record: str, source: str | None = None) -> list[dict]:
  return _call('synonymy', record=record, source=source)


@server.tool(description=D['statements'])
def statements(
  record: str, source: str | None = None, kind: str | None = None, act_kind: str | None = None
) -> dict:
  return _call('statements', record=record, source=source, kind=kind, act_kind=act_kind)


@server.tool(description=D['specimen_history'])
def specimen_history(
  number: str | None = None,
  repository: str | None = None,
  source: str | None = None,
  label: str | None = None,
) -> dict:
  return _call('specimen_history', number=number, repository=repository, source=source, label=label)


@server.tool(description=D['source_coverage'])
def source_coverage(source: str) -> dict:
  return _call('source_coverage', source=source)


@server.tool(description=D['gap'])
def gap(source: str | None = None, kind: str | None = None, name: str | None = None) -> dict:
  return _call('gap', source=source, kind=kind, name=name)


@server.tool(description=D['printed_forms'])
def printed_forms(record: str, source: str | None = None) -> dict:
  return _call('printed_forms', record=record, source=source)


@server.tool(description=plans.PLAN_SPEC['description'])
def plan(header: str, blocks: list[dict], question: str | None = None) -> dict:
  outcome = plans.execute({'header': header, 'blocks': blocks, 'question': question})
  composition = outcome['composition']
  return {
    'rendered': render_composition(composition, 'text') if composition else None,
    'blocks': [
      {k: b[k] for k in ('blockId', 'type', 'tool', 'parameters')} for b in outcome['blocks']
    ],
    'errors': outcome['errors'],
  }


def main():
  server.run('stdio')


if __name__ == '__main__':
  main()
