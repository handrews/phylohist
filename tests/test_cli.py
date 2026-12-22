"""Each CLI subcommand prints what the library renders, and nothing else.

Runs the parser and `main` in-process over the test corpus's claim table:
the output of a subcommand equals the rendered block from the library
call with the same parameters, `--style` works on any subcommand, an
unresolved name is an answer with exit 0, and a bad argument exits 2.
"""

import json

import pytest

from phylohist import cli, tools


def run(capsys, *argv):
  code = cli.main(list(argv))
  out = capsys.readouterr().out
  return code, out.rstrip('\n')


@pytest.mark.parametrize(
  'argv, expected, shows',
  [
    (
      ['contents', 'astrocystitidae', '-s', '1994_guensburg_sprinkle', '-f', 'descendants'],
      lambda: tools.contents('1994_guensburg_sprinkle', 'astrocystitidae')[0]['rendered'],
      'Genus Lampteroblastus gen. nov.',
    ),
    (
      ['history', 'rhenopyrgus'],
      lambda: tools.history('rhenopyrgus')['rendered'],
      'Rhenopyrgus Dehm 1961',
    ),
    (
      ['gap', '1983_holloway_jell', 'material'],
      lambda: tools.gap('1983_holloway_jell', 'material')['rendered'],
      'The material printed in Holloway & Jell 1983 has not yet been entered',
    ),
    (
      ['descendants', 'edrioblastoidea', '--no-synonyms'],
      lambda: tools.descendants(['edrioblastoidea'], include_synonyms=False)['rendered'],
      'Astrocystites',
    ),
    (
      ['ancestors', 'rhenopyrgidae', '--years', '1990', '2020'],
      lambda: tools.ancestors(['rhenopyrgidae'], years=(1990, 2020))['rendered'],
      'Above Rhenopyrgidae',
    ),
    (
      ['under', 'Rhenopyrgus grayae', 'Rhenopyrgidae'],
      lambda: tools.placed_under('Rhenopyrgus grayae', 'Rhenopyrgidae')['rendered'],
      'under Rhenopyrgidae',
    ),
    (
      ['placements', 'astrocystitidae', 'rhenopyrgidae', '--sources', '1994_guensburg_sprinkle'],
      lambda: tools.placements(
        ['astrocystitidae', 'rhenopyrgidae'], sources=['1994_guensburg_sprinkle']
      )['rendered'],
      'Guensburg & Sprinkle 1994',
    ),
    (
      ['statements', 'rhenopyrgidae', '--act', 'new'],
      lambda: tools.statements('rhenopyrgidae', act_kind='new')['rendered'],
      'named as new',
    ),
    (
      ['printed', 'edrioblastoidina'],
      lambda: tools.printed_forms('edrioblastoidina')['rendered'],
      'Edrioblastoidina',
    ),
    (
      ['synonymy', 'grayae_bather_1915', '--source', '2020_ewin_martin.m_isotalo_zamora'],
      lambda: tools.synonymy('grayae_bather_1915', source='2020_ewin_martin.m_isotalo_zamora')[0][
        'rendered'
      ],
      'Synonymy under Rhenopyrgus grayae in Ewin et al. 2020',
    ),
  ],
)
def test_subcommand_matches_library(capsys, argv, expected, shows):
  # The wiring: the subcommand prints what the library renders for the
  # same arguments. The literal: a rendering regression fails here too.
  code, out = run(capsys, *argv)
  assert code == 0
  assert out == expected()
  assert shows in out


def test_style_on_any_subcommand(capsys):
  _, after = run(capsys, 'history', 'rhenopyrgus', '--style', 'markdown')
  _, before = run(capsys, '--style', 'markdown', 'history', 'rhenopyrgus')
  assert after == before == tools.history('rhenopyrgus', style='markdown')['rendered']
  _, as_json = run(capsys, 'gap', '1983_holloway_jell', 'material', '--style', 'json')
  block = json.loads(as_json)
  assert block['type'] == 'statement' and 'rendered' not in block


