# 5-Layer Architecture

## Layer 1 Regulatory Foundation
Regulatory mapping, VMP repo, Audit Trail Engine, SoD Enforcement
File: layer1_regulatory.py

## Layer 2 Orchestration
Agent Registry (only VALIDATED can be invoked), Prompt Engine (SHA-256), HITL routing, Change Control
Files: layer2_orchestration.py + orchestrator.py + prompt_registry.py

## Layer 3 Data Governance
Lineage tracker, ALCOA+ validation, RAG governance (only latest effective docs, citations stored)
File: layer3_data_governance.py

## Layer 4 Evidence Plane
Immutable ledger with chain_hash = sha256(prev_hash + this_hash), RTM Engine, WORM locker
Files: layer4_evidence.py + audit.py

## Layer 5 Monitoring
Semantic drift via embeddings, groundedness scoring, tool error alarms -> Safe Mode
File: layer5_monitoring.py
