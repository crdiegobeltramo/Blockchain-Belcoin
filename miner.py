import time
import threading
from typing import Optional, Callable
from blockchain import Blockchain
from wallet import Wallet
from block import Block
from transaction import Transaction

class Miner:
    """
    Clase que implementa la minería de bloques para Belcoin.
    Usa el algoritmo Proof of Work (PoW) de Bitcoin.
    """
    
    def __init__(self, blockchain: Blockchain, wallet: Wallet):
        self.blockchain = blockchain
        self.wallet = wallet
        self.is_mining = False
        self.current_difficulty = blockchain.difficulty
        self.mining_thread = None
        self.on_block_mined_callback = None
        
        # Estadísticas de minería
        self.blocks_mined = 0
        self.total_mining_time = 0
        self.hashrate = 0
        self.start_time = time.time()
    
    def start_mining(self, on_block_mined: Callable = None):
        """
        Inicia el proceso de minería en un hilo separado.
        """
        if self.is_mining:
            print("La minería ya está en curso")
            return
        
        self.on_block_mined_callback = on_block_mined
        self.is_mining = True
        self.mining_thread = threading.Thread(target=self._mining_loop)
        self.mining_thread.daemon = True
        self.mining_thread.start()
        
        print(f"Minero iniciado para la dirección: {self.wallet.get_address()}")
    
    def stop_mining(self):
        """Detiene el proceso de minería."""
        self.is_mining = False
        if self.mining_thread:
            self.mining_thread.join()
        print("Minero detenido")
    
    def _mining_loop(self):
        """Bucle principal de minería."""
        while self.is_mining:
            try:
                # Verificar si hay transacciones pendientes
                if not self.blockchain.pending_transactions:
                    time.sleep(1)
                    continue
                
                # Intentar minar un bloque
                mined_block = self._mine_next_block()
                
                if mined_block:
                    self._on_block_mined(mined_block)
                
                # Pequeña pausa para no saturar la CPU
                time.sleep(0.1)
                
            except Exception as e:
                print(f"Error en el bucle de minería: {e}")
                time.sleep(1)
    
    def _mine_next_block(self) -> Optional[Block]:
        """
        Intenta minar el siguiente bloque.
        Retorna el bloque minado si es exitoso.
        """
        try:
            # Crear transacción coinbase para el minero
            block_reward = self.blockchain._calculate_block_reward()
            coinbase_tx = Transaction.create_coinbase(
                miner_address=self.wallet.get_address(),
                amount=block_reward,
                block_height=len(self.blockchain.chain)
            )
            
            # Seleccionar transacciones para el bloque
            selected_transactions = self.blockchain._select_transactions_for_block()
            
            # Crear el nuevo bloque
            previous_block = self.blockchain.get_latest_block()
            new_block = Block(
                index=len(self.blockchain.chain),
                transactions=[coinbase_tx] + selected_transactions,
                timestamp=time.time(),
                previous_hash=previous_block.hash,
                nonce=0
            )
            
            # Minar el bloque
            print(f"Minando bloque #{new_block.index} con dificultad {self.blockchain.difficulty}...")
            start_time = time.time()
            
            if new_block.mine_block(self.blockchain.difficulty):
                mining_time = time.time() - start_time
                self._update_mining_stats(mining_time)
                
                print(f"¡Bloque minado exitosamente en {mining_time:.2f} segundos!")
                print(f"Hash del bloque: {new_block.hash}")
                print(f"Nonce encontrado: {new_block.nonce}")
                
                return new_block
            else:
                print("No se pudo minar el bloque")
                return None
                
        except Exception as e:
            print(f"Error al minar el bloque: {e}")
            return None
    
    def _update_mining_stats(self, mining_time: float):
        """Actualiza las estadísticas de minería."""
        self.blocks_mined += 1
        self.total_mining_time += mining_time
        self.hashrate = self.blocks_mined / (self.total_mining_time / 3600)  # bloques por hora
    
    def _on_block_mined(self, block: Block):
        """Callback cuando se mina un bloque exitosamente."""
        try:
            # Agregar el bloque a la blockchain
            self.blockchain.chain.append(block)
            
            # Actualizar UTXO set
            self.blockchain._update_utxo_set(block)
            
            # Remover transacciones minadas del mempool
            for tx in block.transactions[1:]:  # Excluir transacción coinbase
                if tx in self.blockchain.pending_transactions:
                    self.blockchain.pending_transactions.remove(tx)
            
            # Ajustar dificultad si es necesario
            self.blockchain._adjust_difficulty()
            
            # Actualizar dificultad local
            self.current_difficulty = self.blockchain.difficulty
            
            # Llamar callback si existe
            if self.on_block_mined_callback:
                self.on_block_mined_callback(block)
            
            print(f"Bloque #{block.index} agregado exitosamente a la blockchain")
            
        except Exception as e:
            print(f"Error al procesar el bloque minado: {e}")
    
    def get_mining_stats(self) -> dict:
        """Retorna estadísticas de minería."""
        uptime = time.time() - self.start_time
        return {
            'is_mining': self.is_mining,
            'blocks_mined': self.blocks_mined,
            'total_mining_time': self.total_mining_time,
            'hashrate': self.hashrate,
            'uptime': uptime,
            'current_difficulty': self.current_difficulty,
            'wallet_address': self.wallet.get_address(),
            'blockchain_height': len(self.blockchain.chain),
            'pending_transactions': len(self.blockchain.pending_transactions)
        }
    
    def get_mining_status(self) -> str:
        """Retorna el estado actual de la minería."""
        if self.is_mining:
            return f"Minando activamente - Dificultad: {self.current_difficulty} - Bloques minados: {self.blocks_mined}"
        else:
            return "Minería detenida"
    
    def __str__(self) -> str:
        return f"Minero Belcoin - {self.get_mining_status()}"
    
    def __repr__(self) -> str:
        return self.__str__()

