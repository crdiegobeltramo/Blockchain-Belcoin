from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import time
from blockchain import Blockchain
from wallet import Wallet, WalletManager
from miner import Miner
from network import NetworkManager
from transaction import Transaction, TransactionInput, TransactionOutput

class BelcoinAPI:
    """
    API REST para interactuar con la blockchain de Belcoin.
    Proporciona endpoints para todas las operaciones principales.
    """
    
    def __init__(self, blockchain: Blockchain, wallet_manager: WalletManager = None):
        self.blockchain = blockchain
        self.wallet_manager = wallet_manager or WalletManager()
        self.app = Flask(__name__)
        self.network_manager = None
        self.miner = None
        
        # Configurar CORS
        CORS(self.app)
        
        # Registrar rutas
        self._register_routes()
    
    def _register_routes(self):
        """Registra todas las rutas de la API."""
        
        # Endpoints de blockchain
        @self.app.route('/blockchain', methods=['GET'])
        def get_blockchain_info():
            """Obtiene información general de la blockchain."""
            try:
                info = self.blockchain.get_blockchain_info()
                return jsonify(info)
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/blockchain/height', methods=['GET'])
        def get_blockchain_height():
            """Obtiene la altura actual de la blockchain."""
            try:
                height = len(self.blockchain.chain)
                return jsonify({'height': height})
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/blocks', methods=['GET'])
        def get_blocks():
            """Obtiene todos los bloques de la blockchain."""
            try:
                blocks = [block.to_dict() for block in self.blockchain.chain]
                return jsonify(blocks)
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/blocks/<int:index>', methods=['GET'])
        def get_block_by_index(index):
            """Obtiene un bloque específico por su índice."""
            try:
                block = self.blockchain.get_block_by_index(index)
                if block:
                    return jsonify(block.to_dict())
                else:
                    return jsonify({'error': 'Block not found'}), 404
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/blocks/hash/<hash>', methods=['GET'])
        def get_block_by_hash(block_hash):
            """Obtiene un bloque específico por su hash."""
            try:
                block = self.blockchain.get_block_by_hash(block_hash)
                if block:
                    return jsonify(block.to_dict())
                else:
                    return jsonify({'error': 'Block not found'}), 404
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/blocks', methods=['POST'])
        def add_block():
            """Agrega un nuevo bloque a la blockchain."""
            try:
                data = request.get_json()
                if not data:
                    return jsonify({'error': 'No data provided'}), 400
                
                # Crear bloque desde los datos
                block = Block.from_dict(data)
                
                # Verificar que el bloque sea válido
                if self.blockchain._is_block_valid(block):
                    # Agregar bloque a la blockchain
                    self.blockchain.chain.append(block)
                    self.blockchain._update_utxo_set(block)
                    
                    # Transmitir a otros nodos si hay red
                    if self.network_manager:
                        self.network_manager.broadcast_block(block)
                    
                    return jsonify({'message': 'Block added successfully', 'block': block.to_dict()})
                else:
                    return jsonify({'error': 'Invalid block'}), 400
                    
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        # Endpoints de transacciones
        @self.app.route('/transactions', methods=['GET'])
        def get_transactions():
            """Obtiene todas las transacciones pendientes."""
            try:
                transactions = [tx.to_dict() for tx in self.blockchain.pending_transactions]
                return jsonify(transactions)
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/transactions', methods=['POST'])
        def create_transaction():
            """Crea una nueva transacción."""
            try:
                data = request.get_json()
                if not data:
                    return jsonify({'error': 'No data provided'}), 400
                
                # Crear transacción desde los datos
                transaction = Transaction.from_dict(data)
                
                # Verificar que la transacción sea válida
                if self.blockchain.add_transaction(transaction):
                    # Transmitir a otros nodos si hay red
                    if self.network_manager:
                        self.network_manager.broadcast_transaction(transaction)
                    
                    return jsonify({'message': 'Transaction created successfully', 'transaction': transaction.to_dict()})
                else:
                    return jsonify({'error': 'Invalid transaction'}), 400
                    
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/transactions/<hash>', methods=['GET'])
        def get_transaction_by_hash(tx_hash):
            """Obtiene una transacción específica por su hash."""
            try:
                # Buscar en transacciones pendientes
                for tx in self.blockchain.pending_transactions:
                    if tx.hash == tx_hash:
                        return jsonify(tx.to_dict())
                
                # Buscar en bloques confirmados
                for block in self.blockchain.chain:
                    for tx in block.transactions:
                        if tx.hash == tx_hash:
                            return jsonify(tx.to_dict())
                
                return jsonify({'error': 'Transaction not found'}), 404
                
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        # Endpoints de wallets
        @self.app.route('/wallets', methods=['GET'])
        def get_wallets():
            """Obtiene todos los wallets disponibles."""
            try:
                wallets = []
                for name, wallet in self.wallet_manager.list_wallets():
                    wallets.append({
                        'name': name,
                        'address': wallet.get_address(),
                        'balance': wallet.get_balance()
                    })
                return jsonify(wallets)
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/wallets', methods=['POST'])
        def create_wallet():
            """Crea un nuevo wallet."""
            try:
                data = request.get_json() or {}
                name = data.get('name')
                
                wallet = self.wallet_manager.create_wallet(name)
                
                return jsonify({
                    'message': 'Wallet created successfully',
                    'wallet': {
                        'name': name or f"wallet_{len(self.wallet_manager.wallets)}",
                        'address': wallet.get_address(),
                        'public_key': wallet.export_public_key(),
                        'private_key': wallet.export_private_key()
                    }
                })
                
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/wallets/<name>/balance', methods=['GET'])
        def get_wallet_balance(name):
            """Obtiene el balance de un wallet específico."""
            try:
                wallet = self.wallet_manager.get_wallet(name)
                if wallet:
                    balance = self.blockchain.get_balance(wallet.get_address())
                    return jsonify({
                        'wallet': name,
                        'address': wallet.get_address(),
                        'balance': balance
                    })
                else:
                    return jsonify({'error': 'Wallet not found'}), 404
                    
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/wallets/<name>/send', methods=['POST'])
        def send_transaction(name):
            """Envía una transacción desde un wallet específico."""
            try:
                data = request.get_json()
                if not data:
                    return jsonify({'error': 'No data provided'}), 400
                
                recipient_address = data.get('recipient_address')
                amount = data.get('amount')
                fee = data.get('fee', 0.0001)
                
                if not recipient_address or not amount:
                    return jsonify({'error': 'Missing recipient_address or amount'}), 400
                
                wallet = self.wallet_manager.get_wallet(name)
                if not wallet:
                    return jsonify({'error': 'Wallet not found'}), 404
                
                # Crear transacción
                transaction = wallet.create_transaction(recipient_address, amount, fee)
                if not transaction:
                    return jsonify({'error': 'Failed to create transaction'}), 400
                
                # Agregar a la blockchain
                if self.blockchain.add_transaction(transaction):
                    # Transmitir a otros nodos si hay red
                    if self.network_manager:
                        self.network_manager.broadcast_transaction(transaction)
                    
                    return jsonify({
                        'message': 'Transaction sent successfully',
                        'transaction': transaction.to_dict()
                    })
                else:
                    return jsonify({'error': 'Failed to add transaction to blockchain'}), 400
                    
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        # Endpoints de minería
        @self.app.route('/mining/start', methods=['POST'])
        def start_mining():
            """Inicia la minería de bloques."""
            try:
                data = request.get_json() or {}
                wallet_name = data.get('wallet_name')
                
                if not wallet_name:
                    return jsonify({'error': 'wallet_name is required'}), 400
                
                wallet = self.wallet_manager.get_wallet(wallet_name)
                if not wallet:
                    return jsonify({'error': 'Wallet not found'}), 404
                
                # Crear minero si no existe
                if not self.miner:
                    self.miner = Miner(self.blockchain, wallet)
                
                # Iniciar minería
                self.miner.start_mining()
                
                return jsonify({'message': 'Mining started successfully'})
                
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/mining/stop', methods=['POST'])
        def stop_mining():
            """Detiene la minería de bloques."""
            try:
                if self.miner:
                    self.miner.stop_mining()
                    return jsonify({'message': 'Mining stopped successfully'})
                else:
                    return jsonify({'error': 'No miner running'}), 400
                    
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/mining/status', methods=['GET'])
        def get_mining_status():
            """Obtiene el estado actual de la minería."""
            try:
                if self.miner:
                    stats = self.miner.get_mining_stats()
                    return jsonify(stats)
                else:
                    return jsonify({'error': 'No miner available'}), 400
                    
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        # Endpoints de red
        @self.app.route('/network', methods=['GET'])
        def get_network_info():
            """Obtiene información de la red."""
            try:
                if self.network_manager:
                    stats = self.network_manager.get_network_stats()
                    nodes = self.network_manager.get_node_list()
                    return jsonify({
                        'stats': stats,
                        'nodes': nodes
                    })
                else:
                    return jsonify({'error': 'Network not available'}), 400
                    
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        @self.app.route('/network/nodes', methods=['POST'])
        def add_network_node():
            """Agrega un nuevo nodo a la red."""
            try:
                data = request.get_json()
                if not data or 'address' not in data:
                    return jsonify({'error': 'address is required'}), 400
                
                if not self.network_manager:
                    return jsonify({'error': 'Network not available'}), 400
                
                node_address = data['address']
                if self.network_manager.add_node(node_address):
                    return jsonify({'message': 'Node added successfully'})
                else:
                    return jsonify({'error': 'Failed to add node'}), 400
                    
            except Exception as e:
                return jsonify({'error': str(e)}), 500
        
        # Endpoints de utilidad
        @self.app.route('/ping', methods=['GET'])
        def ping():
            """Endpoint de ping para verificar conectividad."""
            return jsonify({'message': 'pong', 'timestamp': time.time()})
        
        @self.app.route('/health', methods=['GET'])
        def health_check():
            """Verificación de salud del sistema."""
            try:
                return jsonify({
                    'status': 'healthy',
                    'blockchain_height': len(self.blockchain.chain),
                    'pending_transactions': len(self.blockchain.pending_transactions),
                    'is_chain_valid': self.blockchain.is_chain_valid(),
                    'timestamp': time.time()
                })
            except Exception as e:
                return jsonify({'status': 'unhealthy', 'error': str(e)}), 500
        
        # Endpoints de exploración
        @self.app.route('/explorer/address/<address>', methods=['GET'])
        def explore_address(address):
            """Explora una dirección específica."""
            try:
                balance = self.blockchain.get_balance(address)
                
                # Buscar transacciones relacionadas
                transactions = []
                for block in self.blockchain.chain:
                    for tx in block.transactions:
                        for output in tx.outputs:
                            if output.address == address:
                                transactions.append({
                                    'type': 'received',
                                    'block': block.index,
                                    'transaction': tx.hash,
                                    'amount': output.amount,
                                    'timestamp': block.timestamp
                                })
                
                return jsonify({
                    'address': address,
                    'balance': balance,
                    'transactions': transactions
                })
                
            except Exception as e:
                return jsonify({'error': str(e)}), 500
    
    def set_network_manager(self, network_manager: NetworkManager):
        """Establece el gestor de red para la API."""
        self.network_manager = network_manager
    
    def set_miner(self, miner: Miner):
        """Establece el minero para la API."""
        self.miner = miner
    
    def run(self, host: str = 'localhost', port: int = 5000, debug: bool = False):
        """Ejecuta la API Flask."""
        print(f"API de Belcoin iniciada en http://{host}:{port}")
        self.app.run(host=host, port=port, debug=debug)
    
    def get_app(self):
        """Retorna la aplicación Flask."""
        return self.app
