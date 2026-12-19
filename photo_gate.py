import json,sys
def validate(x):
    if not isinstance(x,dict) or set(x)!={"decision","object","evidence"} or x["decision"] not in ("yes","no","uncertain") or not all(isinstance(v,str) and len(v)<=1000 for v in x.values()):return None
    if x["decision"]=="yes" and not all(x[k].strip() for k in ("object","evidence")):return None
    return x
def decide(first,second):
    a=validate(first);b=validate(second)
    if a is None:return "REVIEW"
    if a["decision"]=="no":return "NOT_SELECTED"
    if a["decision"]=="uncertain" or b is None:return "REVIEW"
    if b["decision"]=="no":return "NOT_SELECTED"
    if b["decision"]=="uncertain":return "REVIEW"
    return "SELECT_CANDIDATE"
if __name__=="__main__":
    with open(sys.argv[1]) as f:d=json.load(f)
    print(json.dumps({"decision":decide(d.get("first"),d.get("second")),"files_modified":False}))
