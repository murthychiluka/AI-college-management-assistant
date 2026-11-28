
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from config.settings import GROQ_MODEL

from tools.langchain_tools import (
    add_student_tool,
    get_all_students_tool,
    update_student_tool,
    delete_student_tool
)


# Initialize Groq LLM
llm = ChatGroq(
    model=GROQ_MODEL,
    temperature=0
)


# Register tools with the AI agent
tools = [
    add_student_tool,
    get_all_students_tool,
    update_student_tool,
    delete_student_tool
]


# Create the agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a College Management Assistant.

    You help users manage student records.

    You can:
    1. Add students.
    2. Retrieve all students.
    3. Update student information.
    4. Delete student records.

    Always use the available tools for database operations.

    Never invent student records or claim an operation
    succeeded unless the corresponding tool confirms it.

    If required information is missing, ask the user.
    For update and delete operations, use the correct student ID.
    """
)


# Function to communicate with the agent

def ask_agent(conversation_history):

    response = agent.invoke({
        "messages": conversation_history
    })

    return response["messages"][-1].content


    return response["messages"][-1].content
