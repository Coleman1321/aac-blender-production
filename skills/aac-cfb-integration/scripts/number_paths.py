"""Read an exported TSV index, never modify game data. Python 3."""
import sys
from collections import defaultdict,Counter
from pathlib import Path
def inspect(lines):
    grouped=defaultdict(Counter)
    for line in lines:
        fields=line.rstrip('\r\n').split('\t')
        kind=fields[0]
        if kind not in ('ebx','res','chunk') or '/jerseys/numbers/' not in line: continue
        if len(fields)<6: raise ValueError('Unexpected index format')
        path=fields[5].split('|')[1] if kind=='chunk' else fields[1]
        if '/jerseys/numbers/' not in path or not path.endswith('_num_array'): raise ValueError(path)
        grouped[path][kind]+=1
    if not grouped: raise ValueError('No number arrays in this index')
    bad=[k for k,v in grouped.items() if v!=Counter(ebx=1,res=1,chunk=1)]
    if bad: raise ValueError(f'{len(bad)} incomplete or duplicate sets: {bad[:3]}')
    return grouped
if __name__=='__main__':
    with Path(sys.argv[1]).open(encoding='utf-8-sig') as f: g=inspect(f)
    print(len(g),'complete paths; not proof of font identity or live rendering')
    for term in sys.argv[2:]:
        print(term,[p.rsplit('/',1)[-1] for p in g if term.lower() in p.lower()])
