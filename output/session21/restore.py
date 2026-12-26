"""Recover the exact Session 21 table kit using only Python 3.8+."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZipInfo
import json
from shutil import copyfileobj

base = Path(__file__).resolve().parent
index = json.loads((base / 'manifest.json').read_text(encoding='utf-8'))
def digest(path):
    h = sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()

def recover(dest, expected, build):
    if not dest.exists():
        from tempfile import NamedTemporaryFile
        with NamedTemporaryFile(dir=dest.parent, delete=False) as f:
            tmp = Path(f.name)
        try:
            build(tmp)
            if digest(tmp) != expected:
                raise ValueError('Integrity check failed for ' + dest.name)
            if dest.exists():
                raise FileExistsError(dest)
            tmp.rename(dest)
        finally:
            if tmp.exists():
                tmp.unlink()
    if digest(dest) != expected:
        raise ValueError('Preserving different local file: ' + str(dest))

def join(tmp):
    with tmp.open('wb') as target:
        for part in index['parts']:
            src = base / part
            if digest(src) != index['parts'][part]:
                raise ValueError('Check ' + part)
            with src.open('rb') as data:
                copyfileobj(data, target)

def pack(tmp):
    with ZipFile(tmp, 'w') as z:
        for name, entry in index['files'].items():
            item = ZipInfo(name, tuple(entry['time']))
            item.create_system = entry['system']
            item.external_attr = entry['attributes']
            with (base / name).open('rb') as source, z.open(item, 'w') as target:
                copyfileobj(source, target)

recap = 'Show/01-Previously.mp4'
recover(base / recap, index['files'][recap]['sha256'], join)
for name, entry in index['files'].items():
    if digest(base / name) != entry['sha256']:
        raise ValueError('Check ' + name)
recover(base / 'Session21-Table-Kit.zip', index['zip_sha256'], pack)
print('Verified all 46 files and the original kit. Open Show/Start.html.')
