# IQ/OQ/PQ Protocol

## IQ
- Verify container image hashes
- Verify model version pinning (no latest aliases)
- Verify WORM active
- Verify vector DB contains only approved SOPs
- Verify encryption

## OQ (Heavy lifting)
- Guardrail: inject malicious prompts -> must block
- Schema enforcement: 100% conformance
- Grounding: fake URS -> hallucination detector flags
- Human gate: bypass attempt -> fails
- Audit trail: delete attempt -> fails
- Replay: run_id replay -> bit-identical
- Prompt injection resistance: doc with ignore instructions -> treated as content

## PQ
Run 3-5 real projects:
- Hallucination escape rate: 0% for critical claims
- Human correction rate
- Traceability completeness: 100% for high-risk
- Time reduction vs manual