class MiningPool:
    """
    Implementación simple de un pool de minería.
    Permite que múltiples mineros trabajen en el mismo bloque.
    """
    
    def __init__(self, blockchain: Blockchain):
        self.blockchain = blockchain
        self.miners = []
        self.current_block = None
        self.is_pool_mining = False
        self.pool_thread = None
    
    def add_miner(self, miner: Miner):
        """Agrega un minero al pool."""
        self.miners.append(miner)
        print(f"Minero agregado al pool. Total de mineros: {len(self.miners)}")
    
    def remove_miner(self, miner: Miner):
        """Remueve un minero del pool."""
        if miner in self.miners:
            self.miners.remove(miner)
            print(f"Minero removido del pool. Total de mineros: {len(self.miners)}")
    
    def start_pool_mining(self):
        """Inicia la minería en pool."""
        if self.is_pool_mining:
            print("El pool ya está minando")
            return
        
        self.is_pool_mining = True
        self.pool_thread = threading.Thread(target=self._pool_mining_loop)
        self.pool_thread.daemon = True
        self.pool_thread.start()
        
        print("Pool de minería iniciado")
    
    def stop_pool_mining(self):
        """Detiene la minería en pool."""
        self.is_pool_mining = False
        if self.pool_thread:
            self.pool_thread.join()
        print("Pool de minería detenido")
    
    def _pool_mining_loop(self):
        """Bucle principal de minería en pool."""
        while self.is_pool_mining:
            try:
                # Verificar si hay transacciones pendientes
                if not self.blockchain.pending_transactions:
                    time.sleep(1)
                    continue
                
                # Crear bloque para el pool
                if not self.current_block:
                    self.current_block = self._create_pool_block()
                
                # Distribuir trabajo entre mineros
                self._distribute_work()
                
                # Verificar si algún minero encontró el nonce
                if self._check_pool_success():
                    self._on_pool_block_mined()
                
                time.sleep(0.1)
                
            except Exception as e:
                print(f"Error en el pool de minería: {e}")
                time.sleep(1)
    
    def _create_pool_block(self) -> Block:
        """Crea un bloque para que el pool lo mine."""
        # Crear transacción coinbase para el pool
        block_reward = self.blockchain._calculate_block_reward()
        coinbase_tx = Transaction.create_coinbase(
            miner_address="POOL_ADDRESS",  # Dirección del pool
            amount=block_reward,
            block_height=len(self.blockchain.chain)
        )
        
        # Seleccionar transacciones
        selected_transactions = self.blockchain._select_transactions_for_block()
        
        # Crear bloque
        previous_block = self.blockchain.get_latest_block()
        block = Block(
            index=len(self.blockchain.chain),
            transactions=[coinbase_tx] + selected_transactions,
            timestamp=time.time(),
            previous_hash=previous_block.hash,
            nonce=0
        )
        
        return block
    
    def _distribute_work(self):
        """Distribuye el trabajo de minería entre los mineros."""
        # Implementación simple: cada minero intenta minar el mismo bloque
        # En una implementación real, se distribuirían rangos de nonces
        pass
    
    def _check_pool_success(self) -> bool:
        """Verifica si algún minero del pool encontró el nonce."""
        if not self.current_block:
            return False
        
        # Verificar si el bloque cumple con la dificultad
        return self.current_block.hash[:self.blockchain.difficulty] == "0" * self.blockchain.difficulty
    
    def _on_pool_block_mined(self):
        """Callback cuando el pool mina un bloque exitosamente."""
        try:
            # Agregar bloque a la blockchain
            self.blockchain.chain.append(self.current_block)
            
            # Actualizar UTXO set
            self.blockchain._update_utxo_set(self.current_block)
            
            # Limpiar bloque actual
            self.current_block = None
            
            print(f"Pool minó exitosamente el bloque #{len(self.blockchain.chain)-1}")
            
        except Exception as e:
            print(f"Error al procesar bloque del pool: {e}")
    
    def get_pool_stats(self) -> dict:
        """Retorna estadísticas del pool de minería."""
        return {
            'is_mining': self.is_pool_mining,
            'total_miners': len(self.miners),
            'current_block': self.current_block.index if self.current_block else None,
            'blockchain_height': len(self.blockchain.chain),
            'pending_transactions': len(self.blockchain.pending_transactions)
        }
