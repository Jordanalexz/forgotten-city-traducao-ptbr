"""Write an uncompressed UE4 pak v11. Usage: mkpak.py out.pak <pakpath>=<localfile> ..."""
import sys, struct, hashlib, zlib

def fstr(s):
    e = s.encode('ascii') + b'\0'
    return struct.pack('<i', len(e)) + e

def fnv(path, seed):
    h = (0xcbf29ce484222325 + seed) & 0xFFFFFFFFFFFFFFFF
    for b in path.lower().encode('utf-16-le'):
        h ^= b; h = (h * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h

def build(out, files, mount='../../../'):
    seed = zlib.crc32(out.replace('\\', '/').split('/')[-1].lower().encode()) & 0xffffffff
    body = bytearray(); enc = bytearray(); offs = {}
    for path, data in files:
        off = len(body); sha = hashlib.sha1(data).digest()
        body += struct.pack('<qqqI', 0, len(data), len(data), 0) + sha + b'\0' + struct.pack('<I', 0)
        body += data
        assert off < 2**32 and len(data) < 2**32
        offs[path] = len(enc)
        enc += struct.pack('<III', (1 << 31) | (1 << 30) | (1 << 29), off, len(data))
    # directory index incl. all parents
    dirs = {'/': {}}
    for path, _ in files:
        parts = path.split('/'); d = ''
        for p in parts[:-1]:
            d += p + '/'; dirs.setdefault(d, {})
        dirs['/'.join(parts[:-1]) + '/' if len(parts) > 1 else '/'][parts[-1]] = offs[path]
    di = bytearray(struct.pack('<i', len(dirs)))
    for dn, fl in dirs.items():
        di += fstr(dn) + struct.pack('<i', len(fl))
        for fn, eo in fl.items(): di += fstr(fn) + struct.pack('<i', eo)
    phi = bytearray(struct.pack('<i', len(files)))
    for path, _ in files: phi += struct.pack('<Qi', fnv(path, seed), offs[path])
    phi += struct.pack('<i', 0)  # pruned directory index
    ioff = len(body)
    def mkindex(pho, dio):
        x = bytearray(fstr(mount) + struct.pack('<iQ', len(files), seed))
        x += struct.pack('<Iqq', 1, pho, len(phi)) + hashlib.sha1(phi).digest()
        x += struct.pack('<Iqq', 1, dio, len(di)) + hashlib.sha1(di).digest()
        x += struct.pack('<i', len(enc)) + enc + struct.pack('<i', 0)
        return x
    isz = len(mkindex(0, 0))
    idx = mkindex(ioff + isz, ioff + isz + len(phi))
    outb = body + idx + phi + di
    outb += b'\0' * 16 + b'\0' + struct.pack('<IiQQ', 0x5A6F12E1, 11, ioff, len(idx)) + hashlib.sha1(idx).digest() + b'\0' * 160
    open(out, 'wb').write(outb)

if __name__ == '__main__':
    fl = [(a.split('=', 1)[0], open(a.split('=', 1)[1], 'rb').read()) for a in sys.argv[2:]]
    build(sys.argv[1], fl)
