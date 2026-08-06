# Engineering a GxP-Compliant AI Agent Harness with Pydantic AI + Evals + Harness + Langfuse

> Inspired by: https://saram.io/blog/engineering-ai-agent-harness-gxp-2026/
> This tutorial implements that validated 5-layer architecture using modern Python tooling.

## Why This Exists

The blog's brutal point: **The problem is not the LLM. The problem is the absence of a harness.**

In GxP (21 CFR Part 11, Annex 11), your harness *is* the computerized system. If you can't validate the harness, nothing it validates is defensible.

### Blog -> Code Mapping

| Blog Concept | Implementation |
|---|---|
| Principle 1: Orchestrator is not an agent | src/harness/orchestrator.py - Deterministic DAG/state-machine |
| Principle 2: Prompts are controlled docs | src/harness/prompt_registry.py - SHA-256 versioned |
| Principle 3: No self-verification (Maker-Checker) | examples/02_maker_checker.py - Two independent agents |
| Principle 4: ALCOA+ by default | src/harness/audit.py + Langfuse - WORM + hash chaining |
| Layer 1 Regulatory | src/harness/layers/layer1_regulatory.py |
| Layer 2 Orchestration | src/harness/layers/layer2_orchestration.py |
| Layer 3 Data Governance | src/harness/layers/layer3_data_governance.py |
| Layer 4 Evidence | src/harness/layers/layer4_evidence.py |
| Layer 5 Monitoring | src/harness/layers/layer5_monitoring.py |
| Policy-as-Code | src/harness/policy_engine.py |
| Subagent Contract | src/agents/models.py |
| IQ/OQ/PQ | evals/ |

## Quickstart

```bash
uv venv && source .venv/bin/activate
uv pip install -r requirements.txt
cp .env.example .env
# edit .env
python examples/01_basic_agent.py
python examples/02_maker_checker.py
python evals/run_evals.py
```

Set instrument=True on every Agent and Agent.instrument_all() - traces go to Langfuse.

## Architecture

User Request -> [Input Guardrail] -> Deterministic Orchestrator (Layer 2)
  -> RequirementsParser (Extractive, temp=0.0)
  -> RiskAssessor (Judgment, temp=0.1)
  -> TraceabilityMapper
  -> TestDesigner
  -> EvidenceReviewer (Checker)
  -> [Output Guardrail] -> [Policy Engine] -> [HITL Gate]
  -> Evidence Locker (WORM) + Audit Ledger + Langfuse

### Risk Tiers (Policy Engine)

```
IF task.gxp_impact = HIGH THEN required_reviewers = [SME, QA]
IF output.type = "OQ_Test_Script" THEN must_contain = [9 fields]
IF output.claims_regulatory = TRUE THEN must_have_citation = TRUE
IF agent.confidence < 0.85 THEN route_to = HUMAN_REVIEW
IF tool.error_rate_1h > 0.005 THEN activate_safe_mode = TRUE
```

## Modules

1. **01_basic_agent.py** - Controlled prompts, Pydantic output models, Langfuse tracing
2. **02_maker_checker.py** - Maker generates OQ, Checker critiques, different models
3. **03_deterministic_orchestration.py** - Orchestrator is plain Python, fixed I/O, replay via run_id
4. **04_gxp_batch_release.py** - High-risk, zero-trust proxy, blocked QMS write
5. **05_full_validation_workflow.py** - 4 phases with Human Gates + e-Signature
6. **06_harness_capabilities_demo.py** - Official harness capabilities mapping
7. **evals/** - Golden datasets = OQ, evaluators = guardrail/groundedness/hallucination
8. **observability/** - Langfuse = Layer 4+5, ALCOA+ audit

## Pydantic AI Harness Capabilities -> GxP

| Capability | GxP Layer | Why |
|---|---|---|
| Guardrails | L2+L3 | Input validation, output compliance, PII blocking |
| FileSystem | L3 | Sandboxed SOP access, root-bound, .env read-only |
| Memory | L3 | Versioned knowledge base with lineage |
| Planning | L2 | Explicit plan before execution |
| Subagents | L2 | Maker-Checker delegation |
| CodeMode | L2 | Collapses N tool calls into 1 sandboxed Python execution |
| Step Persistence | L4 | Replay testing, bit-identical audit trail |
| System Reminders | L2 | Re-inject compliance guidance |

## Running Evals = Running OQ

```python
from evals.golden_datasets import oq_dataset
report = oq_dataset.evaluate_sync(your_task)
report.print()
# Fails if hallucination escape rate >0% for critical GxP claims
```

## Langfuse as Layer 4+5

Every Agent with instrument=True exports OTel spans to Langfuse:
- prompt_hash, retrieved_context (doc_id, version, chunk_id), confidence, chain_hash

Safe Mode: IF tool.error_rate_1h > 0.005 THEN safe_mode = True -> outputs to human, tools read-only, alert QA

## Production Next Steps

1. Replace OpenAI API with VPC-hosted Azure OpenAI PTU (no public API per blog)
2. Replace local evidence locker with S3 Object Lock / Azure Immutable Blob
3. Replace prompt registry with MLflow Model Registry
4. Add Qdrant with validated ingestion (each chunk has doc_id, version, hash)
5. Deploy orchestrator on Temporal.io for durable execution

Refs:
- Blog: https://saram.io/blog/engineering-ai-agent-harness-gxp-2026/
- Pydantic AI: https://ai.pydantic.dev/
- Evals: https://ai.pydantic.dev/evals/
- Harness: https://pydantic.dev/docs/ai/harness/
- Langfuse: https://langfuse.com/integrations/frameworks/pydantic-ai
