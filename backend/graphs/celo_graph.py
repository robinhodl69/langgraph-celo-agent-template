
"""
LangGraph Celo agent graph: input node, LLM node, and modular imports.
"""
from typing import Dict, Any
from graphs.nodes.response_node import response_node
from graphs.nodes.balance_node import get_balance_node
from graphs.nodes.transfer_node import transfer_token_node
from graphs.nodes.public_address_node import get_public_address_node
from graphs.router.intent_router import tool_router_node

from typing import Dict, Any

# Input node: receives the user message and initializes/updates the agent state


def input_node(message: str, state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Receives a user message and updates the agent state accordingly.
    Args:
        message: The incoming user message (string)
        state: The current agent state (dict)
    Returns:
        Dict[str, Any]: Updated state with the new message appended
    """
    state["messages"].append({"role": "user", "content": message})
    state["last_action"] = "received_input"
    return state

# LLM node: invokes Anthropic or OpenAI based on configuration
import os
from agent_config import SYSTEM_PROMPT

def llm_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Invokes the selected LLM provider (Anthropic or OpenAI) with the current state messages.
    Args:
        state: The current agent state (dict)
    Returns:
        Dict[str, Any]: Updated state with LLM response appended
    """
    ai_provider = os.getenv("AI_PROVIDER", "anthropic").lower()
    messages = state.get("messages", [])
    response = None

    # Professional agent routing: handle balance and transfer actions locally
    tool_action = state.get("tool_action", "none")

    if tool_action == "balance":
        # Handle balance queries with local tool, do not call LLM
        result = get_balance_node(state)
        # Asegura que la respuesta del nodo se agregue al estado
        state["response"] = result.get("response", "No response available.")
        return state
    elif tool_action == "transfer":
        result = transfer_token_node(state)
        state["response"] = result.get("response", "No response available.")
        return state
    elif tool_action == "get_public_address":
        result = get_public_address_node(state)
        state["response"] = result.get("response", "No response available.")
        return state

    # For general queries, call the selected LLM provider with agent personality
    system_message = {"role": "system", "content": SYSTEM_PROMPT}
    user_messages = [msg for msg in messages if msg["role"] == "user"]
    llm_messages = [system_message] + user_messages
    if ai_provider == "anthropic":
        try:
            import requests
            import logging
            api_key = os.getenv("ANTHROPIC_API_KEY")
            url = "https://api.anthropic.com/v1/messages"
            user_prompt = "\n\n".join([msg["content"] for msg in user_messages])
            payload = {
                "model": "claude-3-opus-20240229",
                "max_tokens": 256,
                "system": SYSTEM_PROMPT,
                "messages": [
                    {"role": "user", "content": user_prompt}
                ]
            }
            headers = {
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json"
            }
            r = requests.post(url, json=payload, headers=headers, timeout=30)
            try:
                r.raise_for_status()
            except Exception as e:
                logging.error(f"Anthropic REST error: {e}\nResponse: {r.text}")
                response = f"Anthropic REST error: {str(e)}. Response: {r.text}"
                state["response"] = response
                return state
            completion = r.json()
            print(f"Anthropic response JSON: {completion}")
            # Try to extract the correct field for the response
            if "content" in completion and completion["content"]:
                response = completion["content"][0].get("text", "No response available.")
            else:
                response = "No response available."
            state["response"] = response
            return state
        except Exception as e:
            logging.error(f"Anthropic REST error: {e}")
            response = f"Anthropic REST error: {str(e)}."
    elif ai_provider == "openai":
        try:
            import openai
            openai.api_key = os.getenv("OPENAI_API_KEY")
            prompt = "\n\n".join([msg["content"] for msg in user_messages])
            completion = openai.ChatCompletion.create(
                model="gpt-4",
                messages=[system_message] + [{"role": "user", "content": prompt}],
                max_tokens=256
            )
            response = completion.choices[0].message["content"]
        except Exception as e:
            response = f"OpenAI error: {str(e)}"
    elif ai_provider == "grok":
        grok_api_key = os.getenv("GROK_API_KEY")
        prompt = "\n\n".join([msg["content"] for msg in user_messages])
        response = "Grok integration is not yet implemented."
    else:
        response = f"Unsupported AI provider: {ai_provider}"
    # Add the response to the state before returning
    state["response"] = response if response else "No response available."
    return state
"""
LangGraph graph definition for Celo agent.
Provides input_node and LLM node, and imports modular nodes and router.
"""
from typing import Dict, Any

from graphs.nodes.response_node import response_node
from graphs.nodes.balance_node import get_balance_node
from graphs.nodes.transfer_node import transfer_token_node
from graphs.nodes.public_address_node import get_public_address_node
from graphs.router.intent_router import tool_router_node

