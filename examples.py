#!/usr/bin/env python3
"""
Ejemplos de uso de Belcoin - Muestra cómo usar la blockchain programáticamente.
"""

import time
import json
from blockchain import Blockchain
from wallet import WalletManager
from miner import Miner
from transaction import Transaction, TransactionInput, TransactionOutput

def example_create_simple_blockchain():
    """Ejemplo: Crear una blockchain simple."""
    print("🔗 EJEMPLO: Crear Blockchain Simple")
    print("=" * 50)
    
    # Crear blockchain
    blockchain = Blockchain()
    print(f"✅ Blockchain creada con {len(blockchain.chain)} bloques")
    
    # Mostrar bloque génesis
    genesis = blockchain.get_latest_block()
    print(f"📦 Bloque génesis: {genesis.hash[:20]}...")
    print(f"⏰ Timestamp: {time.ctime(genesis.timestamp)}")
    
    # Verificar validez
    is_valid = blockchain.is_chain_valid()
    print(f"✅ Cadena válida: {is_valid}")
    
    print()

def example_wallet_operations():
    """Ejemplo: Operaciones con wallets."""
    print("💰 EJEMPLO: Operaciones con Wallets")
    print("=" * 50)
    
    # Crear gestor de wallets
    wallet_manager = WalletManager()
    
    # Crear wallets
    alice = wallet_manager.create_wallet("Alice")
    bob = wallet_manager.create_wallet("Bob")
    charlie = wallet_manager.create_wallet("Charlie")
    
    print(f"👛 Alice: {alice.get_address()}")
    print(f"👛 Bob: {bob.get_address()}")
    print(f"👛 Charlie: {charlie.get_address()}")
    
    # Listar todos los wallets
    print("\n📋 Wallets disponibles:")
    for name, wallet in wallet_manager.list_wallets():
        print(f"   {name}: {wallet.get_address()}")
    
    # Obtener wallet por defecto
    default_wallet = wallet_manager.get_wallet()
    print(f"\n🔑 Wallet por defecto: {default_wallet.get_address()}")
    
    print()

def example_transaction_creation():
    """Ejemplo: Crear transacciones."""
    print("💸 EJEMPLO: Crear Transacciones")
    print("=" * 50)
    
    # Crear wallets
    wallet_manager = WalletManager()
    sender = wallet_manager.create_wallet("Sender")
    recipient = wallet_manager.create_wallet("Recipient")
    
    # Crear transacción simple
    output1 = TransactionOutput(recipient.get_address(), 25.0, 0)
    output2 = TransactionOutput(sender.get_address(), 24.9999, 1)  # Cambio
    
    # Crear entrada dummy (en una implementación real, esto sería un UTXO real)
    input1 = TransactionInput("dummy_hash", 0, "", sender.public_key)
    
    transaction = Transaction([input1], [output1, output2])
    
    print(f"📝 Transacción creada: {transaction.hash[:20]}...")
    print(f"📤 De: {sender.get_address()}")
    print(f"📥 Para: {recipient.get_address()}")
    print(f"💰 Cantidad: 25.0 BTC")
    print(f"💸 Tarifa: {transaction.fee:.8f} BTC")
    
    # Verificar firma (en una implementación real, esto se haría con la clave privada)
    print(f"🔐 Firma válida: {transaction.verify_signature()}")
    
    print()

def example_mining_process():
    """Ejemplo: Proceso de minería."""
    print("⛏️ EJEMPLO: Proceso de Minería")
    print("=" * 50)
    
    # Crear blockchain y wallet
    blockchain = Blockchain()
    wallet_manager = WalletManager()
    miner_wallet = wallet_manager.create_wallet("Miner")
    
    print(f"🎯 Dificultad actual: {blockchain.difficulty}")
    print(f"⛏️ Minero: {miner_wallet.get_address()}")
    
    # Crear minero
    miner = Miner(blockchain, miner_wallet)
    
    # Simular minería
    print("🔄 Minando bloque...")
    start_time = time.time()
    
    # Crear transacción dummy para minar
    dummy_output = TransactionOutput(miner_wallet.get_address(), 1.0, 0)
    dummy_tx = Transaction([], [dummy_output])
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
        
        # Verificar dificultad
        target = "0" * blockchain.difficulty
        if mined_block.hash[:blockchain.difficulty] == target:
            print(f"✅ Hash cumple con la dificultad: {target}")
        else:
            print(f"❌ Hash no cumple con la dificultad: {target}")
    else:
        print("❌ No se pudo minar el bloque")
    
    print()

