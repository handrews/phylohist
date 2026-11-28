import copy
import logging
import os
import sys

import coloredlog


class ColorHandler(coloredlog.ConsoleHandler):
  """Avoid confusing pytest's caplog comparisons with color control chars
  by coloring a copy for the terminal."""

  def emit(self, record):
    super().emit(copy.copy(record))


_phylohist_logger = logging.getLogger(__name__)
_log_formatter = logging.Formatter(
  '%(asctime)s %(filename)s:%(lineno)d [%(levelname)s] %(message)s',
)
_log_handler = (
  ColorHandler(stream=sys.stderr)
  if sys.stderr.isatty() or os.getenv('PHYLOHIST_COLOR') == '1'
  else logging.StreamHandler()
)
_log_handler.setFormatter(_log_formatter)
_phylohist_logger.addHandler(_log_handler)
_phylohist_logger.setLevel(logging.INFO)

logger = _phylohist_logger
