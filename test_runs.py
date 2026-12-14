import tempfile
from pathlib import Path
from unittest.mock import patch
import os
import court

with tempfile.TemporaryDirectory() as work:
    old = os.getcwd()
    try:
        os.chdir(work)
        with patch.object(court.time, 'strftime', return_value='same-second'):
            for case in ('one', 'two'):
                Path('input.md').write_text(case)
                court.main(['init', '--case-file', 'input.md', '--jury', '3'])
        assert sorted(p.read_text().strip() for p in Path('.court').glob('*/case.md')) == ['one', 'two']
        court.main(['prompts', 'opening'])
        assert len(list(Path('.court').glob('*/briefs/*'))) == 2
    finally:
        os.chdir(old)
