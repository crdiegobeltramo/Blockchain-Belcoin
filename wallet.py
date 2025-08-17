import hashlib
import base58
import json
import os
from typing import Tuple, Optional
from ecdsa import SigningKey, VerifyingKey, SECP256k1
from transaction import Transaction, TransactionInput, TransactionOutput

class Wallet:
    """
    Clase que representa un wallet en la blockchain de Belcoin.
    Genera y gestiona pares de claves pública/privada usando ECDSA.
    """
    
    def __init__(self, private_key: str = None):
        if private_key:
            self.private_key = private_key
            self.signing_key = SigningKey.from_string(
                base58.b58decode(private_key), 
                curve=SECP256k1
            )
        else:
            # Generar nuevo par de claves
            self.signing_key = SigningKey.generate(curve=SECP256k1)
            self.private_key = base58.b58encode(
                self.signing_key.to_string()
            ).decode()
        
        # Obtener clave pública
        self.verifying_key = self.signing_key.get_verifying_key()
        self.public_key = base58.b58encode(
            self.verifying_key.to_string()
        ).decode()
        
        # Generar dirección (hash de la clave pública)
        self.address = self._generate_address()
        
        # Balance del wallet
        self.balance = 0.0
        self.utxos = []  # Unspent Transaction Outputs
    
    def _generate_address(self) -> str:
        """Genera la dirección del wallet (hash de la clave pública)."""
        # Hash de la clave pública
        public_key_hash = hashlib.sha256(
            self.public_key.encode()
        ).hexdigest()
        
        # Agregar checksum y codificar en base58
        version = "00"  # Versión para direcciones principales de Bitcoin
        checksum = hashlib.sha256(
            hashlib.sha256(
                (version + public_key_hash).encode()
            ).digest()
        ).hexdigest()[:8]
        
        address_hex = version + public_key_hash + checksum
        address_bytes = bytes.fromhex(address_hex)
        
        return base58.b58encode(address_bytes).decode()
    
    def get_balance(self) -> float:
        """Retorna el balance actual del wallet."""
        return self.balance
    
    def update_balance(self, new_balance: float):
        """Actualiza el balance del wallet."""
        self.balance = new_balance
    
    def add_utxo(self, utxo: dict):
        """Agrega un UTXO al wallet."""
        self.utxos.append(utxo)
        self._recalculate_balance()
    
    def spend_utxo(self, tx_hash: str, output_index: int):
        """Gasta un UTXO del wallet."""
        self.utxos = [utxo for utxo in self.utxos 
                      if not (utxo['tx_hash'] == tx_hash and utxo['output_index'] == output_index)]
        self._recalculate_balance()
    
    def _recalculate_balance(self):
        """Recalcula el balance basado en los UTXOs disponibles."""
        self.balance = sum(utxo['amount'] for utxo in self.utxos)
    
    def create_transaction(self, recipient_address: str, amount: float, 
                          fee: float = 0.0001) -> Optional[Transaction]:
        """
        Crea una nueva transacción.
        Retorna la transacción si es exitosa, None en caso contrario.
        """
        total_needed = amount + fee
        
        if self.balance < total_needed:
            print(f"Balance insuficiente. Necesario: {total_needed}, Disponible: {self.balance}")
            return None
        
        # Seleccionar UTXOs para gastar
        selected_utxos = self._select_utxos(total_needed)
        if not selected_utxos:
            print("No hay suficientes UTXOs para crear la transacción")
            return None
        
        # Crear entradas de transacción
        inputs = []
        total_input = 0
        
        for utxo in selected_utxos:
            input_tx = TransactionInput(
                tx_hash=utxo['tx_hash'],
                output_index=utxo['output_index'],
                public_key=self.public_key
            )
            inputs.append(input_tx)
            total_input += utxo['amount']
        
        # Crear salidas de transacción
        outputs = []
        
        # Salida para el destinatario
        recipient_output = TransactionOutput(recipient_address, amount, 0)
        outputs.append(recipient_output)
        
        # Salida de cambio (si hay)
        change_amount = total_input - amount - fee
        if change_amount > 0.00001:  # Solo si el cambio es significativo
            change_output = TransactionOutput(self.address, change_amount, 1)
            outputs.append(change_output)
        
        # Crear la transacción
        transaction = Transaction(inputs=inputs, outputs=outputs)
        
        # Firmar la transacción
        if transaction.sign(self.private_key):
            # Actualizar UTXOs del wallet
            for utxo in selected_utxos:
                self.spend_utxo(utxo['tx_hash'], utxo['output_index'])
            
            return transaction
        else:
            print("Error al firmar la transacción")
            return None
    
    def _select_utxos(self, amount_needed: float) -> list:
        """
        Selecciona UTXOs para gastar usando el algoritmo de selección de Bitcoin.
        Implementa una estrategia simple de selección.
        """
        # Ordenar UTXOs por valor (mayor a menor)
        sorted_utxos = sorted(self.utxos, key=lambda x: x['amount'], reverse=True)
        
        selected_utxos = []
        total_selected = 0
        
        for utxo in sorted_utxos:
            if total_selected >= amount_needed:
                break
            
            selected_utxos.append(utxo)
            total_selected += utxo['amount']
        
        return selected_utxos
    
    def export_private_key(self) -> str:
        """Exporta la clave privada en formato WIF (Wallet Import Format)."""
        return self.private_key
    
    def export_public_key(self) -> str:
        """Exporta la clave pública."""
        return self.public_key
    
    def get_address(self) -> str:
        """Retorna la dirección del wallet."""
        return self.address
    
    def to_dict(self) -> dict:
        """Convierte el wallet a un diccionario para serialización."""
        return {
            'address': self.address,
            'public_key': self.public_key,
            'balance': self.balance,
            'utxos': self.utxos
        }
    
    @classmethod
    def from_private_key(cls, private_key: str) -> 'Wallet':
        """Crea un wallet desde una clave privada existente."""
        return cls(private_key=private_key)
    
    @classmethod
    def create_new(cls) -> 'Wallet':
        """Crea un nuevo wallet con un par de claves generado."""
        return cls()
    
    def __str__(self) -> str:
        return f"Wallet {self.address[:10]}... - Balance: {self.balance:.8f} BTC"
    
    def __repr__(self) -> str:
        return self.__str__()

class WalletManager:
    """Gestiona múltiples wallets."""
    
    def __init__(self):
        self.wallets = {}
        self.default_wallet = None
    
    def create_wallet(self, name: str = None) -> Wallet:
        """Crea un nuevo wallet."""
        wallet = Wallet.create_new()
        wallet_name = name or f"wallet_{len(self.wallets)}"
        self.wallets[wallet_name] = wallet
        
        if not self.default_wallet:
            self.default_wallet = wallet_name
        
        return wallet
    
    def import_wallet(self, private_key: str, name: str = None) -> Wallet:
        """Importa un wallet desde una clave privada."""
        wallet = Wallet.from_private_key(private_key)
        wallet_name = name or f"wallet_{len(self.wallets)}"
        self.wallets[wallet_name] = wallet
        
        if not self.default_wallet:
            self.default_wallet = wallet_name
        
        return wallet
    
    def get_wallet(self, name: str = None) -> Optional[Wallet]:
        """Obtiene un wallet por nombre o el default."""
        wallet_name = name or self.default_wallet
        return self.wallets.get(wallet_name)
    
    def list_wallets(self) -> list:
        """Lista todos los wallets."""
        return [(name, wallet) for name, wallet in self.wallets.items()]
    
    def set_default_wallet(self, name: str):
        """Establece el wallet por defecto."""
        if name in self.wallets:
            self.default_wallet = name
