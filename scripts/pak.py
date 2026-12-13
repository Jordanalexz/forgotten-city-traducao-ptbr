"""Minimal UE4 pak v11 reader (uncompressed/zlib, unencrypted)."""
import struct, sys, zlib, os

class R:
    def __init__(s, b): s.b, s.p = b, 0
    def u(s, f):
        v = struct.unpack_from(f, s.b, s.p); s.p += struct.calcsize(f); return v[0]
    def raw(s, n):
        v = s.b[s.p:s.p+n]; s.p += n; return v
    def fstr(s):
        n = s.u('<i')
        if n == 0: return ''
        if n < 0:
            d = s.raw(-n*2); return d.decode('utf-16-le')[:-1]
        return s.raw(n).decode('latin-1')[:-1]

class Pak:
    def __init__(s, path):
        s.path = path
        s.f = open(path, 'rb')
        sz = os.path.getsize(path)
        s.f.seek(sz - 221)
        ft = s.f.read(221)
        magic, ver, ioff, isz = struct.unpack_from('<IiQQ', ft, 17)
        assert magic == 0x5A6F12E1 and ver == 11, (hex(magic), ver)
        s.comp = [ft[61+i*32:61+(i+1)*32].split(b'\0')[0].decode() for i in range(5)]
        s.f.seek(ioff); r = R(s.f.read(isz))
        s.mount = r.fstr()
        n = r.u('<i'); seed = r.u('<Q')
        if r.u('<I'): r.u('<q'); r.u('<q'); r.raw(20)
        assert r.u('<I'); doff = r.u('<q'); dsz = r.u('<q'); r.raw(20)
        es = r.u('<i'); s.enc = r.raw(es)
        s.f.seek(doff); d = R(s.f.read(dsz))
        s.files = {}
        for _ in range(d.u('<i')):
            dn = d.fstr()
            for _ in range(d.u('<i')):
                fn = d.fstr(); eo = d.u('<i')
                s.files[(s.mount + dn + fn).replace('../../../', '')] = eo

    def entry(s, eo):
        r = R(s.enc); r.p = eo
        bits = r.u('<I')
        bs = (bits & 0x3f) << 11
        if (bits & 0x3f) == 0x3f: bs = r.u('<I')
        nblk = (bits >> 6) & 0xffff
        encr = (bits >> 22) & 1
        cm = (bits >> 23) & 0x3f
        off = r.u('<I') if bits & (1 << 31) else r.u('<Q')
        usz = r.u('<I') if bits & (1 << 30) else r.u('<Q')
        csz = usz
        if cm: csz = r.u('<I') if bits & (1 << 29) else r.u('<Q')
        hdr = 53 + ((4 + 16 * nblk) if cm else 0)
        blocks = []
        if cm and nblk:
            if nblk == 1 and not encr: blocks = [csz]
            else: blocks = [r.u('<I') for _ in range(nblk)]
        return dict(off=off, usz=usz, csz=csz, cm=cm, enc=encr, hdr=hdr, blocks=blocks)

    def read(s, name):
        e = s.entry(s.files[name]); assert not e['enc']
        s.f.seek(e['off'] + e['hdr'])
        if not e['cm']: return s.f.read(e['usz'])
        out = b''
        meth = s.comp[e['cm'] - 1]
        for b in e['blocks']:
            data = s.f.read(b)
            assert meth.lower() == 'zlib', meth
            out += zlib.decompress(data)
        return out

if __name__ == '__main__':
    p = Pak(sys.argv[1])
    print('mount', p.mount, 'comp', p.comp, 'files', len(p.files), file=sys.stderr)
    for k in sorted(p.files): print(k)
