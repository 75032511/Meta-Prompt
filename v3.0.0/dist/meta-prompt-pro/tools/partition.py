"""Read a JSON partition and report discrepancies. No files written. Python 3.10+."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys


def unique(items):
    obj = {}
    for key, value in items:
        if key in obj:
            raise ValueError("Duplicate key: "+key)
        obj[key] = value
    return obj


def ids(values):
    if not isinstance(values, list) or not all(isinstance(v, str) and v.strip() == v and v for v in values):
        raise ValueError("Use arrays of nonblank, trimmed string IDs")
    return Counter(values)


def audit(data):
    if not isinstance(data, dict) or not {'universe','groups'} <= data.keys() <= {'universe','groups','counts','expected'}:
        raise ValueError("Required: universe and groups. Optional: counts, expected.")
    universe = ids(data['universe'])
    groups = data['groups']
    if not isinstance(groups, dict) or not groups or not all(g.strip() and g == g.strip() for g in groups):
        raise ValueError("Expected nonempty named groups")
    counts = data.get("counts")
    if counts is not None and (not isinstance(counts,dict) or counts.keys()!=groups.keys()
                               or any(type(v) is not int or v<0 for v in counts.values())):
        raise ValueError("Supply all declared counts as nonnegative integers")
    if "counts" in data and counts is None:
        raise ValueError("Counts cannot be null")
    expected = data.get('expected')
    if 'expected' in data:
        if not isinstance(expected, dict) or expected.keys() != universe.keys():
            raise ValueError("Expected assignment must cover exactly the source IDs")
        if not all(isinstance(label, str) and label in groups for label in expected.values()):
            raise ValueError("Expected assignment references an unknown group")
    wrong = set()
    seen = Counter()
    sizes = {}
    for group, rows in groups.items():
        members = ids(rows)
        if expected is not None:
            wrong.update(k for k in members if k in expected and expected[k] != group)
        seen.update(members)
        sizes[group] = len(members)
    issues = dict(source_repeats=sorted(k for k,v in universe.items() if v>1),
                  missing=sorted(universe.keys()-seen.keys()),
                  unexpected=sorted(seen.keys()-universe.keys()),
                  repeated=sorted(k for k,v in seen.items() if v>1),
                  wrong_counts=sorted(k for k in groups if counts is not None and counts[k]!=sizes[k]))
    if expected is not None:
        issues["wrong_group"] = sorted(wrong)
    return dict(total=len(universe), sizes=sizes, **issues), any(issues.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path",type=Path)
    parser.add_argument('--brief', action='store_true', help='Show counts and at most three examples per issue')
    args = parser.parse_args()
    try:
        report, failed = audit(json.loads(args.path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique))
    except (ValueError,OSError,RecursionError) as err:
        print(str(err),file=sys.stderr)
        return 2
    if args.brief:
        problems = {key: {'count':len(values),'sample':[v[:64] for v in values[:3]]}
                    for key,values in report.items() if isinstance(values,list) and values}
        report = dict(total=report['total'], groups=len(report['sizes']), issues=problems)
    print(json.dumps(report,ensure_ascii=True,sort_keys=True))
    return int(failed)


if __name__=='__main__':
    sys.exit(main())
