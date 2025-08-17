"""
Archivo de configuración para Belcoin.
Contiene todos los parámetros principales de la blockchain.
"""

# Parámetros de la blockchain (basados en Bitcoin)
BLOCKCHAIN_CONFIG = {
    # Parámetros de bloques
    'BLOCK_TIME_TARGET': 600,  # 10 minutos en segundos
    'DIFFICULTY_ADJUSTMENT_INTERVAL': 2016,  # Bloques entre ajustes de dificultad
    'MAX_BLOCK_SIZE': 1024 * 1024,  # 1MB en bytes
    
    # Parámetros de recompensa
    'BLOCK_REWARD': 50.0,  # Recompensa inicial por bloque
    'HALVING_INTERVAL': 210000,  # Bloques entre halvings
    
    # Parámetros de minería
    'INITIAL_DIFFICULTY': 4,  # Dificultad inicial (número de ceros)
    'MAX_NONCE': 2**32 - 1,  # Valor máximo para nonce
    
    # Parámetros de transacciones
    'MIN_TRANSACTION_FEE': 0.0001,  # Tarifa mínima por transacción
    'MAX_TRANSACTIONS_PER_BLOCK': 1000,  # Máximo de transacciones por bloque
    
    # Parámetros de red
    'NETWORK_TIMEOUT': 30,  # Timeout para operaciones de red
    'SYNC_INTERVAL': 30,  # Intervalo de sincronización en segundos
    'NODE_CLEANUP_INTERVAL': 300,  # Intervalo de limpieza de nodos inactivos
}

# Configuración de la API
API_CONFIG = {
    'HOST': 'localhost',
    'PORT': 5000,
    'DEBUG': False,
    'CORS_ENABLED': True,
    'MAX_CONTENT_LENGTH': 16 * 1024 * 1024,  # 16MB
}

# Configuración de la red P2P
NETWORK_CONFIG = {
    'P2P_VERSION': '1.0.0',
    'P2P_SERVICES': 1,
    'MAX_CONNECTIONS': 125,
    'MIN_CONNECTIONS': 2,
    'BAN_TIME': 3600,  # 1 hora en segundos
}

# Configuración de wallets
WALLET_CONFIG = {
    'DEFAULT_WALLET_NAME': 'default',
    'KEY_SIZE': 256,  # Tamaño de clave en bits
    'ADDRESS_VERSION': '00',  # Versión para direcciones principales
    'COMPRESSED_PUBLIC_KEY': True,
}

# Configuración de minería
MINING_CONFIG = {
    'AUTO_MINING': False,
    'MINING_THREADS': 1,
    'MINING_BATCH_SIZE': 1000,
    'MINING_TIMEOUT': 300,  # 5 minutos
}

# Configuración de seguridad
SECURITY_CONFIG = {
    'SIGNATURE_ALGORITHM': 'ECDSA',
    'HASH_ALGORITHM': 'SHA256',
    'CURVE': 'secp256k1',
    'KEY_DERIVATION': 'BIP32',
}

# Configuración de logging
LOGGING_CONFIG = {
    'LEVEL': 'INFO',
    'FORMAT': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'FILE': 'belcoin.log',
    'MAX_SIZE': 10 * 1024 * 1024,  # 10MB
    'BACKUP_COUNT': 5,
}

# Configuración de persistencia
PERSISTENCE_CONFIG = {
    'SAVE_BLOCKCHAIN': True,
    'SAVE_WALLETS': True,
    'SAVE_UTXO_SET': True,
    'BACKUP_INTERVAL': 3600,  # 1 hora
    'DATA_DIRECTORY': './data',
}

# Configuración de desarrollo
DEV_CONFIG = {
    'FAST_MINING': False,  # Reduce dificultad para desarrollo
    'MOCK_NETWORK': False,  # Simula red para pruebas
    'DEBUG_TRANSACTIONS': True,
    'VERBOSE_LOGGING': False,
}

def get_config(section: str = None):
    """
    Obtiene la configuración completa o una sección específica.
    
    Args:
        section: Nombre de la sección de configuración
        
    Returns:
        Diccionario con la configuración solicitada
    """
    if section:
        return globals().get(f'{section.upper()}_CONFIG', {})
    else:
        # Retornar toda la configuración
        config = {}
        for key, value in globals().items():
            if key.endswith('_CONFIG'):
                section_name = key.replace('_CONFIG', '').lower()
                config[section_name] = value
        return config

def update_config(section: str, key: str, value):
    """
    Actualiza un valor específico en la configuración.
    
    Args:
        section: Nombre de la sección
        key: Clave a actualizar
        value: Nuevo valor
    """
    config_key = f'{section.upper()}_CONFIG'
    if config_key in globals():
        globals()[config_key][key] = value

def validate_config():
    """
    Valida que la configuración sea correcta.
    
    Returns:
        Lista de errores encontrados
    """
    errors = []
    
    # Validar parámetros de blockchain
    bc_config = BLOCKCHAIN_CONFIG
    if bc_config['BLOCK_TIME_TARGET'] <= 0:
        errors.append("BLOCK_TIME_TARGET debe ser mayor que 0")
    
    if bc_config['DIFFICULTY_ADJUSTMENT_INTERVAL'] <= 0:
        errors.append("DIFFICULTY_ADJUSTMENT_INTERVAL debe ser mayor que 0")
    
    if bc_config['BLOCK_REWARD'] <= 0:
        errors.append("BLOCK_REWARD debe ser mayor que 0")
    
    # Validar parámetros de API
    api_config = API_CONFIG
    if api_config['PORT'] < 1 or api_config['PORT'] > 65535:
        errors.append("PORT debe estar entre 1 y 65535")
    
    # Validar parámetros de red
    net_config = NETWORK_CONFIG
    if net_config['MAX_CONNECTIONS'] < net_config['MIN_CONNECTIONS']:
        errors.append("MAX_CONNECTIONS debe ser mayor que MIN_CONNECTIONS")
    
    return errors

def print_config_summary():
    """Imprime un resumen de la configuración actual."""
    print("🔧 CONFIGURACIÓN ACTUAL DE BELCOIN")
    print("=" * 50)
    
    # Blockchain
    bc = BLOCKCHAIN_CONFIG
    print(f"📦 Tiempo objetivo de bloque: {bc['BLOCK_TIME_TARGET']}s")
    print(f"🎯 Dificultad inicial: {bc['INITIAL_DIFFICULTY']}")
    print(f"🏆 Recompensa por bloque: {bc['BLOCK_REWARD']} BTC")
    print(f"📏 Tamaño máximo de bloque: {bc['MAX_BLOCK_SIZE']} bytes")
    
    # API
    api = API_CONFIG
    print(f"🌐 API: http://{api['HOST']}:{api['PORT']}")
    
    # Red
    net = NETWORK_CONFIG
    print(f"🔗 Versión P2P: {net['P2P_VERSION']}")
    print(f"📡 Conexiones máximas: {net['MAX_CONNECTIONS']}")
    
    # Minería
    mining = MINING_CONFIG
    print(f"⛏️ Minería automática: {'✅' if mining['AUTO_MINING'] else '❌'}")
    
    print("=" * 50)

if __name__ == "__main__":
    # Mostrar configuración y validar
    print_config_summary()
    
    errors = validate_config()
    if errors:
        print("\n❌ Errores en la configuración:")
        for error in errors:
            print(f"   - {error}")
    else:
        print("\n✅ Configuración válida")
