#!/usr/bin/env python3
"""
Script de instalación para Belcoin.
Configura el entorno y verifica las dependencias.
"""

import os
import sys
import subprocess
import platform
import importlib.util

def check_python_version():
    """Verifica que la versión de Python sea compatible."""
    print("🐍 Verificando versión de Python...")
    
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 o superior es requerido")
        print(f"   Versión actual: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detectado")
    return True

def check_dependencies():
    """Verifica que las dependencias estén instaladas."""
    print("\n📦 Verificando dependencias...")
    
    required_packages = [
        'cryptography',
        'ecdsa', 
        'base58',
        'requests',
        'flask',
        'flask_cors'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.util.find_spec(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - No encontrado")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️ Paquetes faltantes: {', '.join(missing_packages)}")
        return False
    
    print("\n✅ Todas las dependencias están instaladas")
    return True

def install_dependencies():
    """Instala las dependencias faltantes."""
    print("\n🔧 Instalando dependencias...")
    
    try:
        # Actualizar pip
        print("📥 Actualizando pip...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        
        # Instalar dependencias desde requirements.txt
        if os.path.exists("requirements.txt"):
            print("📥 Instalando dependencias desde requirements.txt...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        else:
            print("📥 Instalando dependencias manualmente...")
            packages = [
                "cryptography>=41.0.0",
                "ecdsa>=0.18.0", 
                "base58>=2.1.0",
                "requests>=2.31.0",
                "flask>=3.0.0",
                "flask-cors>=4.0.0"
            ]
            
            for package in packages:
                print(f"📦 Instalando {package}...")
                subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        
        print("✅ Dependencias instaladas correctamente")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al instalar dependencias: {e}")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False

def create_directories():
    """Crea los directorios necesarios."""
    print("\n📁 Creando directorios...")
    
    directories = [
        "data",
        "logs", 
        "wallets",
        "backups"
    ]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Directorio creado: {directory}")
        else:
            print(f"📁 Directorio ya existe: {directory}")
    
    return True

def create_sample_config():
    """Crea un archivo de configuración de ejemplo."""
    print("\n⚙️ Creando configuración de ejemplo...")
    
    config_content = """# Configuración de ejemplo para Belcoin
# Copia este archivo a config_local.py y modifícalo según tus necesidades

# Configuración de la API
API_HOST = 'localhost'
API_PORT = 5000
API_DEBUG = False

# Configuración de minería
ENABLE_MINING = False
MINING_DIFFICULTY = 4

# Configuración de red
ENABLE_NETWORK = True
NETWORK_HOST = 'localhost'
NETWORK_PORT = 5000

# Configuración de persistencia
DATA_DIRECTORY = './data'
BACKUP_INTERVAL = 3600  # 1 hora
"""
    
    config_file = "config_local.py"
    if not os.path.exists(config_file):
        with open(config_file, "w") as f:
            f.write(config_content)
        print(f"✅ Archivo de configuración creado: {config_file}")
    else:
        print(f"📄 Archivo de configuración ya existe: {config_file}")
    
    return True

def run_tests():
    """Ejecuta pruebas básicas para verificar la instalación."""
    print("\n🧪 Ejecutando pruebas básicas...")
    
    try:
        # Importar módulos principales
        print("📚 Importando módulos...")
        
        from blockchain import Blockchain
        from wallet import WalletManager
        from miner import Miner
        from network import NetworkManager
        from api import BelcoinAPI
        
        print("✅ Todos los módulos se importaron correctamente")
        
        # Crear instancias básicas
        print("🔧 Creando instancias...")
        
        blockchain = Blockchain()
        wallet_manager = WalletManager()
        
        print(f"✅ Blockchain creada con {len(blockchain.chain)} bloques")
        print(f"✅ Wallet manager creado")
        
        # Crear wallet de prueba
        test_wallet = wallet_manager.create_wallet("test")
        print(f"✅ Wallet de prueba creado: {test_wallet.get_address()}")
        
        print("✅ Todas las pruebas pasaron exitosamente")
        return True
        
    except Exception as e:
        print(f"❌ Error en las pruebas: {e}")
        return False

def show_usage_instructions():
    """Muestra instrucciones de uso."""
    print("\n📖 INSTRUCCIONES DE USO")
    print("=" * 50)
    
    print("🚀 Para ejecutar el nodo principal:")
    print("   python main.py")
    print()
    
    print("⛏️ Para ejecutar con minería habilitada:")
    print("   python main.py --mining")
    print()
    
    print("🌐 Para ejecutar en un puerto específico:")
    print("   python main.py --port 5001")
    print()
    
    print("🔧 Para ver todas las opciones:")
    print("   python main.py --help")
    print()
    
    print("🎭 Para ejecutar la demostración:")
    print("   python demo.py")
    print()
    
    print("⚙️ Para ver la configuración:")
    print("   python config.py")
    print()
    
    print("📊 La API estará disponible en:")
    print("   http://localhost:5000")
    print()
    
    print("🔗 Endpoints principales:")
    print("   GET  /blockchain          - Información de la blockchain")
    print("   GET  /blocks              - Lista de bloques")
    print("   GET  /transactions        - Transacciones pendientes")
    print("   GET  /wallets             - Lista de wallets")
    print("   POST /wallets             - Crear nuevo wallet")
    print("   POST /mining/start        - Iniciar minería")
    print("   GET  /health              - Estado del sistema")
    print()

def main():
    """Función principal de instalación."""
    print("🚀 INSTALADOR DE BELCOIN")
    print("=" * 50)
    print("Configurando el entorno de Belcoin...")
    print("=" * 50)
    
    # Verificar Python
    if not check_python_version():
        print("\n❌ Instalación fallida: Versión de Python incompatible")
        sys.exit(1)
    
    # Verificar dependencias
    if not check_dependencies():
        print("\n⚠️ Algunas dependencias están faltando")
        response = input("¿Deseas instalarlas automáticamente? (s/n): ").lower()
        
        if response in ['s', 'si', 'sí', 'y', 'yes']:
            if not install_dependencies():
                print("\n❌ Instalación fallida: No se pudieron instalar las dependencias")
                sys.exit(1)
        else:
            print("\n❌ Instalación cancelada por el usuario")
            sys.exit(1)
    
    # Crear directorios
    if not create_directories():
        print("\n❌ Instalación fallida: No se pudieron crear los directorios")
        sys.exit(1)
    
    # Crear configuración
    if not create_sample_config():
        print("\n❌ Instalación fallida: No se pudo crear la configuración")
        sys.exit(1)
    
    # Ejecutar pruebas
    if not run_tests():
        print("\n❌ Instalación fallida: Las pruebas fallaron")
        sys.exit(1)
    
    # Mostrar instrucciones
    show_usage_instructions()
    
    print("🎉 ¡INSTALACIÓN COMPLETADA EXITOSAMENTE!")
    print("=" * 50)
    print("Belcoin está listo para usar.")
    print("Ejecuta 'python main.py' para iniciar el nodo.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Instalación interrumpida por el usuario")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error inesperado durante la instalación: {e}")
        sys.exit(1)
