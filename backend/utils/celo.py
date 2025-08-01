"""
Professional Celo blockchain utilities for Alfajores testnet.
Handles RPC connections, balance queries, and ERC-20 token transfers.
Designed for extensibility and integration with agent tools and nodes.
"""

import os
from typing import Optional
from web3 import Web3
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class CeloConnection:
    """
    Manages connection to Celo blockchain via RPC endpoint.
    Provides utilities for balance queries and token transfers.
    """
    
    def __init__(self):
        """Initialize connection to Celo RPC endpoint."""
        from dotenv import load_dotenv
        load_dotenv()
        self.rpc_url = os.getenv("CELO_RPC_URL")
        self.private_key = os.getenv("PRIVATE_KEY")
        self.public_address = os.getenv("PUBLIC_ADDRESS")
        self.erc20_contract_address = os.getenv("ERC20_CONTRACT_ADDRESS")
        
        if not self.rpc_url:
            raise ValueError("CELO_RPC_URL environment variable is required")
        
        # Initialize Web3 connection
        self.w3 = Web3(Web3.HTTPProvider(self.rpc_url))
        
        # Verify connection
        if not self.w3.is_connected():
            raise ConnectionError(f"Failed to connect to Celo RPC at {self.rpc_url}")
    
    def is_connected(self) -> bool:
        """Check if connection to Celo RPC is active."""
        return self.w3.is_connected()
    
    def get_latest_block(self) -> int:
        """Get the latest block number from the Celo network."""
        return self.w3.eth.block_number
    
    def get_chain_id(self) -> int:
        """Get the chain ID (should be 44787 for Alfajores)."""
        return self.w3.eth.chain_id
    
    def get_balance(self, address: str) -> dict:
        """
        Get CELO and ERC-20 token balance for a given address.
        
        Args:
            address: Ethereum/Celo address to query
            
        Returns:
            dict: Contains CELO balance and ERC-20 token balance
        """
        try:
            # Validate address format
            if not self.w3.is_address(address):
                raise ValueError(f"Invalid address format: {address}")
            
            # Convert to checksum address
            checksum_address = self.w3.to_checksum_address(address)
            
            # Get CELO balance (native token)
            celo_balance_wei = self.w3.eth.get_balance(checksum_address)
            celo_balance = self.w3.from_wei(celo_balance_wei, 'ether')
            
            result = {
                "address": checksum_address,
                "celo_balance": float(celo_balance),
                "celo_balance_wei": celo_balance_wei,
                "erc20_balance": 0.0,
                "erc20_balance_wei": 0
            }
            
            # Get ERC-20 token balance if contract address is configured
            if self.erc20_contract_address:
                try:
                    erc20_balance_wei = self._get_erc20_balance(checksum_address)
                    # Assuming 18 decimals for ERC-20 token (standard)
                    erc20_balance = erc20_balance_wei / (10 ** 18)
                    
                    result.update({
                        "erc20_balance": float(erc20_balance),
                        "erc20_balance_wei": erc20_balance_wei
                    })
                except Exception as e:
                    print(f"Warning: Could not fetch ERC-20 balance: {e}")
            
            return result
            
        except Exception as e:
            raise Exception(f"Failed to get balance for {address}: {str(e)}")
    
    def _get_erc20_balance(self, address: str) -> int:
        """
        Get ERC-20 token balance using contract call.
        
        Args:
            address: Address to query balance for
            
        Returns:
            int: Token balance in wei
        """
        # ERC-20 balanceOf function signature
        balance_of_signature = "0x70a08231"
        
        # Encode address parameter (remove 0x and pad to 32 bytes)
        encoded_address = address[2:].lower().zfill(64)
        
        # Build contract call data
        call_data = balance_of_signature + encoded_address
        
        # Make contract call
        result = self.w3.eth.call({
            'to': self.erc20_contract_address,
            'data': call_data
        })
        
        # Convert result to integer
        return int(result.hex(), 16)
    
    def send_erc20(self, to: str, amount: float) -> dict:
        """
        Send ERC-20 tokens to a specified address.
        
        Args:
            to: Recipient address
            amount: Amount of tokens to send (in human readable format)
            
        Returns:
            dict: Transaction details including hash and status
        """
        try:
            # Validate required configuration
            if not self.private_key:
                raise ValueError("PRIVATE_KEY environment variable is required for transactions")
            
            if not self.erc20_contract_address:
                raise ValueError("ERC20_CONTRACT_ADDRESS environment variable is required")
            
            if not self.public_address:
                raise ValueError("PUBLIC_ADDRESS environment variable is required")
            
            # Validate recipient address
            if not self.w3.is_address(to):
                raise ValueError(f"Invalid recipient address: {to}")
            
            # Convert addresses to checksum format
            to_address = self.w3.to_checksum_address(to)
            from_address = self.w3.to_checksum_address(self.public_address)
            
            # Convert amount to wei (assuming 18 decimals)
            amount_wei = int(amount * (10 ** 18))
            
            # Build ERC-20 transfer transaction data
            transfer_data = self._build_erc20_transfer_data(to_address, amount_wei)
            
            # Get current nonce
            nonce = self.w3.eth.get_transaction_count(from_address)
            
            # Build transaction
            transaction = {
                'to': self.erc20_contract_address,
                'value': 0,  # No CELO being sent, only ERC-20 tokens
                'gas': 100000,  # Gas limit for ERC-20 transfer
                'gasPrice': self.w3.eth.gas_price,
                'nonce': nonce,
                'data': transfer_data,
                'chainId': self.get_chain_id()
            }
            
            # Sign transaction
            signed_txn = self.w3.eth.account.sign_transaction(transaction, self.private_key)
            
            # Send transaction
            tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
            
            # Wait for transaction receipt
            tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
            
            return {
                "transaction_hash": tx_hash.hex(),
                "block_number": tx_receipt.blockNumber,
                "gas_used": tx_receipt.gasUsed,
                "status": "success" if tx_receipt.status == 1 else "failed",
                "from_address": from_address,
                "to_address": to_address,
                "amount": amount,
                "amount_wei": amount_wei
            }
            
        except Exception as e:
            raise Exception(f"Failed to send ERC-20 tokens: {str(e)}")
    
    def _build_erc20_transfer_data(self, to_address: str, amount_wei: int) -> str:
        """
        Build transaction data for ERC-20 transfer function call.
        
        Args:
            to_address: Recipient address
            amount_wei: Amount in wei
            
        Returns:
            str: Encoded transaction data
        """
        # ERC-20 transfer function signature: transfer(address,uint256)
        transfer_signature = "0xa9059cbb"
        
        # Encode recipient address (remove 0x and pad to 32 bytes)
        encoded_to = to_address[2:].lower().zfill(64)
        
        # Encode amount (convert to hex and pad to 32 bytes)
        encoded_amount = hex(amount_wei)[2:].zfill(64)
        
        # Combine all parts
        return transfer_signature + encoded_to + encoded_amount
    
    def send_celo(self, to: str, amount: float) -> dict:
        """
        Send native CELO tokens to a specified address.
        
        Args:
            to: Recipient address
            amount: Amount of CELO to send (in ether)
            
        Returns:
            dict: Transaction details including hash and status
        """
        try:
            if not self.private_key:
                raise ValueError("PRIVATE_KEY environment variable is required for transactions")
            if not self.public_address:
                raise ValueError("PUBLIC_ADDRESS environment variable is required")
            if not self.w3.is_address(to):
                raise ValueError(f"Invalid recipient address: {to}")
            to_address = self.w3.to_checksum_address(to)
            from_address = self.w3.to_checksum_address(self.public_address)
            amount_wei = self.w3.to_wei(amount, 'ether')
            nonce = self.w3.eth.get_transaction_count(from_address)
            transaction = {
                'to': to_address,
                'value': amount_wei,
                'gas': 21000,
                'gasPrice': self.w3.eth.gas_price,
                'nonce': nonce,
                'chainId': self.get_chain_id()
            }
            signed_txn = self.w3.eth.account.sign_transaction(transaction, self.private_key)
            tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
            tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
            return {
                "transaction_hash": tx_hash.hex(),
                "block_number": tx_receipt.blockNumber,
                "gas_used": tx_receipt.gasUsed,
                "status": "success" if tx_receipt.status == 1 else "failed",
                "from_address": from_address,
                "to_address": to_address,
                "amount": amount,
                "amount_wei": amount_wei
            }
        except Exception as e:
            raise Exception(f"Failed to send CELO: {str(e)}")


# Helper function for native CELO transfer

def send_celo(to: str, amount: float) -> dict:
    """
    Send native CELO tokens using the global connection.
    
    Args:
        to: Recipient address
        amount: Amount to send (in ether)
        
    Returns:
        dict: Transaction details
    """
    return celo_connection.send_celo(to, amount)


# Helper functions for external use
def get_balance(address: str) -> dict:
    """
    Get balance for an address using the global connection.
    
    Args:
        address: Address to query
        
    Returns:
        dict: Balance information
    """
    return celo_connection.get_balance(address)


def send_erc20(to: str, amount: float) -> dict:
    """
    Send ERC-20 tokens using the global connection.
    
    Args:
        to: Recipient address
        amount: Amount to send
        
    Returns:
        dict: Transaction details
    """
    return celo_connection.send_erc20(to, amount)


# Global connection instance
celo_connection = CeloConnection()
