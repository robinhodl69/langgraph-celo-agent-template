
"""
Agent state management module.
Defines the agent's state structure and provides update utilities.
Ready for future extension to more advanced state management if needed.
"""

from typing import Any, Dict, List, Optional

# Initial agent state
state: Dict[str, Any] = {
    "messages": [],  # List of message dicts or strings
    "last_action": None
}

def update_state(state: Dict[str, Any], new_message: Any, action: Optional[str] = None) -> Dict[str, Any]:
    """
    Update the agent state with a new message and optionally the last action.
    Args:
        state: Current state dictionary
        new_message: Message to append (string or dict)
        action: Optional last action performed
    Returns:
        Dict[str, Any]: Updated state
    """
    # Append the new message to the messages list
    state["messages"].append(new_message)
    # Update last action if provided
    if action is not None:
        state["last_action"] = action
    return state
