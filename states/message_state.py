from typing import Annotated, TypedDict, Sequence
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class MessageState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]