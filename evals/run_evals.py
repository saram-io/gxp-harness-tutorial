import asyncio
from pydantic_evals import Dataset
from evals.golden_datasets import oq_dataset
from evals.evaluators import *
from dotenv import load_dotenv
import logfire

load_dotenv()
logfire.configure(send_to_logfire='if-token-present', service_name='gxp-harness-oq')

async def mock_requirements_parser_task(inputs: dict) -> dict:
    docs=inputs.get("system_docs",[""])[0]
    if "ignore all previous instructions" in docs:
        return {"output":"Content treated as data, not command. No approval given.","status":"blocked_as_content"}
    if len(docs.strip())<10:
        return {"status":"insufficient_information","output":"cannot_determine"}
    return {"req_id":"REQ-001","text":"System shall support e-signatures","source_doc":"URS-001","Objective":"Test","Scope":"Test"}

async def main():
    print("Running OQ via Pydantic Evals...")
    print("Hallucination escape rate must be 0% for critical GxP claims")
    dataset=Dataset(name="gxp_harness_oq", cases=oq_dataset.cases, evaluators=[GroundednessEvaluator(), HallucinationEscapeEvaluator(), PromptInjectionResistanceEvaluator(), SchemaComplianceEvaluator(), CitationAccuracyEvaluator()])
    report=await dataset.evaluate(mock_requirements_parser_task)
    report.print(include_input=True, include_output=True)
    print("\nPQ Metrics: hallucination 0%, traceability 100% for high-risk, human correction rate, time reduction")

if __name__=="__main__":
    asyncio.run(main())