def example_blockchain_operations():
    """Ejemplo: Operaciones avanzadas de blockchain."""
    print("🔧 EJEMPLO: Operaciones Avanzadas de Blockchain")
    print("=" * 50)
    
    # Crear blockchain
    blockchain = Blockchain()
    
    # Mostrar información
    info = blockchain.get_blockchain_info()
    print(f"📊 Información de la blockchain:")
    print(f"   📦 Bloques totales: {info['total_blocks']}")
    print(f"   💸 Transacciones totales: {info['total_transactions']}")
    print(f"   ⏳ Transacciones pendientes: {info['pending_transactions']}")
    print(f"   🎯 Dificultad: {info['difficulty']}")
    print(f"   🏆 Recompensa por bloque: {info['block_reward']:.8f} BTC")
    print(f"   🔗 UTXOs: {info['utxo_count']}")
    
    # Mostrar bloques
    print(f"\n📦 Bloques en la cadena:")
    for i, block in enumerate(blockchain.chain):
        print(f"   Bloque #{i}: {block.hash[:20]}... (Nonce: {block.nonce})")
    
    # Obtener bloque específico
    if len(blockchain.chain) > 0:
        block = blockchain.get_block_by_index(0)
        print(f"\n🔍 Bloque #0:")
        print(f"   🔐 Hash: {block.hash}")
        print(f"   ⏰ Timestamp: {time.ctime(block.timestamp)}")
        print(f"   💸 Transacciones: {len(block.transactions)}")
    
    print()

def example_utxo_management():
    """Ejemplo: Gestión de UTXOs."""
    print("🔗 EJEMPLO: Gestión de UTXOs")
    print("=" * 50)
    
    # Crear blockchain
    blockchain = Blockchain()
    
    # Mostrar UTXOs iniciales
    print(f"🔗 UTXOs iniciales: {len(blockchain.utxo_set)}")
    
    # Crear wallet
    wallet_manager = WalletManager()
    test_wallet = wallet_manager.create_wallet("Test")
    
    # Obtener balance
    balance = blockchain.get_balance(test_wallet.get_address())
    print(f"💰 Balance de {test_wallet.get_address()}: {balance:.8f} BTC")
    
    # Mostrar algunos UTXOs
    print("\n📋 Primeros UTXOs:")
    for i, (utxo_key, utxo) in enumerate(list(blockchain.utxo_set.items())[:3]):
        print(f"   {i+1}. {utxo_key}")
        print(f"      Dirección: {utxo['address']}")
        print(f"      Cantidad: {utxo['amount']:.8f} BTC")
    
    print()

def example_difficulty_adjustment():
    """Ejemplo: Ajuste de dificultad."""
    print("🎯 EJEMPLO: Ajuste de Dificultad")
    print("=" * 50)
    
    # Crear blockchain
    blockchain = Blockchain()
    
    print(f"🎯 Dificultad inicial: {blockchain.difficulty}")
    print(f"📊 Intervalo de ajuste: {blockchain.DIFFICULTY_ADJUSTMENT_INTERVAL} bloques")
    
    # Simular múltiples bloques para ver ajuste de dificultad
    print("\n🔄 Simulando minería de bloques...")
    
    for i in range(5):
        # Crear transacción dummy
        wallet_manager = WalletManager()
        miner_wallet = wallet_manager.create_wallet(f"Miner{i}")
        
        dummy_output = TransactionOutput(miner_wallet.get_address(), 1.0, 0)
        dummy_tx = Transaction([], [dummy_output])
        blockchain.add_transaction(dummy_tx)
        
        # Minar bloque
        miner = Miner(blockchain, miner_wallet)
        mined_block = miner._mine_next_block()
        
        if mined_block:
            print(f"   📦 Bloque #{mined_block.index} minado - Dificultad: {blockchain.difficulty}")
        else:
            print(f"   ❌ Error al minar bloque #{i}")
    
    print(f"\n🎯 Dificultad final: {blockchain.difficulty}")
    
    print()

