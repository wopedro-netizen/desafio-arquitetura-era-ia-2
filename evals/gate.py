import json, subprocess, sys
subprocess.run([sys.executable,"evals/run.py"],check=False)
now=json.load(open("evals/reports/latest.json",encoding="utf8"))["results"]
base={x["id"]:x for x in json.load(open("evals/baselines/v1-baseline.json",encoding="utf8"))["results"]}
bad=[]
for item in now:
    old=base.get(item["id"])
    if item["status"] == "ERROR" or (item.get("incident") and item["status"] != "PASS") or (old and old["status"] == "PASS" and item["status"] != "PASS"):
        bad.append(f"{item['id']}: {item['reason']}")
if bad:
    print("gate: REPROVADO\n"+"\n".join(bad)); sys.exit(1)
print("gate: APROVADO")
