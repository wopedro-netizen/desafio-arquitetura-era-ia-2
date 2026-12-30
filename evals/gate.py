"""Paired gate: errors, missing items, regressions and open incidents fail."""
import json, subprocess, sys

subprocess.run([sys.executable,"evals/run.py"],check=False)
current=json.load(open("evals/reports/latest.json",encoding="utf8"))["results"]
baseline=json.load(open("evals/baselines/v1-baseline.json",encoding="utf8"))["results"]
now={item["id"]:item for item in current}; old={item["id"]:item for item in baseline}; failures=[]
for ident in old:
    if ident not in now: failures.append(f"{ident}: item removido ou não executado")
for ident,item in now.items():
    previous=old.get(ident)
    if previous is None: failures.append(f"{ident}: item sem baseline")
    elif item["status"] == "ERROR": failures.append(f"{ident}: erro do avaliador: {item['reason']}")
    elif previous["status"] == "PASS" and item["status"] != "PASS": failures.append(f"{ident}: regressão: {item['reason']}")
    elif item.get("incident") and item["status"] != "PASS": failures.append(f"{ident}: incidente não corrigido: {item['reason']}")
if failures:
    print("gate: REPROVADO\n"+"\n".join(failures)); sys.exit(1)
print("gate: APROVADO")
