import argparse,json
from pathlib import Path
from .core import Task,validate
def main():
 p=argparse.ArgumentParser(prog="agentmesh",description="Validate a dependency-aware task graph without executing handlers.");p.add_argument("workflow_json");a=p.parse_args();data=json.loads(Path(a.workflow_json).read_text(encoding="utf-8"));tasks=[Task(x["id"],x["handler"],tuple(x.get("depends_on",[])),bool(x.get("requires_approval",False)),int(x.get("retries",0))) for x in data["tasks"]];print(json.dumps({"valid":True,"order":[t.id for t in validate(tasks)]},indent=2))
if __name__=="__main__":main()
