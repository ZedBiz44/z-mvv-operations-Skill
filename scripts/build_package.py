"""Build only the declared, committed runtime files; preserve prior builds."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
name = 'z-mvv-operations'
commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
entries = [x.strip() for x in (root/'package-resources.txt').read_text().splitlines() if x.strip()]
if len(entries) != len(set(entries)) or 'SKILL.md' not in entries:
    raise SystemExit('Runtime manifest must contain unique entries including SKILL.md')
files = {}
for entry in entries:
    path = root/entry
    if Path(entry).is_absolute() or '..' in Path(entry).parts or path.is_symlink() or not path.is_file():
        raise SystemExit('Unsafe or missing runtime path: '+entry)
    if not path.resolve().is_relative_to(root):
        raise SystemExit('Runtime path escapes repository')
    committed = subprocess.check_output(['git', 'show', commit+':'+entry], cwd=root)
    if path.read_bytes() != committed:
        raise SystemExit('Runtime input differs from source commit: '+entry)
    files[entry] = committed
dist = root/'dist'
dist.mkdir(exist_ok=True)
target = dist/name
if target.exists():
    raise SystemExit('Package already exists; preserve it and build in a fresh checkout')
target.mkdir()
for entry, data in files.items():
    path=target/entry
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes(data)
manifest={'source_commit':commit,'files':{k:hashlib.sha256(v).hexdigest() for k,v in files.items()}}
(dist/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(manifest,indent=2))
