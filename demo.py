#!/usr/bin/env python3
"""
Script de demostración de Belcoin - Muestra las funcionalidades principales
de la implementación de blockchain en Python.
"""

import time
import json
from blockchain import Blockchain
from wallet import WalletManager
from miner import Miner
from transaction import Transaction, TransactionInput, TransactionOutput

def demo_blockchain_basics():
    """Demuestra las funcionalidades básicas de la blockchain."""
    print("🔗 DEMOSTRACIÓN: FUNCIONALIDADES BÁSICAS DE LA BLOCKCHAIN")
    print("=" * 60)
    
    # Crear blockchain
    blockchain = Blockchain()
    print(f"✅ Blockchain creada con {len(blockchain.chain)} bloques")
    
    # Mostrar bloque génesis
    genesis_block = blockchain.get_latest_block()
    print(f"📦 Bloque génesis: {genesis_block}")
    print(f"🔐 Hash: {genesis_block.hash}")
    print(f"⏰ Timestamp: {time.ctime(genesis_block.timestamp)}")
    
    # Verificar validez de la cadena
    is_valid = blockchain.is_chain_valid()
    print(f"✅ Cadena válida: {is_valid}")
    
    print()

def demo_wallet_creation():
    """Demuestra la creación y gestión de wallets."""
    print("💰 DEMOSTRACIÓN: CREACIÓN Y GESTIÓN DE WALLETS")
    print("=" * 60)
    
    # Crear gestor de wallets
    wallet_manager = WalletManager()
    
    # Crear wallets
    wallet1 = wallet_manager.create_wallet("Alice")
    wallet2 = wallet_manager.create_wallet("Bob")
    
    print(f"👛 Wallet Alice creado: {wallet1.get_address()}")
    print(f"👛 Wallet Bob creado: {wallet2.get_address()}")
    
    # Mostrar información de wallets
    for name, wallet in wallet_manager.list_wallets():
        print(f"📋 {name}: {wallet.get_address()} - Balance: {wallet.get_balance():.8f} BTC")
    
    print()

def demo_transaction_creation():
    """Demuestra la creación de transacciones."""
    print("💸 DEMOSTRACIÓN: CREACIÓN DE TRANSACCIONES")
    print("=" * 60)
    
    # Crear wallets
    wallet_manager = WalletManager()
    alice = wallet_manager.create_wallet("Alice")
    bob = wallet_manager.create_wallet("Bob")
    
    # Simular que Alice tiene fondos (en una implementación real, esto vendría de UTXOs)
    # Por simplicidad, creamos una transacción coinbase para Alice
    blockchain = Blockchain()
    
    # Crear transacción simple
    output1 = TransactionOutput(bob.get_address(), 10.0, 0)
    output2 = TransactionOutput(alice.get_address(), 40.0, 1)
    
    # Crear entrada dummy (en una implementación real, esto sería un UTXO real)
    input1 = TransactionInput("dummy_hash", 0, "", alice.public_key)
    
    transaction = Transaction([input1], [output1, output2])
    
    print(f"📝 Transacción creada: {transaction.hash[:20]}...")
    print(f"📤 De: {alice.get_address()}")
    print(f"📥 Para: {bob.get_address()}")
    print(f"💰 Cantidad: 10.0 BTC")
    print(f"💸 Tarifa: {transaction.fee:.8f} BTC")
    
    print()

