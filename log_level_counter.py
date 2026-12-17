import argparse, collections, re
LEVELS={"DEBUG","INFO","WARN","WARNING","ERROR","CRITICAL","FATAL"}
def analyse(lines, top=5):
    counts=collections.Counter(); errors=collections.Counter()
    for line in lines:
        m=re.search(r"\b(DEBUG|INFO|WARN|WARNING|ERROR|CRITICAL|FATAL)\b",line.upper())
        if not m: counts["UNKNOWN"]+=1; continue
        level={"WARNING":"WARN","FATAL":"CRITICAL"}.get(m.group(1),m.group(1))
        counts[level]+=1
        if level in ("ERROR","CRITICAL"):
            pattern=re.sub(r"\d+","#",line.strip())[:160]
            errors[pattern]+=1
    return counts,errors.most_common(top)
def main(argv=None):
    p=argparse.ArgumentParser(description="Count log levels")
    p.add_argument("input"); p.add_argument("--top",type=int,default=5)
    a=p.parse_args(argv)
    counts,top=analyse(open(a.input,encoding="utf-8",errors="ignore"))
    for level,n in counts.most_common(): print(f"{level}: {n}")
    if top:
        print("\nTop errors:")
        for pattern,n in top: print(f"  {n}x {pattern}")
    return 0
if __name__=="__main__": raise SystemExit(main())
