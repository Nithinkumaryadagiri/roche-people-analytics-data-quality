def check_rows(rows):
    issues=[]
    seen=set()
    for r in rows:
        if r["employee_id"] in seen: issues.append((r["employee_id"],"duplicate"))
        seen.add(r["employee_id"])
        if not r.get("department"): issues.append((r["employee_id"],"missing_department"))
        if r.get("fte",0)<=0 or r.get("fte",0)>1: issues.append((r["employee_id"],"bad_fte"))
    return issues
def completeness(rows,field):
    return round(100*sum(bool(r.get(field)) for r in rows)/len(rows),1) if rows else 0
def quality_score(rows):
    return max(0,round(100-5*len(check_rows(rows)),1))
if __name__=="__main__":
    rows=[{"employee_id":"E1","department":"R&D","fte":1},{"employee_id":"E1","department":"","fte":2}]
    print(check_rows(rows),completeness(rows,"department"),quality_score(rows))
