"""Build EmDav Capcom ZN-1 images from user-supplied ZIPs and loose files."""
import argparse, hashlib, pathlib, zipfile, zlib
P = pathlib.Path
# Region, banks in socket order, audio CPU, samples, game key
sets = {
    'sfexu': 'de02bd29 eab781fe 999de60c 76117b0a a36bbec5 62c424cc 83791a8b 1908475c 95c1e2e0 f5afff0d e0dc24ae',
    'sfexp': '4617adc2 ac7dcc5e 1d504758 0f585f30 65eabc61 15f8b71e c1ecf652 1908475c 95c1e2e0 f5afff0d e0dc24ae',
    'starglad': '121fb234 8ad72c4f 95d8ed61 c06752db 381f9ded bd894812 ff80c18a b854df92 a2562fbb 0bfb17aa 27970400',
    'ts2': '7a3b535f 7f4228e2 67be6797 db73e2b8 01a48431 83f408de ad90679a 2f45c461 d7a505e0 40b0b697',
    'glpracr': 'f3ab9c85 78053700 d73b392b acaefe3a ae930900'
}
platform = dict(sfexu='zn1sfex', sfexp='zn1sfexp', starglad='zn1star', ts2='zn1ts2', glpracr='zn1gall')
expected = {'sfexu': '861554492e127fc2baa7a3f8d576766757e96cf45c5491e4d56d4fe45d5f9de1', 'sfexp': 'b7ebe62fa167b19fbdb9d2ab532178cab6408ff0899bdfdad5510fffcc2282fd', 'starglad': '091002dc8e11b09932610a08b78fa4adfdbfeae988daab49d5e14be61a3aff9b', 'ts2': '7f5d0f24615b48e51ddeeb5bc1809ad3cc4e8168ccb57bc7911dc4bc90b03da7', 'glpracr': '8a2fb02ad6efff6c290636427a95c93a3f266209235ee2eb9b6bc49f6b93bd8b'}
def build(game, paths):
    codes = sets[game].split()
    sizes = [524288] + [4194304]*6 + [131072]*2 + [4194304,8]
    if game == 'ts2':
        sizes = [524288,4194304]+[2097152]*5+[131072,4194304,8]
    if game == 'glpracr':
        sizes = [524288]+[4194304]*3+[8]
    need = dict(zip(codes,sizes))
    need.update({'50033af6':524288,'bb7ba033':8,'d6cf5ef5':24576})
    found = {}
    def accept(b):
        key = '%08x' % zlib.crc32(b)
        if need.get(key)==len(b):
            found[key]=b
    for p in paths:
        if zipfile.is_zipfile(p):
            with zipfile.ZipFile(p) as archive:
                for f in archive.infolist():
                    if need.get('%08x'%f.CRC)==f.file_size:
                        accept(archive.read(f))
        elif p.stat().st_size in need.values():
            accept(p.read_bytes())
    missing = [c for c in need if c not in found]
    if missing:
        raise ValueError('Missing or incorrect CRC32: '+', '.join(missing))
    parts = [found[c] for c in codes]
    bank = b''.join(parts[1:4 if game=='glpracr' else 7]).ljust(0x1800000,b'\0')
    cpu = b''.join(parts[7:-2]).ljust(0x40000,b'\xff')
    samples = bytes(0x400000) if game=='glpracr' else parts[-2]
    image = b''.join([found['50033af6'],parts[0],bank,cpu,samples,
                      found['d6cf5ef5'][:8192],found['bb7ba033'],parts[-1]])
    if len(image)!=30679056 or hashlib.sha256(image).hexdigest()!=expected[game]:
        raise ValueError('Packed image does not match tested revision')
    return image

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('game',choices=sets)
    parser.add_argument('files',type=P,nargs='+')
    parser.add_argument('--root',type=P,help='Extracted release or card root. Writes both menu copies.')
    args=parser.parse_args()
    try:
        image=build(args.game,args.files)
        name=args.game+'.rom'
        targets=[P(name)] if not args.root else [
            args.root/'Assets'/pid/'common'/name for pid in (platform[args.game],'capzn1')]
        for p in targets:
            if p.exists() and p.read_bytes()!=image:
                raise ValueError('Different file already exists: '+str(p))
        for p in targets:
            if not p.exists():
                p.parent.mkdir(parents=True,exist_ok=True)
                with p.open('xb') as out:
                    out.write(image)
            if p.read_bytes()!=image:
                raise ValueError('Readback failed: '+str(p))
            print('Verified',p)
    except (ValueError,OSError,zipfile.BadZipFile) as exc:
        parser.error(str(exc))
if __name__=='__main__':
    main()
