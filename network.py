import json
import time
import threading
import requests
from typing import List, Dict, Optional, Set
from blockchain import Blockchain
from block import Block
from transaction import Transaction

class NetworkNode:
    """
    Representa un nodo en la red de Belcoin.
    Maneja la comunicación con otros nodos.
    """
    
    def __init__(self, node_id: str, host: str, port: int):
        self.node_id = node_id
        self.host = host
        self.port = port
        self.address = f"http://{host}:{port}"
        self.is_active = True
        self.last_seen = time.time()
        
        # Estadísticas de red
        self.blocks_received = 0
        self.transactions_received = 0
        self.errors = 0
    
    def to_dict(self) -> dict:
        """Convierte el nodo a un diccionario."""
        return {
            'node_id': self.node_id,
            'host': self.host,
            'port': self.port,
            'address': self.address,
            'is_active': self.is_active,
            'last_seen': self.last_seen,
            'blocks_received': self.blocks_received,
            'transactions_received': self.transactions_received,
            'errors': self.errors
        }
    
    def __str__(self) -> str:
        return f"Node {self.node_id} at {self.address}"
    
    def __repr__(self) -> str:
        return self.__str__()

class NetworkManager:
    """
    Gestiona la comunicación de red entre nodos de la blockchain.
    Implementa el protocolo de sincronización de Bitcoin.
    """
    
    def __init__(self, blockchain: Blockchain, host: str = "localhost", port: int = 5000):
        self.blockchain = blockchain
        self.host = host
        self.port = port
        self.node_id = f"node_{int(time.time())}"
        
        # Nodos conocidos
        self.known_nodes: Set[str] = set()
        self.active_nodes: Dict[str, NetworkNode] = {}
        
        # Estado de sincronización
        self.is_syncing = False
        self.sync_thread = None
        
        # Estadísticas de red
        self.total_connections = 0
        self.failed_connections = 0
        self.start_time = time.time()
    
    def start_network(self):
        """Inicia el servicio de red."""
        print(f"Nodo de red iniciado: {self.node_id} en {self.host}:{self.port}")
        
        # Iniciar sincronización automática
        self.start_sync()
    
    def stop_network(self):
        """Detiene el servicio de red."""
        self.stop_sync()
        print("Servicio de red detenido")
    
    def add_node(self, node_address: str) -> bool:
        """
        Agrega un nuevo nodo a la red.
        Retorna True si se agregó exitosamente.
        """
        try:
            # Validar formato de dirección
            if not node_address.startswith("http://"):
                node_address = f"http://{node_address}"
            
            # Verificar que no sea el propio nodo
            if node_address == f"http://{self.host}:{self.port}":
                return False
            
            # Verificar conectividad
            if self._ping_node(node_address):
                self.known_nodes.add(node_address)
                
                # Crear objeto de nodo
                node = NetworkNode(
                    node_id=f"node_{len(self.active_nodes)}",
                    host=node_address.split("//")[1].split(":")[0],
                    port=int(node_address.split(":")[-1])
                )
                self.active_nodes[node_address] = node
                
                print(f"Nodo agregado: {node_address}")
                return True
            else:
                print(f"No se pudo conectar al nodo: {node_address}")
                return False
                
        except Exception as e:
            print(f"Error al agregar nodo {node_address}: {e}")
            return False
    
    def remove_node(self, node_address: str) -> bool:
        """Remueve un nodo de la red."""
        if node_address in self.known_nodes:
            self.known_nodes.remove(node_address)
            if node_address in self.active_nodes:
                del self.active_nodes[node_address]
            print(f"Nodo removido: {node_address}")
            return True
        return False
    
    def _ping_node(self, node_address: str) -> bool:
        """Verifica la conectividad con un nodo."""
        try:
            response = requests.get(f"{node_address}/ping", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def broadcast_transaction(self, transaction: Transaction) -> int:
        """
        Transmite una transacción a todos los nodos conocidos.
        Retorna el número de nodos que la recibieron.
        """
        if not self.active_nodes:
            return 0
        
        successful_broadcasts = 0
        transaction_data = transaction.to_dict()
        
        for node_address, node in self.active_nodes.items():
            try:
                response = requests.post(
                    f"{node_address}/transactions",
                    json=transaction_data,
                    timeout=10
                )
                
                if response.status_code == 200:
                    successful_broadcasts += 1
                    node.transactions_received += 1
                    node.last_seen = time.time()
                else:
                    node.errors += 1
                    
            except Exception as e:
                node.errors += 1
                print(f"Error al transmitir transacción a {node_address}: {e}")
        
        print(f"Transacción transmitida a {successful_broadcasts}/{len(self.active_nodes)} nodos")
        return successful_broadcasts
    
    def broadcast_block(self, block: Block) -> int:
        """
        Transmite un bloque a todos los nodos conocidos.
        Retorna el número de nodos que lo recibieron.
        """
        if not self.active_nodes:
            return 0
        
        successful_broadcasts = 0
        block_data = block.to_dict()
        
        for node_address, node in self.active_nodes.items():
            try:
                response = requests.post(
                    f"{node_address}/blocks",
                    json=block_data,
                    timeout=10
                )
                
                if response.status_code == 200:
                    successful_broadcasts += 1
                    node.blocks_received += 1
                    node.last_seen = time.time()
                else:
                    node.errors += 1
                    
            except Exception as e:
                node.errors += 1
                print(f"Error al transmitir bloque a {node_address}: {e}")
        
        print(f"Bloque transmitido a {successful_broadcasts}/{len(self.active_nodes)} nodos")
        return successful_broadcasts
    
    def start_sync(self):
        """Inicia la sincronización automática con otros nodos."""
        if self.is_syncing:
            return
        
        self.is_syncing = True
        self.sync_thread = threading.Thread(target=self._sync_loop)
        self.sync_thread.daemon = True
        self.sync_thread.start()
        
        print("Sincronización automática iniciada")
    
    def stop_sync(self):
        """Detiene la sincronización automática."""
        self.is_syncing = False
        if self.sync_thread:
            self.sync_thread.join()
        print("Sincronización automática detenida")
    
    def _sync_loop(self):
        """Bucle principal de sincronización."""
        while self.is_syncing:
            try:
                # Sincronizar con nodos activos
                self._sync_with_nodes()
                
                # Limpiar nodos inactivos
                self._cleanup_inactive_nodes()
                
                # Pausa entre sincronizaciones
                time.sleep(30)  # Sincronizar cada 30 segundos
                
            except Exception as e:
                print(f"Error en el bucle de sincronización: {e}")
                time.sleep(60)
    
    def _sync_with_nodes(self):
        """Sincroniza con todos los nodos activos."""
        for node_address, node in list(self.active_nodes.items()):
            try:
                # Obtener altura del nodo remoto
                response = requests.get(f"{node_address}/blockchain/height", timeout=10)
                if response.status_code == 200:
                    remote_height = response.json()['height']
                    local_height = len(self.blockchain.chain)
                    
                    # Si el nodo remoto tiene más bloques, sincronizar
                    if remote_height > local_height:
                        self._sync_blocks_from_node(node_address, local_height, remote_height)
                        
            except Exception as e:
                print(f"Error al sincronizar con {node_address}: {e}")
                node.errors += 1
    
    def _sync_blocks_from_node(self, node_address: str, from_height: int, to_height: int):
        """Sincroniza bloques desde un nodo específico."""
        try:
            print(f"Sincronizando bloques {from_height} a {to_height} desde {node_address}")
            
            for height in range(from_height + 1, to_height + 1):
                response = requests.get(f"{node_address}/blocks/{height}", timeout=10)
                if response.status_code == 200:
                    block_data = response.json()
                    block = Block.from_dict(block_data)
                    
                    # Verificar que el bloque sea válido
                    if self._is_block_valid(block):
                        # Agregar bloque a la blockchain
                        self.blockchain.chain.append(block)
                        self.blockchain._update_utxo_set(block)
                        print(f"Bloque {height} sincronizado")
                    else:
                        print(f"Bloque {height} inválido, deteniendo sincronización")
                        break
                        
        except Exception as e:
            print(f"Error al sincronizar bloques desde {node_address}: {e}")
    
    def _is_block_valid(self, block: Block) -> bool:
        """Verifica si un bloque es válido antes de agregarlo."""
        # Verificar que el índice sea correcto
        if block.index != len(self.blockchain.chain):
            return False
        
        # Verificar que el hash del bloque anterior sea correcto
        if len(self.blockchain.chain) > 0:
            previous_block = self.blockchain.chain[-1]
            if block.previous_hash != previous_block.hash:
                return False
        
        # Verificar que el hash del bloque sea correcto
        if block.hash != block._calculate_hash():
            return False
        
        # Verificar que cumpla con la dificultad
        if block.hash[:self.blockchain.difficulty] != "0" * self.blockchain.difficulty:
            return False
        
        return True
    
    def _cleanup_inactive_nodes(self):
        """Limpia nodos inactivos de la red."""
        current_time = time.time()
        inactive_threshold = 300  # 5 minutos
        
        for node_address, node in list(self.active_nodes.items()):
            if current_time - node.last_seen > inactive_threshold:
                print(f"Removiendo nodo inactivo: {node_address}")
                self.remove_node(node_address)
    
    def get_network_stats(self) -> dict:
        """Retorna estadísticas de la red."""
        uptime = time.time() - self.start_time
        return {
            'node_id': self.node_id,
            'host': self.host,
            'port': self.port,
            'known_nodes': len(self.known_nodes),
            'active_nodes': len(self.active_nodes),
            'is_syncing': self.is_syncing,
            'total_connections': self.total_connections,
            'failed_connections': self.failed_connections,
            'uptime': uptime
        }
    
    def get_node_list(self) -> List[dict]:
        """Retorna lista de nodos activos."""
        return [node.to_dict() for node in self.active_nodes.values()]
    
    def __str__(self) -> str:
        return f"NetworkManager - {self.node_id} - {len(self.active_nodes)} nodos activos"
    
    def __repr__(self) -> str:
        return self.__str__()

class P2PProtocol:
    """
    Implementa el protocolo P2P básico de Bitcoin.
    Maneja mensajes de red y sincronización.
    """
    
    def __init__(self, network_manager: NetworkManager):
        self.network_manager = network_manager
        self.message_handlers = {
            'version': self._handle_version,
            'verack': self._handle_verack,
            'inv': self._handle_inventory,
            'getdata': self._handle_getdata,
            'block': self._handle_block,
            'tx': self._handle_transaction,
            'ping': self._handle_ping,
            'pong': self._handle_pong
        }
    
    def handle_message(self, message_type: str, message_data: dict) -> dict:
        """Maneja un mensaje entrante del protocolo P2P."""
        if message_type in self.message_handlers:
            return self.message_handlers[message_type](message_data)
        else:
            return {'error': f'Unknown message type: {message_type}'}
    
    def _handle_version(self, data: dict) -> dict:
        """Maneja mensaje de versión del protocolo."""
        return {
            'type': 'verack',
            'data': {
                'version': '1.0.0',
                'services': 1,
                'timestamp': int(time.time())
            }
        }
    
    def _handle_verack(self, data: dict) -> dict:
        """Maneja confirmación de versión."""
        return {'type': 'ack', 'data': {}}
    
    def _handle_inventory(self, data: dict) -> dict:
        """Maneja inventario de objetos disponibles."""
        return {'type': 'ack', 'data': {}}
    
    def _handle_getdata(self, data: dict) -> dict:
        """Maneja solicitud de datos."""
        return {'type': 'ack', 'data': {}}
    
    def _handle_block(self, data: dict) -> dict:
        """Maneja recepción de un bloque."""
        try:
            block = Block.from_dict(data)
            if self.network_manager.blockchain._is_block_valid(block):
                self.network_manager.blockchain.chain.append(block)
                self.network_manager.blockchain._update_utxo_set(block)
                return {'type': 'ack', 'data': {'status': 'block_accepted'}}
            else:
                return {'type': 'reject', 'data': {'reason': 'invalid_block'}}
        except Exception as e:
            return {'type': 'reject', 'data': {'reason': str(e)}}
    
    def _handle_transaction(self, data: dict) -> dict:
        """Maneja recepción de una transacción."""
        try:
            transaction = Transaction.from_dict(data)
            if self.network_manager.blockchain.add_transaction(transaction):
                return {'type': 'ack', 'data': {'status': 'transaction_accepted'}}
            else:
                return {'type': 'reject', 'data': {'reason': 'invalid_transaction'}}
        except Exception as e:
            return {'type': 'reject', 'data': {'reason': str(e)}}
    
    def _handle_ping(self, data: dict) -> dict:
        """Maneja mensaje de ping."""
        return {
            'type': 'pong',
            'data': {
                'nonce': data.get('nonce', 0),
                'timestamp': int(time.time())
            }
        }
    
    def _handle_pong(self, data: dict) -> dict:
        """Maneja respuesta de pong."""
        return {'type': 'ack', 'data': {}}
