from langgraph.graph import StateGraph, END

from states.message_state import MessageState, HumanMessage

from tools.file_handlers import read_code_file, write_code_file, list_code_files
from tools.terminal_command_runner import run_terminal_command

from agents.code_agent import CodingAgent

tools = [read_code_file, write_code_file, list_code_files, run_terminal_command]

model = CodingAgent(tools)

def model_call(state:MessageState) -> MessageState:
    response = model.invoke(state)
    print(response)
    return state


graph = StateGraph(MessageState)
graph.add_node("our_agent", model_call)

graph.set_entry_point("our_agent")

app = graph.compile()

inputs = MessageState(user_message=[HumanMessage(content="Create a simple calculator program.")])
app.invoke(inputs)