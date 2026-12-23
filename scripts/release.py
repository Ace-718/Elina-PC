#!/usr/bin/env python3
"""Stamp a new build version into index.html + version.json and rebuild the GitHub package zip."""
import json
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZIP_FILES = ['index.html', 'manifest.json', 'app-icon.jpg', 'icon-192.jpg', 'icon-512.jpg', 'download.html']


def main(version=None):
    version = version or datetime.now(timezone.utc).strftime('%Y%m%d-%H%M')
    index = ROOT / 'index.html'
    html = index.read_text()
    html, n = re.subn(r'(<meta name="elina-build" content=")[^"]*(")', rf'\g<1>{version}\g<2>', html, count=1)
    if n != 1:
        raise SystemExit('elina-build meta not found in index.html')
    index.write_text(html)
    (ROOT / 'version.json').write_text(json.dumps({'v': version}, separators=(',', ':')) + '\n')
    with zipfile.ZipFile(ROOT / 'Elina-PC-GitHub-Package.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for name in ZIP_FILES:
            z.write(ROOT / name, name)
    print('released', version)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
