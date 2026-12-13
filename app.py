"""Standalone synthetic portfolio demonstration."""
import json

LEVELS = ('client','operation','lob','sub_lob')

def resolve(context, routes):
    matches=[]
    for route in routes:
        if not route.get('active',True): continue
        depth=route.get('depth',0)
        if not 1 <= depth <= len(LEVELS): raise ValueError('Invalid depth')
        if any(not route.get(k) for k in LEVELS[:depth]): raise ValueError('Incomplete route')
        if all(route[k]==context.get(k) for k in LEVELS[:depth]): matches.append(route)
    if not matches: return None
    highest=max(r['depth'] for r in matches)
    candidates=[r for r in matches if r['depth']==highest]
    if len(candidates)!=1: raise ValueError('Ambiguous route')
    return candidates[0]['destination_id']

def demo():
    return {'destination':resolve({'client':'demo','operation':'support'},[{'depth':1,'client':'demo','destination_id':'general-demo'},{'depth':2,'client':'demo','operation':'support','destination_id':'support-demo'}])}

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
