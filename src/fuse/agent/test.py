from fuse.agent.graph import  graph
from langchain.messages import HumanMessage,AIMessageChunk
inputs = {"messages": [HumanMessage(content="Explain recursion in two sentences.")]}
for msg_chunk, metadata in graph.stream(inputs, stream_mode="messages"):
  if isinstance(msg_chunk, AIMessageChunk) and msg_chunk.content:
    print(msg_chunk.content, end="", flush=True)  