"""Checklist ELF para ports do Trimui Smart Pro (Python puro, sem WSL/readelf).

Uso:  python -I tsp_elfinfo.py <pasta> [<pasta> ...]
Mostra, para cada ELF: tipo, arquitetura, interpretador, DT_NEEDED, SONAME,
RPATH/RUNPATH, GLIBC maxima exigida e outras versoes (VERNEED).
Marca [!] quando a arquitetura nao e aarch64 ou a GLIBC exigida passa de 2.28.
"""
import os
import re
import struct
import sys

MAX_GLIBC = (2, 28)


def parse(path):
    with open(path, 'rb') as f:
        d = f.read()
    if d[:4] != b'\x7fELF' or d[4] != 2 or d[5] != 1:
        return None  # nao e ELF64 little-endian
    e_type, e_machine = struct.unpack_from('<HH', d, 16)
    e_phoff = struct.unpack_from('<Q', d, 32)[0]
    e_phentsize, e_phnum = struct.unpack_from('<HH', d, 54)
    phs = []
    for i in range(e_phnum):
        p_type, _flags, off, vaddr, _pa, filesz = struct.unpack_from('<IIQQQQ', d, e_phoff + i * e_phentsize)
        phs.append((p_type, off, vaddr, filesz))

    def v2o(v):
        for t, off, va, fs in phs:
            if t == 1 and va <= v < va + fs:
                return off + (v - va)
        return None

    info = {
        'type': {2: 'EXEC', 3: 'DYN'}.get(e_type, e_type),
        'machine': {183: 'aarch64', 62: 'x86_64', 40: 'arm', 3: 'x86'}.get(e_machine, e_machine),
        'interp': next((d[o:o + s].rstrip(b'\0').decode() for t, o, _, s in phs if t == 3), None),
        'needed': [], 'soname': None, 'rpath': [], 'max_glibc': None, 'other_versions': [],
    }
    dyn = [(o, s) for t, o, _, s in phs if t == 2]
    if not dyn:
        return info
    off, size = dyn[0]
    tags = {}
    for i in range(size // 16):
        tag, val = struct.unpack_from('<qQ', d, off + i * 16)
        if tag == 0:
            break
        tags.setdefault(tag, []).append(val)
    stro = v2o(tags[5][0])

    def s(o):
        return d[stro + o:d.index(b'\0', stro + o)].decode(errors='replace')

    info['needed'] = [s(v) for v in tags.get(1, [])]
    info['soname'] = s(tags[14][0]) if 14 in tags else None
    info['rpath'] = [s(v) for v in tags.get(15, []) + tags.get(29, [])]
    versions = set()
    if 0x6ffffffe in tags:
        vo = v2o(tags[0x6ffffffe][0])
        for _ in range(tags[0x6fffffff][0]):
            _ver, cnt, _file, aux, nxt = struct.unpack_from('<HHIII', d, vo)
            ao = vo + aux
            for _ in range(cnt):
                _h, _fl, _o, name, anext = struct.unpack_from('<IHHII', d, ao)
                versions.add(s(name))
                if not anext:
                    break
                ao += anext
            if not nxt:
                break
            vo += nxt
    glibc = sorted((tuple(int(n) for n in re.findall(r'\d+', v)), v) for v in versions if v.startswith('GLIBC_'))
    info['max_glibc'] = glibc[-1][1] if glibc else None
    info['_max_glibc_t'] = glibc[-1][0] if glibc else None
    info['other_versions'] = sorted(v for v in versions if not v.startswith('GLIBC_'))
    return info


def main():
    for root in sys.argv[1:] or ['.']:
        for dp, _dn, fn in os.walk(root):
            for f in sorted(fn):
                p = os.path.join(dp, f)
                try:
                    i = parse(p)
                except Exception as ex:  # arquivo truncado etc.
                    print(f'[ERR] {p}: {ex}')
                    continue
                if not i:
                    continue
                gt = i.pop('_max_glibc_t', None)
                bad = i['machine'] != 'aarch64' or (gt and gt > MAX_GLIBC)
                print(('[!] ' if bad else '    ') + os.path.relpath(p, root), i)


if __name__ == '__main__':
    main()
