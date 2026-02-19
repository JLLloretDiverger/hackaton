"""
Reusable ADK before-agent callbacks for the documentation pipeline.

How it works
------------
Each documentation agent is given a `before_agent_callback`. Before the ADK
framework sends a prompt to the LLM, it calls this function first.

- If the agent's output already exists in session state (pre-populated from
  disk by main.py), the callback returns that existing content immediately
  and the LLM call is **skipped entirely**.
- If the output does not exist in state yet, the callback returns `None`,
  which tells ADK to proceed normally and run the agent.
"""

from typing import Optional

from google.adk.agents.callback_context import CallbackContext
from google.genai import types


def make_cache_callback(output_key: str):
    """
    Factory that returns a before_agent_callback bound to a specific output_key.

    Args:
        output_key: The session state key this agent writes its result to.

    Returns:
        A callback function compatible with LlmAgent.before_agent_callback.
    """

    def _skip_if_cached(callback_context: CallbackContext) -> Optional[types.Content]:
        if output_key in callback_context.state:
            cached = callback_context.state[output_key]
            print(f"  ⏭  [{callback_context.agent_name}] skipped — output already exists")
            # Returning Content short-circuits the agent; ADK uses this as its response.
            return types.Content(role="model", parts=[types.Part(text=cached)])
        return None  # proceed normally

    return _skip_if_cached
