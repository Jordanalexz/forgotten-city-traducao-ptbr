"""UE4 .locres reader/writer (versions 2 and 3)."""
import struct, sys, json

MAGIC = bytes.fromhex('0E147475674A03FC4A15909DC3377F1B')

def rd_str(b, p):
    n = struct.unpack_from('<i', b, p)[0]; p += 4
    if n == 0: return '', p
    if n < 0:
        s = b[p:p - 2 * n].decode('utf-16-le')[:-1]; return s, p - 2 * n
    return b[p:p + n].decode('latin-1')[:-1], p + n

def wr_str(s):
    if s == '': return struct.pack('<i', 0)
    try:
        e = s.encode('ascii'); return struct.pack('<i', len(e) + 1) + e + b'\0'
    except UnicodeEncodeError:
        e = s.encode('utf-16-le'); return struct.pack('<i', -(len(e) // 2 + 1)) + e + b'\0\0'

def read(path):
    b = open(path, 'rb').read()
    assert b[:16] == MAGIC
    ver = b[16]; assert ver in (2, 3), ver
    soff = struct.unpack_from('<q', b, 17)[0]
    p = 25
    # string table
    q = soff; n = struct.unpack_from('<i', b, q)[0]; q += 4
    strings = []
    for _ in range(n):
        s, q = rd_str(b, q); q += 4  # refcount
        strings.append(s)
    p += 4  # entries count
    nns = struct.unpack_from('<I', b, p)[0]; p += 4
    ns = []
    for _ in range(nns):
        nh = struct.unpack_from('<I', b, p)[0]; p += 4
        nname, p = rd_str(b, p)
        nk = struct.unpack_from('<I', b, p)[0]; p += 4
        keys = []
        for _ in range(nk):
            kh = struct.unpack_from('<I', b, p)[0]; p += 4
            k, p = rd_str(b, p)
            sh, si = struct.unpack_from('<Ii', b, p); p += 8
            keys.append([kh, k, sh, si])
        ns.append([nh, nname, keys])
    return dict(ver=ver, ns=ns, strings=strings)

def write(path, d, strings=None):
    """Rewrite with new string table; strings deduplicated with refcounts."""
    strings = strings if strings is not None else d['strings']
    # each key gets its (possibly new) string; rebuild dedup table
    table, idx, refc = [], {}, []
    ns_out = []
    for nh, nname, keys in d['ns']:
        ko = []
        for kh, k, sh, si in keys:
            s = strings[si]
            if s not in idx:
                idx[s] = len(table); table.append(s); refc.append(0)
            refc[idx[s]] += 1
            ko.append((kh, k, sh, idx[s]))
        ns_out.append((nh, nname, ko))
    body = bytearray()
    body += struct.pack('<I', sum(len(k) for _, _, k in ns_out))
    body += struct.pack('<I', len(ns_out))
    for nh, nname, ko in ns_out:
        body += struct.pack('<I', nh) + wr_str(nname) + struct.pack('<I', len(ko))
        for kh, k, sh, si in ko:
            body += struct.pack('<I', kh) + wr_str(k) + struct.pack('<Ii', sh, si)
    head = MAGIC + bytes([d['ver']])
    soff = len(head) + 8 + len(body)
    out = bytearray(head + struct.pack('<q', soff) + body)
    out += struct.pack('<i', len(table))
    for s, r in zip(table, refc):
        out += wr_str(s) + struct.pack('<i', r)
    open(path, 'wb').write(out)

if __name__ == '__main__':
    d = read(sys.argv[1])
    nk = sum(len(k) for _, _, k in d['ns'])
    print('ver', d['ver'], 'namespaces', len(d['ns']), 'keys', nk, 'unique strings', len(d['strings']),
          'chars', sum(len(s) for s in d['strings']), 'words', sum(len(s.split()) for s in d['strings']))