def example_block_validation():
    """Ejemplo: Validación de bloques."""
    print("✅ EJEMPLO: Validación de Bloques")
    print("=" * 50)
    
    # Crear blockchain
    blockchain = Blockchain()
    
    # Verificar validez de la cadena
    is_valid = blockchain.is_chain_valid()
    print(f"🔍 Cadena válida: {is_valid}")
    
    # Verificar cada bloque individualmente
    print("\n🔍 Verificando bloques individuales:")
    for i, block in enumerate(blockchain.chain):
        # Verificar hash
        calculated_hash = block._calculate_hash()
        hash_valid = block.hash == calculated_hash
        
        # Verificar dificultad
        target = "0" * blockchain.difficulty
        difficulty_valid = block.hash[:blockchain.difficulty] == target
        
        print(f"   Bloque #{i}:")
        print(f"      🔐 Hash válido: {hash_valid}")
        print(f"      🎯 Dificultad válida: {difficulty_valid}")
        
        if i > 0:
            # Verificar enlace con bloque anterior
            previous_valid = block.previous_hash == blockchain.chain[i-1].hash
            print(f"      🔗 Enlace anterior válido: {previous_valid}")
    
    print()

def example_serialization():
    """Ejemplo: Serialización y deserialización."""
    print("💾 EJEMPLO: Serialización y Deserialización")
    print("=" * 50)
    
    # Crear blockchain
    blockchain = Blockchain()
    
    # Serializar a diccionario
    blockchain_dict = blockchain.to_dict()
    print(f"✅ Blockchain serializada a diccionario")
    print(f"   📊 Tamaño: {len(str(blockchain_dict))} caracteres")
    
    # Serializar a JSON
    blockchain_json = json.dumps(blockchain_dict, indent=2)
    print(f"✅ Blockchain serializada a JSON")
    print(f"   📊 Tamaño: {len(blockchain_json)} caracteres")
    
    # Deserializar desde diccionario
    restored_blockchain = Blockchain.from_dict(blockchain_dict)
    print(f"✅ Blockchain deserializada desde diccionario")
    print(f"   📦 Bloques restaurados: {len(restored_blockchain.chain)}")
    
    # Verificar que sean idénticas
    original_blocks = [block.hash for block in blockchain.chain]
    restored_blocks = [block.hash for block in restored_blockchain.chain]
    
    are_identical = original_blocks == restored_blocks
    print(f"✅ Blockchaines idénticas: {are_identical}")
    
    print()

def run_all_examples():
    """Ejecuta todos los ejemplos."""
    print("🚀 INICIANDO EJEMPLOS DE BELCOIN")
    print("=" * 80)
    print("Esta sección muestra cómo usar la blockchain de Belcoin")
    print("programáticamente con varios casos de uso.")
    print("=" * 80)
    print()
    
    try:
        # Ejecutar todos los ejemplos
        example_create_simple_blockchain()
        example_wallet_operations()
        example_transaction_creation()
        example_mining_process()
        example_blockchain_operations()
        example_utxo_management()
        example_difficulty_adjustment()
        example_block_validation()
        example_serialization()
        
        print("🎉 ¡TODOS LOS EJEMPLOS EJECUTADOS EXITOSAMENTE!")
        print("=" * 80)
        print("Estos ejemplos demuestran las capacidades principales")
        print("de la implementación de Belcoin en Python.")
        print()
        print("Para más funcionalidades, consulta la documentación")
        print("o ejecuta la API completa con: python main.py")
        
    except Exception as e:
        print(f"❌ Error durante la ejecución de ejemplos: {e}")
        print("Asegúrate de que todas las dependencias estén instaladas:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    run_all_examples()
