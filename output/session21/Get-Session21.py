"""Download the approved Session 21 table kit beside this file. Python 3.8+, no installs."""
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
from urllib.parse import quote
from time import sleep
from tempfile import NamedTemporaryFile
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZipInfo
import json
from shutil import copyfileobj


revision = '9c22e3134b3d805235a4c9eff461a83e61150541'
root = 'https://raw.githubusercontent.com/sstudham/dnd-campain/' + revision + '/output/session21/'
base = Path(__file__).resolve().parent / ('Session-21-' + revision[:7])
base.mkdir(exist_ok=True)
def digest(path):
    h = sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()

def recover(dest, expected, build):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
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


def download(pair):
    name, expected = pair
    def write(path):
        for attempt in range(3):
            try:
                with urlopen(root + quote(name), timeout=90) as src, path.open('wb') as dst:
                    copyfileobj(src, dst)
                if digest(path) == expected:
                    return
                raise IOError('Incomplete transfer of ' + name)
            except OSError:
                if attempt == 2:
                    raise
                sleep(2**attempt)
    recover(base / name, expected, write)
    print('Checked', name, flush=True)

download(('manifest.json', '1efbe32d8b2896f05b90ee772bd6dfd8db644ab9af65d69f74409f98638ed3ca'))
index = json.loads((base / 'manifest.json').read_text(encoding='utf-8'))
required = {n: info['sha256'] for n, info in index['files'].items()
            if n != 'Show/01-Previously.mp4'}
required.update(index['parts'])
with ThreadPoolExecutor(4) as pool:
    list(pool.map(download, required.items()))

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
print('Verified all 46 files and the original kit. Open', base / 'Show/Start.html')
