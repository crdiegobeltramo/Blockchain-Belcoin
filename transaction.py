import hashlib
import json
import time
from typing import List, Dict, Optional
from ecdsa import SigningKey, VerifyingKey, SECP256k1
import base58

class TransactionInput:
    """Representa una entrada de transacción (UTXO)."""
    
    def __init__(self, tx_hash: str, output_index: int, signature: str = "", public_key: str = ""):
        self.tx_hash = tx_hash
        self.output_index = output_index
        self.signature = signature
        self.public_key = public_key
    
    def to_dict(self) -> dict:
        return {
            'tx_hash': self.tx_hash,
            'output_index': self.output_index,
            'signature': self.signature,
            'public_key': self.public_key
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'TransactionInput':
        return cls(
            tx_hash=data['tx_hash'],
            output_index=data['output_index'],
            signature=data['signature'],
            public_key=data['public_key']
        )

class TransactionOutput:
    """Representa una salida de transacción."""
    
    def __init__(self, address: str, amount: float, output_index: int):
        self.address = address
        self.amount = amount
        self.output_index = output_index
    
    def to_dict(self) -> dict:
        return {
            'address': self.address,
            'amount': self.amount,
            'output_index': self.output_index
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'TransactionOutput':
        return cls(
            address=data['address'],
            amount=data['amount'],
            output_index=data['output_index']
        )

class Transaction:
    """
    Clase que representa una transacción en la blockchain de Belcoin.
    Sigue la estructura estándar de Bitcoin con entradas y salidas.
    """
    
    def __init__(self, inputs: List[TransactionInput], outputs: List[TransactionOutput], 
                 timestamp: float = None):
        self.inputs = inputs
        self.outputs = outputs
        self.timestamp = timestamp or time.time()
        self.hash = self._calculate_hash()
        self.fee = self._calculate_fee()
    
    def _calculate_hash(self) -> str:
        """Calcula el hash SHA-256 de la transacción."""
        tx_string = json.dumps({
            'inputs': [inp.to_dict() for inp in self.inputs],
            'outputs': [out.to_dict() for out in self.outputs],
            'timestamp': self.timestamp
        }, sort_keys=True)
        
        return hashlib.sha256(tx_string.encode()).hexdigest()
    
    def _calculate_fee(self) -> float:
        """Calcula la tarifa de la transacción (diferencia entre entradas y salidas)."""
        input_amount = sum(self._get_input_amounts())
        output_amount = sum(out.amount for out in self.outputs)
        return max(0, input_amount - output_amount)
    
    def _get_input_amounts(self) -> List[float]:
        """Obtiene las cantidades de las entradas (requiere acceso a UTXO set)."""
        # En una implementación real, esto consultaría el UTXO set
        # Por simplicidad, asumimos que las entradas tienen cantidades conocidas
        return [1.0] * len(self.inputs)  # Placeholder
    
    def sign(self, private_key: str) -> bool:
        """
        Firma la transacción con una clave privada.
        Retorna True si la firma fue exitosa.
        """
        try:
            # Decodificar clave privada desde base58
            private_key_bytes = base58.b58decode(private_key)
            signing_key = SigningKey.from_string(private_key_bytes, curve=SECP256k1)
            
            # Firmar el hash de la transacción
            signature = signing_key.sign(self.hash.encode())
            signature_b58 = base58.b58encode(signature).decode()
            
            # Asignar la firma a la primera entrada (asumiendo que es la del remitente)
            if self.inputs:
                self.inputs[0].signature = signature_b58
                # También asignar la clave pública correspondiente
                verifying_key = signing_key.get_verifying_key()
                public_key_b58 = base58.b58encode(verifying_key.to_string()).decode()
                self.inputs[0].public_key = public_key_b58
            
            return True
        except Exception as e:
            print(f"Error al firmar la transacción: {e}")
            return False
    
    def verify_signature(self) -> bool:
        """
        Verifica la firma de la transacción.
        Retorna True si la firma es válida.
        """
        try:
            if not self.inputs or not self.inputs[0].signature:
                return False
            
            # Obtener la clave pública y firma
            public_key_b58 = self.inputs[0].public_key
            signature_b58 = self.inputs[0].signature
            
            # Decodificar desde base58
            public_key_bytes = base58.b58decode(public_key_b58)
            signature_bytes = base58.b58decode(signature_b58)
            
            # Crear clave de verificación
            verifying_key = VerifyingKey.from_string(public_key_bytes, curve=SECP256k1)
            
            # Verificar la firma
            return verifying_key.verify(signature_bytes, self.hash.encode())
        except Exception as e:
            print(f"Error al verificar la firma: {e}")
            return False
    
    def is_coinbase(self) -> bool:
        """Verifica si es una transacción coinbase (sin entradas)."""
        return len(self.inputs) == 0
    
    def to_dict(self) -> dict:
        """Convierte la transacción a un diccionario para serialización."""
        return {
            'hash': self.hash,
            'inputs': [inp.to_dict() for inp in self.inputs],
            'outputs': [out.to_dict() for out in self.outputs],
            'timestamp': self.timestamp,
            'fee': self.fee
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Transaction':
        """Crea una transacción desde un diccionario."""
        inputs = [TransactionInput.from_dict(inp) for inp in data['inputs']]
        outputs = [TransactionOutput.from_dict(out) for out in data['outputs']]
        
        tx = cls(inputs=inputs, outputs=outputs, timestamp=data['timestamp'])
        tx.hash = data['hash']
        tx.fee = data.get('fee', 0)
        return tx
    
    @classmethod
    def create_coinbase(cls, miner_address: str, amount: float, block_height: int) -> 'Transaction':
        """Crea una transacción coinbase para recompensar al minero."""
        # La transacción coinbase no tiene entradas
        output = TransactionOutput(miner_address, amount, 0)
        tx = cls(inputs=[], outputs=[output])
        
        # Agregar datos especiales para coinbase
        tx.coinbase_data = f"Belcoin Block #{block_height} - {time.time()}"
        return tx
    
    def __str__(self) -> str:
        return f"Transaction {self.hash[:10]}... - Fee: {self.fee:.8f} BTC"
    
    def __repr__(self) -> str:
        return self.__str__()
