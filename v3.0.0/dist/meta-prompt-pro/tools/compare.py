"""Compare independent nonempty JSON case maps. Pure data only, exit 0/1/2."""
import argparse
from decimal import Decimal
from pathlib import Path
import hashlib
import json
import sys

def reject(value):
    raise ValueError("Invalid JSON constant: "+value)

def unique(pairs):
    out={}
    for key,value in pairs:
        if key in out: raise ValueError("Duplicate key: "+key)
        out[key]=value
    return out

def read(path):
    data=Path(path).read_bytes()
    values=json.loads(data.decode('utf-8-sig'),object_pairs_hook=unique,
                      parse_float=Decimal,parse_int=Decimal,parse_constant=reject)
    if not isinstance(values,dict) or not values or any(not k.strip() for k in values):
        raise ValueError("Expected a nonempty map with nonblank case IDs")
    return values,hashlib.sha256(data).hexdigest()

def mismatch(a,b,path=''):
    if type(a) is not type(b): return path
    if isinstance(a,dict):
        for k in sorted(a.keys()|b.keys()):
            sub=path+'/'+k.replace('~','~0').replace('/','~1')
            if k not in a or k not in b: return sub
            diff=mismatch(a[k],b[k],sub)
            if diff is not None: return diff
    elif isinstance(a,list):
        if len(a)!=len(b): return path
        for i,(x,y) in enumerate(zip(a,b)):
            diff=mismatch(x,y,path+'/'+str(i))
            if diff is not None: return diff
    elif a!=b: return path
    return None

def compare(left,right):
    a,h1=read(left)
    b,h2=read(right)
    bad={k:mismatch(a[k],b[k]) for k in sorted(a.keys()&b.keys())}
    return dict(expected_sha256=h1,actual_sha256=h2,matched=sum(x is None for x in bad.values()),
                missing=sorted(a.keys()-b.keys()),extra=sorted(b.keys()-a.keys()),
                different={k:path for k,path in bad.items() if path is not None})

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('expected')
    cli.add_argument('actual')
    cli.add_argument('--brief',action='store_true',help='Return counts and up to three examples per issue')
    args=cli.parse_args()
    try:
        if Path(args.expected).samefile(args.actual): raise ValueError("Provide two separately produced files")
        r=compare(args.expected,args.actual)
    except (ValueError,OSError,RecursionError) as error:
        print(str(error),file=sys.stderr)
        return 2
    failed=bool(r['missing'] or r['extra'] or r['different'])
    if args.brief:
        issues={}
        for key in ('missing','extra','different'):
            values=r[key]
            if values:
                examples=([{"id":k[:64],"path":v[:80]} for k,v in list(values.items())[:3]]
                          if isinstance(values,dict) else [k[:64] for k in values[:3]])
                issues[key]=dict(count=len(values),sample=examples)
        r=dict(matched=r['matched'],issues=issues)
    print(json.dumps(r,ensure_ascii=True,indent=None if args.brief else 2))
    return int(failed)

if __name__=='__main__':
    sys.exit(main())