def demo_mining():
    """Demuestra el proceso de minería."""
    print("⛏️ DEMOSTRACIÓN: PROCESO DE MINERÍA")
    print("=" * 60)
    
    # Crear blockchain y wallet
    blockchain = Blockchain()
    wallet_manager = WalletManager()
    miner_wallet = wallet_manager.create_wallet("Miner")
    
    print(f"🎯 Dificultad actual: {blockchain.difficulty}")
    print(f"⛏️ Minero: {miner_wallet.get_address()}")
    
    # Crear minero
    miner = Miner(blockchain, miner_wallet)
    
    # Simular minería de un bloque
    print("🔄 Minando bloque...")
    start_time = time.time()
    
    # Crear transacción dummy para minar
    dummy_output = TransactionOutput(miner_wallet.get_address(), 1.0, 0)
    dummy_tx = Transaction([], [dummy_output])  # Transacción coinbase
    blockchain.add_transaction(dummy_tx)
    
    # Intentar minar
    mined_block = miner._mine_next_block()
    
    if mined_block:
        mining_time = time.time() - start_time
        print(f"✅ ¡Bloque minado exitosamente!")
        print(f"📦 Bloque #{mined_block.index}")
        print(f"🔐 Hash: {mined_block.hash}")
        print(f"🎯 Nonce: {mined_block.nonce}")
        print(f"⏱️ Tiempo de minería: {mining_time:.2f} segundos")
        
        # Verificar que cumple con la dificultad
        target = "0" * blockchain.difficulty
        if mined_block.hash[:blockchain.difficulty] == target:
            print(f"✅ Hash cumple con la dificultad: {target}")
        else:
            print(f"❌ Hash no cumple con la dificultad: {target}")
    else:
        print("❌ No se pudo minar el bloque")
    
    print()

def demo_blockchain_operations():
    """Demuestra operaciones avanzadas de la blockchain."""
    print("🔧 DEMOSTRACIÓN: OPERACIONES AVANZADAS")
    print("=" * 60)
    
    # Crear blockchain
    blockchain = Blockchain()
    
    # Mostrar información de la blockchain
    info = blockchain.get_blockchain_info()
    print(f"📊 Información de la blockchain:")
    print(f"   📦 Bloques totales: {info['total_blocks']}")
    print(f"   💸 Transacciones totales: {info['total_transactions']}")
    print(f"   ⏳ Transacciones pendientes: {info['pending_transactions']}")
    print(f"   🎯 Dificultad: {info['difficulty']}")
    print(f"   🏆 Recompensa por bloque: {info['block_reward']:.8f} BTC")
    print(f"   🔗 UTXOs: {info['utxo_count']}")
    print(f"   ⏱️ Uptime: {info['uptime']:.2f} segundos")
    
    # Mostrar bloques
    print(f"\n📦 Bloques en la cadena:")
    for i, block in enumerate(blockchain.chain):
        print(f"   Bloque #{i}: {block.hash[:20]}... (Nonce: {block.nonce})")
    
    print()

def demo_network_simulation():
    """Simula operaciones de red."""
    print("🌐 DEMOSTRACIÓN: SIMULACIÓN DE RED")
    print("=" * 60)
    
    # Crear múltiples blockchains (simulando nodos)
    blockchain1 = Blockchain()
    blockchain2 = Blockchain()
    
    print(f"🖥️ Nodo 1: {len(blockchain1.chain)} bloques")
    print(f"🖥️ Nodo 2: {len(blockchain2.chain)} bloques")
    
    # Simular sincronización
    print("🔄 Sincronizando nodos...")
    
    # El nodo 2 debería tener la misma altura que el nodo 1
    if len(blockchain1.chain) == len(blockchain2.chain):
        print("✅ Nodos sincronizados correctamente")
    else:
        print("❌ Los nodos no están sincronizados")
    
    print()

def run_full_demo():
    """Ejecuta la demostración completa."""
    print("🚀 INICIANDO DEMOSTRACIÓN COMPLETA DE BELCOIN")
    print("=" * 80)
    print("Esta demostración muestra las funcionalidades principales de la")
    print("implementación de blockchain de Belcoin en Python.")
    print("=" * 80)
    print()
    
    try:
        # Ejecutar todas las demostraciones
        demo_blockchain_basics()
        demo_wallet_creation()
        demo_transaction_creation()
        demo_mining()
        demo_blockchain_operations()
        demo_network_simulation()
        
        print("🎉 DEMOSTRACIÓN COMPLETADA EXITOSAMENTE!")
        print("=" * 80)
        print("Para probar la API completa, ejecuta:")
        print("   python main.py")
        print()
        print("Para ver más opciones:")
        print("   python main.py --help")
        print()
        print("Para iniciar con minería habilitada:")
        print("   python main.py --mining")
        print()
        
    except Exception as e:
        print(f"❌ Error durante la demostración: {e}")
        print("Asegúrate de que todas las dependencias estén instaladas:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    run_full_demo()
