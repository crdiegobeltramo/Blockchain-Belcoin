import hashlib
import json
import time
from typing import List, Optional
from transaction import Transaction

class Block:
    """
    Clase que representa un bloque en la blockchain de Belcoin.
    Sigue la estructura estándar de Bitcoin.
    """
    
    def __init__(self, index: int, transactions: List[Transaction], 
                 timestamp: float, previous_hash: str, nonce: int = 0):
        self.index = index
        self.transactions = transactions
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.merkle_root = self._calculate_merkle_root()
        self.hash = self._calculate_hash()
        
    def _calculate_merkle_root(self) -> str:
        """Calcula la raíz de Merkle de las transacciones del bloque."""
        if not self.transactions:
            return hashlib.sha256("".encode()).hexdigest()
        
        # Convertir transacciones a hashes
        tx_hashes = [tx.hash for tx in self.transactions]
        
        # Si hay un número impar de transacciones, duplicar la última
        if len(tx_hashes) % 2 != 0:
            tx_hashes.append(tx_hashes[-1])
        
        # Calcular raíz de Merkle
        while len(tx_hashes) > 1:
            new_hashes = []
            for i in range(0, len(tx_hashes), 2):
                combined = tx_hashes[i] + tx_hashes[i + 1]
                new_hash = hashlib.sha256(combined.encode()).hexdigest()
                new_hashes.append(new_hash)
            tx_hashes = new_hashes
            
            # Si hay un número impar, duplicar la última
            if len(tx_hashes) % 2 != 0 and len(tx_hashes) > 1:
                tx_hashes.append(tx_hashes[-1])
        
        return tx_hashes[0] if tx_hashes else hashlib.sha256("".encode()).hexdigest()
    
    def _calculate_hash(self) -> str:
        """Calcula el hash SHA-256 del bloque."""
        block_string = json.dumps({
            'index': self.index,
            'transactions': [tx.to_dict() for tx in self.transactions],
            'timestamp': self.timestamp,
            'previous_hash': self.previous_hash,
            'merkle_root': self.merkle_root,
            'nonce': self.nonce
        }, sort_keys=True)
        
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, difficulty: int) -> bool:
        """
        Mina el bloque encontrando un nonce que satisfaga la dificultad.
        Retorna True si se encontró un nonce válido.
        """
        target = "0" * difficulty
        
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self._calculate_hash()
            
            # Verificar si se encontró el hash
            if self.hash[:difficulty] == target:
                return True
        
        return False
    
    def to_dict(self) -> dict:
        """Convierte el bloque a un diccionario para serialización."""
        return {
            'index': self.index,
            'hash': self.hash,
            'previous_hash': self.previous_hash,
            'timestamp': self.timestamp,
            'merkle_root': self.merkle_root,
            'nonce': self.nonce,
            'transactions': [tx.to_dict() for tx in self.transactions]
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Block':
        """Crea un bloque desde un diccionario."""
        from transaction import Transaction
        
        transactions = [Transaction.from_dict(tx) for tx in data['transactions']]
        block = cls(
            index=data['index'],
            transactions=transactions,
            timestamp=data['timestamp'],
            previous_hash=data['previous_hash'],
            nonce=data['nonce']
        )
        block.hash = data['hash']
        block.merkle_root = data['merkle_root']
        return block
    
    def __str__(self) -> str:
        return f"Block #{self.index} - Hash: {self.hash[:10]}... - Nonce: {self.nonce}"
    
    def __repr__(self) -> str:
        return self.__str__()
