from typing import Any

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langgraph_swarm import create_handoff_tool, create_swarm
from langgraph.checkpoint.memory import InMemorySaver

from tools import add

def create_agents(llm):
    """Create Alice and Bob agents."""
    alice = create_agent(
        model=llm,
        tools=[
            add,
            create_handoff_tool(
                agent_name="Bob",
                description="Transfer control to Bob.",
            ),
        ],
        system_prompt="You are Alice, an addition expert.",
        name="Alice",
    )
    
    bob = create_agent(
        model=llm,
        tools=[
            create_handoff_tool(
                agent_name="Alice",
                description="Transfer control to Alice, she can help with math.",
            ),
        ],
        system_prompt="You are Bob, an English Expert.",
        name="Bob",
    )
    
    return alice, bob

def create_app(api_key: str):
    """Create the compiled swarm app."""
    llm = ChatGoogleGenerativeAI(
        api_key=api_key,
        model="gemini-2.5-flash",
        temperature=0,
    )
    
    alice, bob = create_agents(llm)
    
    checkpointer = InMemorySaver()
    workflow = create_swarm(
        [alice, bob],
        default_active_agent="Alice"
    )
    app = workflow.compile(checkpointer=checkpointer)
    return app

