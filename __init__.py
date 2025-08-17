"""
Belcoin Blockchain - A Bitcoin-like blockchain implementation in Python

This package provides a complete blockchain implementation with:
- Block creation and mining
- Transaction handling with UTXO model
- Wallet management with ECDSA signatures
- P2P network communication
- REST API for interaction
- Proof of Work consensus mechanism

Author: Belcoin Team
Version: 1.0.0
License: MIT
"""

__version__ = "1.0.0"
__author__ = "Belcoin Team"
__license__ = "MIT"

# Import main classes for easy access
from .block import Block
from .transaction import Transaction, TransactionInput, TransactionOutput
from .wallet import Wallet, WalletManager
from .blockchain import Blockchain
from .miner import Miner, MiningPool
from .network import NetworkNode, NetworkManager
from .api import BelcoinAPI

__all__ = [
    "Block",
    "Transaction", 
    "TransactionInput",
    "TransactionOutput",
    "Wallet",
    "WalletManager",
    "Blockchain",
    "Miner",
    "MiningPool",
    "NetworkNode",
    "NetworkManager",
    "BelcoinAPI",
]
