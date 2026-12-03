from __future__ import annotations
from dataclasses import dataclass
from typing import Any,Callable
@dataclass(frozen=True)
class Task:
 id:str
 handler:str
 depends_on:tuple[str,...]=()
 requires_approval:bool=False
 retries:int=0

def validate(tasks:list[Task])->list[Task]:
 by_id={}
 for t in tasks:
  if not t.id or t.id in by_id: raise ValueError(f"empty or duplicate task id: {t.id!r}")
  if t.retries<0 or t.retries>3: raise ValueError("retries must be between 0 and 3")
  by_id[t.id]=t
 for t in tasks:
  missing=set(t.depends_on)-set(by_id)
  if missing: raise ValueError(f"{t.id}: missing dependencies {sorted(missing)}")
 ordered=[]; temporary=set(); permanent=set()
 def visit(key):
  if key in temporary: raise ValueError("dependency cycle detected")
  if key in permanent:return
  temporary.add(key)
  for dep in by_id[key].depends_on:visit(dep)
  temporary.remove(key);permanent.add(key);ordered.append(by_id[key])
 for key in by_id:visit(key)
 return ordered

def execute(tasks:list[Task],handlers:dict[str,Callable],*,approve:Callable[[Task],bool]|None=None)->dict[str,Any]:
 ordered=validate(tasks); states={};outputs={}; errors={}
 for task in ordered:
  if any(states.get(dep)!="completed" for dep in task.depends_on): states[task.id]="skipped_dependency";continue
  if task.requires_approval and (approve is None or not approve(task)):
   states[task.id]="approval_denied";continue
  handler=handlers.get(task.handler)
  if handler is None: states[task.id]="failed";errors[task.id]="handler_not_registered";continue
  for attempt in range(task.retries+1):
   try:
    outputs[task.id]=handler({dep:outputs[dep] for dep in task.depends_on});states[task.id]="completed";break
   except Exception as exc:
    if attempt==task.retries:states[task.id]="failed";errors[task.id]=type(exc).__name__
 return {"states":states,"outputs":outputs,"errors":errors,"execution":"sequential; handlers execute with caller's process permissions"}
