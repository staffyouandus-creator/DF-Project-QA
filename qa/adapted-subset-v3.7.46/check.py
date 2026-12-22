#!/usr/bin/env python3
"""Public adapted files: integrity + offline static checks. No original source required."""
import hashlib, json, pathlib, re, struct, sys, urllib.parse, xml.etree.ElementTree as ET
root=pathlib.Path(sys.argv[1]).resolve()
manifest=json.loads(pathlib.Path(sys.argv[2]).read_text())
entries=manifest['files']
names={e['path'] for e in entries}
assert len(names)==len(entries)==len({n.casefold() for n in names})
actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() or p.is_symlink()}
expected_paths=names|{'README.md','MANIFEST-PUBLIC-ADAPTED.json'}
assert actual==expected_paths,(sorted(actual-expected_paths),sorted(expected_paths-actual))
actual_manifest=json.loads((root/'MANIFEST-PUBLIC-ADAPTED.json').read_text())
assert actual_manifest['version']==manifest['version'] and actual_manifest['scope']==manifest['scope']
assert actual_manifest['files']==manifest['files']
assert hashlib.sha256((root/'README.md').read_bytes()).hexdigest()==manifest['readme_sha256']
assert not (root/'README.md').is_symlink() and not (root/'MANIFEST-PUBLIC-ADAPTED.json').is_symlink()

def allowed_host(host):
    host=(host or '').lower()
    return host in {'localhost','127.0.0.1','::1','www.w3.org','w3.org','json-schema.org'} or host.endswith(('.invalid','.test','.example'))
url_rx=re.compile(r'(?:(?:https?|wss?|ftp):)?//(?:[A-Za-z0-9._~!$&\x27()*+,;=:%-]+@)?(?:\[[0-9A-Fa-f:]+\]|[A-Za-z0-9][A-Za-z0-9.-]*\.[A-Za-z0-9.-]+|localhost)(?=[\s/:?#"\x27<>),;]|$)',re.I)
secret_patterns=[
r'-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----',
r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
r'\bgh[pousr]_[A-Za-z0-9]{20,}\b',
r'\bgithub_pat_[A-Za-z0-9_]{20,}',
r'\b(?:GTM-[A-Z0-9]{4,}|G-[A-Z0-9]{6,}|UA-\d{4,}-\d+|ca-pub-\d{8,})\b',
r'\b(?:sk_live_|rk_live_|sk-proj-)[A-Za-z0-9_-]{12,}',
r'\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b',
]
counts={'svg':0,'json':0,'text':0,'png':0,'jpg':0}
for e in entries:
    path=pathlib.PurePosixPath(e['path'])
    assert not path.is_absolute() and '..' not in path.parts
    assert path.parts[0] in ('php','js','visual','infrastructure')
    # No generated/private data or dependency trees.
    assert not any(part.lower() in {'.git','node_modules','vendor','cache','runtime','logs','secrets'} for part in path.parts)
    p=root/path
    assert p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(root),str(path)
    blob=p.read_bytes()
    assert len(blob)==e['bytes'] and hashlib.sha256(blob).hexdigest()==e['sha256'],str(path)
    ext=p.suffix.lower()
    if ext=='.png':
        assert blob.startswith(b'\x89PNG\r\n\x1a\n') and blob[12:16]==b'IHDR' and blob[-8:-4]==b'IEND'
        # Check no embedded textual/exif chunks; visual assets must be neutral and metadata-free.
        pos=8
        while pos+12<=len(blob):
            length=struct.unpack('>I',blob[pos:pos+4])[0];tag=blob[pos+4:pos+8]
            assert pos+12+length<=len(blob)
            assert tag not in (b'tEXt',b'zTXt',b'iTXt',b'eXIf'),str(path)
            pos+=12+length
        assert pos==len(blob)
        counts['png']+=1;continue
    if ext in ('.jpg','.jpeg'):
        assert blob[:2]==b'\xff\xd8' and blob[-2:]==b'\xff\xd9'
        assert b'Exif\x00' not in blob and b'http://ns.adobe.com/xap' not in blob
        counts['jpg']+=1;continue
    text=blob.decode('utf-8')
    counts['text']+=1
    assert not any(re.search(pat,text,re.I) for pat in secret_patterns),f'Secret/operational pattern in {path}'
    for match in url_rx.finditer(text):
        value=match.group(0); host=urllib.parse.urlsplit(value if '://' in value else 'https:'+value).hostname
        assert allowed_host(host),f'Unapproved URL host in {path}: {host}'
    if ext=='.json':
        json.loads(text);counts['json']+=1
    if ext=='.svg':
        assert not re.search(r'<!DOCTYPE|<!ENTITY',text,re.I)
        tree=ET.fromstring(text);assert tree.tag.endswith('svg')
        for elem in tree.iter():
            assert elem.tag.rsplit('}',1)[-1].lower() not in ('script','foreignobject')
            for key,val in elem.attrib.items():
                key=key.rsplit('}',1)[-1].lower();assert not key.startswith('on')
                if key=='href':assert val.startswith('#')
        counts['svg']+=1
print(f'PASS adapted exact inventory/hash: {len(entries)}/{len(entries)}')
print('PASS static format and URL/secret pattern checks: '+json.dumps(counts,sort_keys=True))
