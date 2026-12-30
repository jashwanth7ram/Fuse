from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import tools_condition

from fuse.agent.nodes import agent_node, tool_node


def build_graph():
    builder = StateGraph(MessagesState)

    builder.add_node("agent", agent_node)
    builder.add_node("tools", tool_node)

    builder.add_edge(START, "agent")

    builder.add_conditional_edges(
        "agent",
        tools_condition
    )

    builder.add_edge("tools", "agent")

    return builder.compile()


graph = build_graph()