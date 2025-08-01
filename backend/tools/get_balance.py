
"""
Professional tool for querying CELO and ERC-20 token balance of a given address.
Designed for extensibility and integration with agent nodes.
"""

from utils.celo import get_balance


def get_balance_tool(address: str) -> str:
    """
    Query the balance of a given address and return a formatted string.
    Args:
        address: The address to query
    Returns:
        str: Formatted balance string
    """
    # Use the provided address if available, otherwise use the default address
    default_address = "0xf194afdf50b03e69bd7d057c1aa9e10c9954e4c9"
    query_address = address if address else default_address
    balance = get_balance(query_address)
    # Return only the CELO native balance
    return balance['celo_balance']
