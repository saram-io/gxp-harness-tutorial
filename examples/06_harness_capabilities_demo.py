import asyncio
from dotenv import load_dotenv
load_dotenv()

async def main():
    print("Official Pydantic AI Harness capabilities mapping to GxP:")
    print("- FileSystem(root): Layer 3 sandboxed SOP access, rejects traversal, .env read-only")
    print("- Guardrails(): Layer 2 input/output validation, PII blocking")
    print("- Memory(): Layer 3 versioned knowledge base with lineage")
    print("- Planning(): Layer 2 explicit plan before execution")
    print("- StepPersistence(): Layer 4 replay via run_id, bit-identical audit trail")
    print("- CodeMode(): Layer 2 collapses N tool calls into 1 sandboxed Python execution")
    print("- Subagents: Layer 2 Maker-Checker delegation")
    print("\nUsage: Agent(capabilities=[FileSystem(...), Guardrails(), Memory(), Planning(), StepPersistence()], instrument=True)")
    print("Docs: https://pydantic.dev/docs/ai/harness/")

if __name__=="__main__":
    asyncio.run(main())