def test_resolve_and_absence(capsys):
  code, out = run(capsys, 'resolve', 'Palæaster')
  assert code == 0 and out.splitlines()[0].startswith('palaeaster  Palaeaster (genus, primary)')
  code, out = run(capsys, 'resolve', 'Rhenoblastus')
  assert code == 0 and out == '(no record in the corpus carries this name)'
  code, out = run(capsys, 'contents', 'no_such_record', '-s', '1994_guensburg_sprinkle')
  assert code == 0 and out == '(nothing in the corpus)'
  code, out = run(capsys, 'coverage', '1898_bather')
  assert code == 0 and json.loads(out)['entered'] is False


H_J = '1983_holloway_jell'
TWO_FAMILIES = ['rhenopyrgidae', 'pyrgocystidae']


def test_contents_takes_records_sources_and_a_filter(capsys):
  # The branch is the default, and several records in one tree print it
  # once, cut to their branches.
  code, out = run(capsys, 'contents', *TWO_FAMILIES, '-s', H_J)
  [branch] = tools.contents(records=TWO_FAMILIES, sources=[H_J], filter='branch')
  assert code == 0 and out == branch['rendered']
  assert out.splitlines()[1:4] == [
    '  Class Edrioasteroidea',
    '    Order uncertain',
    '      Family Rhenopyrgidae fam. nov.',
  ]
  # Each filter by its word and by its letter.
  for word, letter in (('all', 'l'), ('branch', 'b'), ('ancestors', 'a'), ('descendants', 'd')):
    expected = '\n\n'.join(
      b['rendered'] for b in tools.contents(records=TWO_FAMILIES, sources=[H_J], filter=word)
    )
    assert run(capsys, 'contents', *TWO_FAMILIES, '-s', H_J, '--filter', word) == (0, expected)
    assert run(capsys, 'contents', *TWO_FAMILIES, '-s', H_J, '-f', letter) == (0, expected)


def test_contents_takes_a_lowest_rank(capsys):
  [block] = tools.contents(sources=[H_J], lowest='Family')
  for flag in ('-l', '--lowest'):
    assert run(capsys, 'contents', '-s', H_J, flag, 'family') == (0, block['rendered'])
  assert cli.main(['contents', '-s', H_J, '-l', 'Tribe']) == 2
  assert 'lowest must be one of' in capsys.readouterr().err


def test_contents_of_sources_alone_is_every_tree(capsys):
  # `-s` repeated or with several values, in year order whatever the order given.
  expected = '\n\n'.join(b['rendered'] for b in tools.contents(sources=['1961_dehm', H_J]))
  assert run(capsys, 'contents', '-s', H_J, '-s', '1961_dehm') == (0, expected)
  assert run(capsys, 'contents', '--sources', H_J, '1961_dehm') == (0, expected)
  assert expected.startswith('Dehm 1961\n') and '\n\nHolloway & Jell 1983' in expected


def test_contents_refuses_what_it_cannot_read(capsys):
  # The old form, a source as the first positional argument.
  assert cli.main(['contents', H_J, 'rhenopyrgidae']) == 2
  assert 'is a source; give it with --sources' in capsys.readouterr().err
  assert cli.main(['contents']) == 2
  assert 'needs a record or --sources' in capsys.readouterr().err
  assert cli.main(['contents', 'rhenopyrgidae', '-f', 'a', '--depth', '1']) == 2
  assert 'ancestors filter' in capsys.readouterr().err


def test_source_subcommand_and_citations(capsys):
  code, out = run(capsys, 'source', 'Holloway & Jell 1983')
  # The volume, part and pages follow, so the parts of a multi-part work
  # read apart on the line.
  assert code == 0 and out == (
    '1983_holloway_jell  Holloway & Jell 1983; entered; Holloway, Jell; '
    'vol. 57, part 5, pp. 1001–1016'
  )
  code, out = run(capsys, 'source', 'Klug et al. 2008')
  assert code == 0 and out == '(no source in the corpus is that paper)'
  assert cli.main(['gap', 'Lamarck 1816', 'material']) == 2
  assert '1816a_lamarck, 1816b_lamarck' in capsys.readouterr().err
  _, by_cite = run(capsys, 'gap', 'Dehm 1961', 'illustrations')
  _, by_key = run(capsys, 'gap', '1961_dehm', 'illustrations')
  assert by_cite == by_key


