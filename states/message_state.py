from typing import TypedDict, List
from langchain_core.messages import BaseMessage

class MessageState(TypedDict):
    messages: List[BaseMessage]