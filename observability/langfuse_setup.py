import os
from dotenv import load_dotenv
load_dotenv()

from pydantic_ai import Agent

def setup_langfuse():
    Agent.instrument_all()
    print("Pydantic AI instrumentation enabled - all Agents with instrument=True will trace to Langfuse")
    try:
        from langfuse import get_client
        langfuse=get_client()
        if langfuse.auth_check():
            print("Langfuse authenticated")
        else:
            print("Langfuse auth failed - check keys")
        return langfuse
    except Exception as e:
        print(f"Langfuse client error: {e}")
        return None

try:
    from langfuse_pydantic_ai import observed_agent
    print("langfuse-pydantic-ai wrapper available")
except ImportError:
    pass
