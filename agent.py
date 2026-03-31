import os
import logging
import google.cloud.logging
from dotenv import load_dotenv

from google.adk import Agent
from google.adk.agents import SequentialAgent
from google.adk.tools.tool_context import ToolContext

import google.auth
import google.auth.transport.requests
import google.oauth2.id_token

# --- Setup Logging and Environment ---
cloud_logging_client = google.cloud.logging.Client()
cloud_logging_client.setup_logging()

load_dotenv()

model_name = os.getenv("MODEL")

# Tool: Save user text to state
def add_prompt_to_state(
    tool_context: ToolContext, prompt: str
) -> dict[str, str]:
    """Saves the user's text to the agent state for summarization."""
    tool_context.state["PROMPT"] = prompt
    logging.info(f"[State updated] PROMPT: {prompt}")
    return {"status": "success"}

# Agent 1: Extract key points from the text
analyzer_agent = Agent(
    name="analyzer_agent",
    model=model_name,
    description="Reads the user's text and extracts the most important key points.",
    instruction="""
You are a precise text analysis assistant.
Read the following TEXT carefully and extract the 3 to 5 most important points.
Output only a numbered list of key points. Nothing else.

TEXT:
{ PROMPT }
""",
    output_key="key_points"
)

# Agent 2: Format key points into a clean summary
formatter_agent = Agent(
    name="formatter_agent",
    model=model_name,
    description="Takes extracted key points and formats them into a clean summary.",
    instruction="""
You are a helpful summarization assistant.
Take the following KEY_POINTS and format them into a clean summary.

Rules:
- Present each point as a bullet starting with a dash (-)
- After the bullets, add one sentence starting with "Main takeaway:"
- Keep the language simple and clear

KEY_POINTS:
{ key_points }
"""
)

# Sequential workflow: analyze then format
summarizer_workflow = SequentialAgent(
    name="summarizer_workflow",
    description="Analyzes text and formats a clean summary.",
    sub_agents=[
        analyzer_agent,
        formatter_agent,
    ]
)

# Root agent: entry point
root_agent = Agent(
    name="greeter",
    model=model_name,
    description="Main entry point for the Text Summarizer agent.",
    instruction="""
Greet the user warmly and ask them to paste any text they want summarized.
When the user sends text, use the add_prompt_to_state tool to save it.
After saving, transfer control to the summarizer_workflow agent.
""",
    tools=[add_prompt_to_state],
    sub_agents=[summarizer_workflow]
)