def test_plan_subcommand_unreadable_exits_2(capsys, tmp_path):
  assert cli.main(['plan', str(tmp_path / 'missing.yaml')]) == 2
  assert 'No such file' in capsys.readouterr().err
  path = tmp_path / 'plan.yaml'
  path.write_text('header: [unclosed\n')
  assert cli.main(['plan', str(path)]) == 2
  assert capsys.readouterr().err.startswith('plan: ')


def test_plan_subcommand(capsys, tmp_path):
  path = tmp_path / 'plan.yaml'
  path.write_text(
    'header: Rhenopyrgidae under Cyathocystidae\nblocks:\n'
    '- tool: placed_under\n  parameters: {record: rhenopyrgidae, parent: cyathocystidae}\n'
  )
  code, out = run(capsys, 'plan', str(path))
  assert code == 0 and out.startswith('Rhenopyrgidae under Cyathocystidae\n\n')
  assert 'first Guensburg & Sprinkle 1994' in out
  path.write_text('header: x\nblocks:\n- tool: bogus\n  parameters: {}\n')
  assert cli.main(['plan', str(path)]) == 2
  assert 'unknown tool bogus' in capsys.readouterr().err


def test_ambiguous_name_exits_2(capsys):
  assert cli.main(['history', 'casteri']) == 2
  err = capsys.readouterr().err
  assert 'casteri_sprinkle_1973' in err and 'name one by its key' in err
  assert cli.main(['history', 'Rhenopyrgus grayae']) == 0


@pytest.mark.parametrize(
  'argv',
  [
    ['gap', '1983_holloway_jell', 'no-such-kind'],
    ['statements', 'rhenopyrgidae', '--kind', 'specimen'],
    ['statements', 'rhenopyrgidae', '--act', 'novum'],
  ],
)
def test_bad_argument_exits_2(capsys, argv):
  with pytest.raises(SystemExit) as exc:
    cli.main(argv)
  assert exc.value.code == 2


def test_specimen_subcommand(capsys):
  code, out = run(capsys, 'specimen', 'UQF 5404')
  assert code == 0
  assert out == tools.specimen_history('UQF 5404')['rendered']
  assert out.splitlines()[0] == 'Specimen UQF 5404 (University of Queensland, fossil register)'
  assert '2021  Jell & Sprinkle  holotype of Peridionites navicula' in out
  code, out = run(capsys, 'specimen', 'PE-199')
  assert code == 0 and 'give the repository.' in out
  code, out = run(capsys, 'specimen', 'PE-199', '--repository', 'north-museum-fm')
  assert code == 0 and out.splitlines()[0].startswith('Specimen PE 199 (North Museum')
  code, out = run(capsys, 'specimen', 'F. 5404', '--repository', 'UQF')
  assert (
    code == 0
    and out.splitlines()[0] == 'Specimen UQF 5404 (University of Queensland, fossil register)'
  )
  assert '1941  Whitehouse' in out


def test_specimen_subcommand_by_source_and_label(capsys):
  # No `sameAs` is entered in the corpus, so a label finds the source's own entries.
  code, out = run(capsys, 'specimen', '--source', '1914c_bather', '--label', 'Z')
  assert code == 0
  assert out == 'No source in the corpus mentions the specimen "Z" of Bather 1914.'
  code, out = run(capsys, 'specimen', '--source', 'Bather 1914c', '--label', 'a')
  assert code == 0
  assert out == tools.specimen_history(source='1914c_bather', label='a')['rendered']
  assert out.splitlines()[0] == 'Specimen "a" of Bather 1914'
  assert '1914  Bather  holotype of ' in out


def test_specimen_subcommand_without_a_number_or_a_source_and_label_exits_2(capsys):
  assert cli.main(['specimen']) == 2
  assert 'a catalog number, or a source and a label' in capsys.readouterr().err
  assert cli.main(['specimen', '--source', '1914c_bather']) == 2
