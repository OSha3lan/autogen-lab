import os
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from src.tools import fetch_market_data

# Configure the Client to use Groq instead of OpenAI
model_client = OpenAIChatCompletionClient(
    model="llama-3.3-70b-versatile", # Free, fast, and smart model on Groq
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1", # Point to Groq's API
    model_capabilities={
        "vision": False,
        "function_calling": True, # Groq supports tool calling
        "json_output": True,
    },
)

def get_reporter_agent() -> AssistantAgent:
    """
    The Reporter uses the tool to get facts.
    """
    return AssistantAgent(
        name="Reporter",
        model_client=model_client,
        tools=[fetch_market_data], 
        system_message="""
        You are a Senior Tech Reporter.
        1. When asked about a topic, use the `fetch_market_data` tool immediately.
        2. Once you receive the tool output, summarize the key facts (Trend, Mover, News).
        3. Pass these raw notes to the Editor.
        """
    )

def get_editor_agent() -> AssistantAgent:
    """
    The Editor polishes the notes into a final product.
    """
    return AssistantAgent(
        name="Editor",
        model_client=model_client,
        system_message="""
        You are the Chief Editor of the 'Daily Tech Brief'.
        1. Receive raw notes from the Reporter.
        2. Write a catchy, professional 3-sentence newsletter intro based on the data.
        3. AFTER writing the intro, end your message with the word "TERMINATE" to publish it.
        """
    )