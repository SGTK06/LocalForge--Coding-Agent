from langgraph.graph import StateGraph, END
from langchain_core.messages import AIMessage, HumanMessage

from states.message_state import MessageState
from agents.code_agent import CodingAgent
from tools.file_handlers import read_code_file, write_code_file, list_code_files
from tools.terminal_command_runner import run_terminal_command

tools = [read_code_file, write_code_file, list_code_files, run_terminal_command]
model = CodingAgent(tools)

def model_call(state: MessageState) -> MessageState:
    response = model.invoke(state)
    state["messages"].append(AIMessage(content=response))
    return state

graph = StateGraph(MessageState)
graph.add_node("agent", model_call)
graph.set_entry_point("agent")
graph.add_edge("agent", END)

app = graph.compile()

inputs = MessageState(
    messages=[HumanMessage(content="Create a simple calculator program.")]
)

app.invoke(inputs)
