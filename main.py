from langgraph.graph import StateGraph, END
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.prebuilt import ToolNode

from states.message_state import MessageState
from agents.code_agent import CodingAgent
from tools.file_handlers import read_code_file, write_code_file, list_code_files
from tools.terminal_command_runner import run_terminal_command

def main():
    tools = [read_code_file, write_code_file, list_code_files, run_terminal_command]
    model = CodingAgent(tools)

    def model_call(state: MessageState) -> MessageState:
        response = model.invoke(state)
        return {"messages": [response]}

    def should_continue(state: MessageState):
        messages = state["messages"]
        last_message = messages[-1]
        tool_calls = getattr(last_message, "tool_calls", None)
        if not tool_calls:
            return "end"
        else:
            return "continue"

    graph = StateGraph(MessageState)
    graph.add_node("agent", model_call)
    tool_node = ToolNode(tools=tools)
    graph.add_node("tools", tool_node)
    graph.set_entry_point("agent")
    graph.add_conditional_edges(
        "agent",
        should_continue,
        {
            "continue": "tools",
            "end": END,
        },
    )
    graph.add_edge("tools", "agent")
    app = graph.compile()

    inputs = MessageState(
        messages=[HumanMessage(content="Create a simple calculator program.")]
    )

    app.invoke(inputs)

if __name__ == "__main__":
    import time
    startTime = time.perf_counter()
    main()
    endTime = time.perf_counter()
    elapsed_time = endTime - startTime
    print(f"\nTime taken by code agent:{elapsed_time:.4f}s")