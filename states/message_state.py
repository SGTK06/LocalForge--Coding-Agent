from typing import TypedDict, List
from langchain_core.messages import HumanMessage

class MessageState(TypedDict):
    user_message: List[HumanMessage]