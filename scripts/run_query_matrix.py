#!/usr/bin/env python3
"""Run the 24-cell UPPAAL model/query comparison matrix."""
from pathlib import Path
import argparse, csv, hashlib, re, subprocess
from datetime import datetime, timezone

ROOT=Path(__file__).resolve().parents[1]
MODELS={
 "baseline":"models/WDS_Baseline.xml",
 "attack":"models/WDS_Attack.xml",
 "defended":"models/WDS_Attack_with_Defended_Recovery.xml",
 "assumption_aware":"models/WDS_Attack_with_Defended_Recovery_AssumptionAware.xml"}
GROUPS=["Q1","Q2","Q3","Q4","Q5","Q6"]
APPLICABLE={
 "baseline":{"Q1":"DIRECT","Q6":"DIRECT"},
 "attack":{"Q1":"DIRECT","Q3":"DIRECT","Q6":"ADAPTED"},
 "defended":{"Q1":"ADAPTED","Q3":"ADAPTED","Q4":"DIRECT","Q5":"DIRECT","Q6":"ADAPTED"},
 "assumption_aware":{q:"DIRECT" for q in GROUPS}}
QUERIES={
"baseline":{
"Q1":"A[] tank_level >= 0 && tank_level <= 100\nE<> pump_on\n",
"Q6":"A[] tank_level >= 0 && tank_level <= 100\nA[] (pump_on imply tank_level >= 0)\n"},
"attack":{
"Q1":"A[] tank_level >= 0 && tank_level <= 100\nE<> pump_on\n",
"Q3":"E<> attack_success\nE<> tank_overflow\n",
"Q6":"E<> attack_success\nE<> tank_overflow\n"},
"defended":{
"Q1":"A[] tank_level >= 0 && tank_level <= 100\nA[] (control_inhibit imply !pump_on)\nE<> pump_on\n",
"Q3":"E<> attack_success\nE<> (attack_success && control_inhibit)\nE<> (attack_success && !pump_on)\n",
"Q4":"A[] (control_inhibit imply !pump_on)\nA[] (pump_on imply !control_inhibit)\nE<> control_inhibit\n",
"Q5":"A[] clean_count <= REQUIRED_CLEAN_SAMPLES\nA[] (recovery_complete imply clean_count == REQUIRED_CLEAN_SAMPLES)\nA[] (recovery_complete imply !control_inhibit)\nE<> recovery_complete\n",
"Q6":"E<> (attack_success && control_inhibit)\nE<> recovery_complete\nE<> tank_overflow\n"},
"assumption_aware":{
"Q1":"A[] tank_level >= 0 && tank_level <= 100\nA[] (control_inhibit imply !pump_on)\nE<> pump_on\n",
"Q2":"A[] (A_C1_SENSOR_PERIOD && A_C2_LINK_DELAY && A_C3_IDS_CLASSIFICATION && A_C4_THREE_CLEAN_RECOVERY && A_C5_PUMP_INTERLOCK && A_C6_PLC_ADMITTED_SAMPLE)\nA[] (A_R1_SENSOR_LINK_HANDSHAKE && A_R2_LINK_IDS_ORDER && A_R3_IDS_RECOVERY_ORDER && A_R4_IDS_PLC_ORDER && A_R5_MONITOR_PUMP_OFF_HANDSHAKE)\nA[] (A_C4_THREE_CLEAN_RECOVERY imply REQUIRED_CLEAN_SAMPLES == 3)\nA[] (A_C5_PUMP_INTERLOCK imply (control_inhibit imply !pump_on))\nA[] (A_R5_MONITOR_PUMP_OFF_HANDSHAKE imply (control_inhibit imply !pump_on))\n",
"Q3":"E<> attack_success\nE<> (attack_success && control_inhibit)\nE<> (attack_success && !pump_on)\n",
"Q4":"A[] (control_inhibit imply !pump_on)\nA[] (pump_on imply !control_inhibit)\nE<> control_inhibit\n",
"Q5":"A[] clean_count <= REQUIRED_CLEAN_SAMPLES\nA[] (recovery_complete imply clean_count == REQUIRED_CLEAN_SAMPLES)\nA[] (recovery_complete imply !control_inhibit)\nE<> recovery_complete\n",
"Q6":"E<> (attack_success && control_inhibit)\nE<> recovery_complete\nE<> tank_overflow\n"}}

def digest(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()
def classify(out,rc):
 t=out.lower()
 if rc!=0 or any(x in t for x in ["syntax error","type error","unknown identifier","no member named","cannot open","license does not cover","[error]"]): return "ERROR"
 if re.search(r"not satisfied|counterexample|property is false|is false",t): return "NOT_SATISFIED"
 if re.search(r"property is satisfied|is satisfied|formula is satisfied",t): return "SATISFIED"
 return "INCONCLUSIVE"
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--verifyta",default="verifyta")
 ap.add_argument("--output-dir",default="results/matrix")
 args=ap.parse_args()
 outdir=(ROOT/args.output_dir).resolve(); outdir.mkdir(parents=True,exist_ok=True)
 rows=[]; stamp=datetime.now(timezone.utc).isoformat()
 for mid,mp in MODELS.items():
  model=ROOT/mp
  for q in GROUPS:
   applicability=APPLICABLE[mid].get(q,"NOT_APPLICABLE")
   row={"timestamp_utc":stamp,"model_id":mid,"model":mp,"query_id":q,"applicability":applicability,"classification":applicability,"return_code":"","model_sha256":"","query_sha256":"","log":"","command":""}
   if applicability!="NOT_APPLICABLE":
    qp=outdir/"queries"/mid/(q+".q"); qp.parent.mkdir(parents=True,exist_ok=True)
    qp.write_text("// "+q+" model-specialized query\n"+QUERIES[mid][q],encoding="utf-8")
    log=outdir/mid/q/"verifyta.log"; log.parent.mkdir(parents=True,exist_ok=True)
    cmd=[args.verifyta,str(model),str(qp)]
    row.update(query=str(qp.relative_to(ROOT)),model_sha256=digest(model),query_sha256=digest(qp),log=str(log.relative_to(ROOT)),command=" ".join(cmd))
    try:
     p=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,check=False)
     log.write_text(p.stdout+p.stderr,encoding="utf-8")
     row.update(return_code=p.returncode,classification=classify(p.stdout+p.stderr,p.returncode))
    except OSError as e:
     log.write_text(str(e),encoding="utf-8"); row.update(classification="ERROR")
   rows.append(row)
 fields=list(rows[0])
 for name in ["run-manifest.csv","summary.csv"]:
  with (outdir/name).open("w",newline="",encoding="utf-8") as f:
   w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
 lines=["# UPPAAL model-query matrix results","",f"Run timestamp UTC: {stamp}","","| Model | "+" | ".join(GROUPS)+" |","|---|"+"|".join(["---"]*6)+"|"]
 for mid in MODELS:
  vals=[next(r["classification"] for r in rows if r["model_id"]==mid and r["query_id"]==q) for q in GROUPS]
  lines.append("| "+mid+" | "+" | ".join(vals)+" |")
 (outdir/"summary.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
 print(f"Recorded {len(rows)} matrix cells at {outdir}")
if __name__=="__main__": main()
