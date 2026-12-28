"""Per-period capacity for disjoint windows. Inputs in whole minutes. Python 3.10+."""
import argparse
import json
import re
import sys


def minute(n):
    if type(n) is not int or n < 0:
        raise ValueError("minutes must be nonnegative integers")
    return n


def row(cap, confirmed, fixed, conditional):
    """fixed is a portion of confirmed and also counts against cap."""
    for value in (cap, confirmed, fixed, conditional):
        minute(value)
    if fixed > min(cap, confirmed):
        raise ValueError("fixed time exceeds a confirmed window or hard limit")
    guaranteed = min(confirmed, cap) - fixed
    maximum = min(confirmed + conditional, cap) - fixed
    return dict(guaranteed=guaranteed, extra=maximum-guaranteed,
                maximum=maximum, unused_conditional=conditional-(maximum-guaranteed))


def parse(raw):
    if not re.fullmatch(r"[0-9]+(?:/[0-9]+){3}", raw):
        raise ValueError("expected cap/confirmed/fixed/conditional")
    return row(*map(int,raw.split("/")))


def totals(rows, demand):
    minute(demand)
    if not rows:
        raise ValueError("no periods")
    fixed_capacity=sum(x["guaranteed"] for x in rows)
    max_capacity=sum(x["maximum"] for x in rows)
    return dict(guaranteed=fixed_capacity, conditional_max=max_capacity,
                guaranteed_gap=max(0,demand-fixed_capacity),
                best_case_gap=max(0,demand-max_capacity))


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("demand", type=int, help="required work only, excluding fixed time")
    cli.add_argument("periods", nargs="+", help="cap/confirmed/fixed/conditional")
    try:
        args=cli.parse_args()
        values=[parse(s) for s in args.periods]
        result=totals(values,args.demand)
    except ValueError as e:
        print(str(e),file=sys.stderr)
        return 2
    print(json.dumps(dict(periods=values,**result),separators=(',',':')))
    return 0


if __name__=="__main__":
    raise SystemExit(main())
