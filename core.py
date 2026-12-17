"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)

def audit(d):
    graph=d["stages"]
    if not isinstance(graph,dict) or not graph or len(graph)>500: raise ValueError("invalid stages")
    remaining={label(k):set(label(x) for x in sequence(v)) for k,v in graph.items()}
    if any(not deps<=remaining.keys() for deps in remaining.values()): raise ValueError("unknown dependency")
    changed=set(label(x) for x in sequence(d["changed"]))
    if not changed or not changed<=remaining.keys(): raise ValueError("unknown correction")
    invalid=set(changed); resolved=set(); order=[]
    while remaining.keys()-resolved:
        ready=sorted(k for k,v in remaining.items() if k not in resolved and v<=resolved)
        if not ready: raise ValueError("cyclic stages")
        for k in ready:
            if remaining[k]&invalid: invalid.add(k)
            resolved.add(k); order.append(k)
    return {"invalidated":[k for k in order if k in invalid],"preserved":[k for k in order if k not in invalid]}
