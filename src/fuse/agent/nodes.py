from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode

from fuse.agent.model import get_model
from fuse.agent.tools import TOOLS


def agent_node(state: MessagesState) -> dict:
    model = get_model().bind_tools(TOOLS)

    response = model.invoke(state["messages"])

    return {"messages": [response]}


tool_node = ToolNode(TOOLS)