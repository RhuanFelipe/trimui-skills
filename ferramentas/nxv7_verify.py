"""Verificacao de integridade de ports NextOS V7 no layout do Trimui Smart Pro.

Uso:  python -I nxv7_verify.py <pasta Data/ports> [<id_port>]
Sem <id_port>, verifica toda subpasta que tenha nxrun.plan.

Confere:
- .nxrelease/MANIFEST.sha256 e COMPOSITION-V7.lock.json (entradas na raiz do pacote
  original, como "<Nome do Jogo>.sh", sao procuradas dentro de <id_port>/, onde o
  launcher interno fica no layout TSP);
- hashes do nxrun.plan (application-sha256, prepare-tool, prepare-screen, splash);
- entradas fixadas nos recibos .nxrelease/prepared/*.json (existencia e tamanho).
Codigo de saida 0 = nenhum problema.
"""
import hashlib
import json
import os
import sys


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def verify(ports_dir, pid):
    port = os.path.join(ports_dir, pid)
    problems = 0

    def mapp(rel):
        # pacote original: "<Jogo>.sh" + "<id>/..."; layout TSP: tudo dentro de <id>/
        return os.path.join(ports_dir, pid, rel) if '/' not in rel else os.path.join(ports_dir, rel)

    def check(label, rel, expected):
        nonlocal problems
        p = mapp(rel)
        if not os.path.isfile(p):
            print(f'  {label} MISSING  {rel}')
            problems += 1
        elif expected and sha(p) != expected:
            print(f'  {label} MISMATCH {rel}')
            problems += 1

    man = os.path.join(port, '.nxrelease', 'MANIFEST.sha256')
    if os.path.isfile(man):
        n = 0
        for line in open(man, encoding='utf-8'):
            if line.strip():
                h, rel = line.rstrip('\n').split('  ', 1)
                check('manifest', rel, h)
                n += 1
        print(f'  MANIFEST.sha256: {n} arquivos')
    lock_p = os.path.join(port, 'COMPOSITION-V7.lock.json')
    if os.path.isfile(lock_p):
        lock = json.load(open(lock_p, encoding='utf-8'))
        for rel, meta in lock.get('files', {}).items():
            check('lock', rel, meta.get('sha256'))
        print(f'  COMPOSITION lock: {len(lock.get("files", {}))} arquivos')

    for line in open(os.path.join(port, 'nxrun.plan'), encoding='utf-8').read().splitlines():
        k, _, v = line.partition('=')
        if k == 'application':
            app = v
        elif k == 'application-sha256':
            ok = sha(os.path.join(port, app)) == v
            print(f'  plan application {app}: {"OK" if ok else "MISMATCH"}')
            problems += not ok
        elif k in ('prepare-tool', 'prepare-screen', 'splash'):
            h, p = v.split(':', 1)
            ok = os.path.isfile(os.path.join(port, p)) and sha(os.path.join(port, p)) == h
            print(f'  plan {k} {p}: {"OK" if ok else "MISMATCH/MISSING"}')
            problems += not ok

    prep = os.path.join(port, '.nxrelease', 'prepared')
    if os.path.isdir(prep):
        for f in sorted(os.listdir(prep)):
            try:
                r = json.load(open(os.path.join(prep, f), encoding='utf-8'))
            except Exception:
                continue
            for i in r.get('inputs', []):
                p = os.path.join(port, i['path'])
                ok = os.path.isfile(p) and os.path.getsize(p) == i.get('bytes')
                print(f'  prepared input {i["path"]}: {"OK" if ok else "MISSING/SIZE"}')
                problems += not ok
    print(f'  => {problems} problema(s)')
    return problems


def main():
    ports_dir = sys.argv[1] if len(sys.argv) > 1 else '.'
    ids = sys.argv[2:] or [d for d in sorted(os.listdir(ports_dir))
                           if os.path.isfile(os.path.join(ports_dir, d, 'nxrun.plan'))]
    total = 0
    for pid in ids:
        print(f'[{pid}]')
        total += verify(ports_dir, pid)
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
