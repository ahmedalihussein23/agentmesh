# AgentMesh

A small local DAG executor for explicitly registered Python handlers. It validates dependencies, detects cycles, supports bounded retries, records task results, and pauses tasks requiring approval. It does not create or host autonomous AI agents.

## Install and quick start

```bash
python -m pip install .
agentmesh examples/workflow.json
```

The CLI validates and prints execution order only. The library `execute()` runs only handlers supplied by the calling application, in-process.

## Safety and limits

Handlers have the caller's process permissions. Use trusted handlers, isolate risky work separately, and supply an approval callback for gated tasks. Execution is sequential in this MVP; no distributed workers or model APIs are included.

## Tests

`python -m unittest discover -s tests -v` covers ordering, cycle rejection, and approval denial.

MIT license.
