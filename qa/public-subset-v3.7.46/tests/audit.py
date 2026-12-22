#!/usr/bin/env python3
"""Verify approved files only; never load the rest of the private checkout."""
import collections, hashlib, json, os, pathlib, re, shutil, sys, xml.etree.ElementTree as ET
base=pathlib.Path(__file__).resolve().parents[1]
src=pathlib.Path(sys.argv[1]).resolve(); stage=pathlib.Path(sys.argv[2]).resolve()
expected_manifest=json.loads((base/'source-manifest.json').read_text())
entries=expected_manifest['files']
actual=json.loads((src/'MANIFEST-PUBLIC-SOURCE.json').read_text())
as_entries=lambda v: {(e['path'],e['sha256'],e['bytes']) for e in v}
assert actual['release']==expected_manifest['version'] and actual['approved_original_count']==128
assert len(actual['files'])==128 and as_entries(actual['files'])==as_entries(entries)
notices=expected_manifest['required_license_notices']
assert as_entries(actual['required_license_notices'])==as_entries(notices)
for e in notices:
    p=src/e['path']
    assert p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(src)
    blob=p.read_bytes()
    assert len(blob)==e['bytes'] and hashlib.sha256(blob).hexdigest()==e['sha256']
all_paths={str(p.relative_to(src)) for p in src.rglob('*') if p.is_file() or p.is_symlink()}
assert all_paths=={e['path'] for e in entries+notices}|{'README.md','MANIFEST-PUBLIC-SOURCE.json'}
print('PASS exact release inventory 131 files, manifest cross-check, required attribution SHA')

assert len(entries)==128
names={x['path'] for x in entries}
assert len(names)==128 and len({n.casefold() for n in names})==128
assert not stage.exists()
stage.mkdir(parents=True)
for f in entries:
    path=pathlib.PurePosixPath(f['path'])
    assert not path.is_absolute() and '..' not in path.parts
    origin=src/path
    assert origin.is_file() and not origin.is_symlink() and origin.resolve().is_relative_to(src), path
    blob=origin.read_bytes()
    assert len(blob)==f['bytes'] and hashlib.sha256(blob).hexdigest()==f['sha256'], path
    target=stage/path
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(blob)
assert len(list(p for p in stage.rglob('*') if p.is_file()))==128
print('PASS approved SHA-256 files: 128/128')
missing=set(); refs=0; found=0; svg=0; css=0; manifests=0
for name in sorted(names):
    p=stage/name
    if p.suffix=='.svg':
        s=p.read_text()
        assert not re.search(r'<!DOCTYPE|<!ENTITY',s,re.I), name
        tree=ET.fromstring(s)
        assert tree.tag.endswith('svg')
        for elem in tree.iter():
            assert elem.tag.rsplit('}',1)[-1].lower() not in ('script','foreignobject'), name
            for key,val in elem.attrib.items():
                key=key.rsplit('}',1)[-1].lower()
                assert not key.startswith('on'), name
                if key=='href': assert val.startswith('#'), name
        svg+=1
    elif p.suffix=='.css':
        css+=1; s=p.read_text()
        for u in re.findall(r'url\([\s\"\']*([^\s\)\"\']+)',s):
            if u.startswith(('data:','#')): continue
            assert not re.match(r'^([a-z][a-z0-9+.-]*:|//)',u,re.I),name
            u=u.split('?')[0].split('#')[0]
            target=os.path.normpath((pathlib.Path(name).parent/u) if not u.startswith('/') else u[1:])
            assert not target.startswith('../')
            refs+=1
            if target in names: found+=1
            else: missing.add(target)
    elif p.suffix=='.webmanifest':
        assert isinstance(json.loads(p.read_text()),dict)
        manifests+=1
expected=set((base/'known-css-omissions.txt').read_text().splitlines())
assert missing==expected, (missing-expected,expected-missing)
print(f'PASS SVG parse/safety {svg}/{svg}; webmanifest JSON {manifests}/{manifests}')
print(f'PASS CSS refs inventory: {css} CSS files, {found}/{refs} resolved, {len(missing)} documented omitted targets; 0 external literal URLs')
