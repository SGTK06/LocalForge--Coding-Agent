from config import CODING_AGENT, CONTEXT_SIZE, MODEL_TEMP, GPU_LAYERS, CPU_CORES

from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage

from states.message_state import MessageState


class CodingAgent:

    def __init__(self, tools) -> None:
        self.agent = ChatOllama(
            model=CODING_AGENT,
            validate_model_on_init=True,
            temperature=MODEL_TEMP,
            num_ctx=CONTEXT_SIZE,
            num_gpu=GPU_LAYERS,
            num_thread=CPU_CORES
        ).bind_tools(
            tools,
            tool_choice="required"
            )

        self.systemPrompt = SystemMessage(content="""You are a autonomous coding agent with expertise in problem solving and
                               robust software development. You are responsible for developing software
                               according to the given requirements. Develop software that fulfills all
                               the given requirements and is error free. Use the tools to create the code
                               files and run the software to ensure there are no runtime errors. Return
                               a summary of the additions or modifications made to the codebase.
                               CRITICAL RULES:
                                - You MUST use tools to create or modify files.
                                - NEVER describe tool calls in text.
                                - ALWAYS emit real tool calls when writing files or running commands.
                                - If a file must be created, immediately call write_code_file.""")

    def invoke(self, state: MessageState):
        response = self.agent.invoke([self.systemPrompt] + list(state["messages"]))
        print(response)
        return response


