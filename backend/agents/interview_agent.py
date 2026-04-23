from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, BaseMessage

# -------- LLM --------
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# -------- STATE (modern style) --------
class AgentState(TypedDict):
    messages: list[BaseMessage]


# -------- NODE --------
def llm_node(state: AgentState):
    response = llm.invoke(state["messages"])

    return {
        "messages": [response]   # important: return list
    }


# -------- GRAPH --------
builder = StateGraph(AgentState)

builder.add_node("llm", llm_node)

# modern edges (IMPORTANT CHANGE)
builder.add_edge(START, "llm")
builder.add_edge("llm", END)

graph = builder.compile()


# -------- RUN --------
def run_graph_agent(user_input: str):
    result = graph.invoke({
        "messages": [HumanMessage(content=user_input)]
    })

    return result["messages"][-1].content