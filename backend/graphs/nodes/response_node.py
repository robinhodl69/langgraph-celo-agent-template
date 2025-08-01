"""
Node responsible for constructing the final response for the user.
Prefers tool messages, falls back to assistant messages.
"""
from typing import Dict, Any

def response_node(state: Dict[str, Any]) -> str:
    # Prefer state['response'] if available
    if "response" in state and state["response"]:
        return state["response"]
    # Otherwise, prefer the latest tool message, then assistant message
    messages = state.get("messages", [])
    for msg in reversed(messages):
        if msg["role"] == "tool":
            return msg["content"]
    for msg in reversed(messages):
        if msg["role"] == "assistant":
            return msg["content"]
    return "No response available."
