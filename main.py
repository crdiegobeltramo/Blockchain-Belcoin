#!/usr/bin/env python3
"""
Nodo principal de Belcoin - Implementación completa de blockchain en Python.
Este archivo ejecuta un nodo completo con todas las funcionalidades.
"""

import time
import threading
import argparse
import signal
import sys
from blockchain import Blockchain
from wallet import WalletManager
from miner import Miner
from network import NetworkManager
from api import BelcoinAPI

class BelcoinNode:
    """
    Nodo completo de Belcoin que integra todas las funcionalidades:
    - Blockchain
    - API REST
    - Red P2P
    - Minería
    - Gestión de wallets
    """
    
    def __init__(self, host: str = "localhost", port: int = 5000, 
                 enable_mining: bool = False, enable_network: bool = True):
        print("🚀 Iniciando nodo de Belcoin...")
        
        # Inicializar componentes principales
        self.blockchain = Blockchain()
        self.wallet_manager = WalletManager()
        self.network_manager = None
        self.miner = None
        self.api = None
        
        # Configuración
        self.host = host
        self.port = port
        self.enable_mining = enable_mining
        self.enable_network = enable_network
        
        # Estado del nodo
        self.is_running = False
        self.shutdown_event = threading.Event()
        
        # Configurar manejo de señales
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
        
        print("✅ Nodo de Belcoin inicializado correctamente")
    
    def start(self):
        """Inicia todos los servicios del nodo."""
        try:
            print("🔄 Iniciando servicios del nodo...")
            
            # Crear wallet por defecto si no existe
            if not self.wallet_manager.wallets:
                default_wallet = self.wallet_manager.create_wallet("default")
                print(f"💰 Wallet por defecto creado: {default_wallet.get_address()}")
            
            # Inicializar gestor de red
            if self.enable_network:
                self.network_manager = NetworkManager(self.blockchain, self.host, self.port)
                self.network_manager.start_network()
                print("🌐 Servicio de red iniciado")
            
            # Inicializar API
            self.api = BelcoinAPI(self.blockchain, self.wallet_manager)
            
            # Conectar componentes
            if self.network_manager:
                self.api.set_network_manager(self.network_manager)
            
            # Iniciar minería si está habilitada
            if self.enable_mining:
                self._start_mining()
            
            # Marcar nodo como ejecutándose
            self.is_running = True
            
            print("🎉 Nodo de Belcoin iniciado exitosamente!")
            print(f"📊 Blockchain: {len(self.blockchain.chain)} bloques")
            print(f"🔗 API disponible en: http://{self.host}:{self.port}")
            print(f"💰 Wallets disponibles: {len(self.wallet_manager.wallets)}")
            
            # Mostrar información del nodo
            self._show_node_info()
            
            # Iniciar API en un hilo separado
            api_thread = threading.Thread(target=self._run_api)
            api_thread.daemon = True
            api_thread.start()
            
            # Bucle principal del nodo
            self._main_loop()
            
        except Exception as e:
            print(f"❌ Error al iniciar el nodo: {e}")
            self.shutdown()
    
    def _start_mining(self):
        """Inicia la minería automática."""
        try:
            # Obtener wallet por defecto
            default_wallet = self.wallet_manager.get_wallet()
            if not default_wallet:
                print("⚠️ No hay wallet disponible para minería")
                return
            
            # Crear minero
            self.miner = Miner(self.blockchain, default_wallet)
            self.api.set_miner(self.miner)
            
            # Iniciar minería
            self.miner.start_mining()
            print(f"⛏️ Minería iniciada con wallet: {default_wallet.get_address()}")
            
        except Exception as e:
            print(f"❌ Error al iniciar minería: {e}")
    
    def _run_api(self):
        """Ejecuta la API en un hilo separado."""
        try:
            self.api.run(host=self.host, port=self.port, debug=False)
        except Exception as e:
            print(f"❌ Error en la API: {e}")
    
    def _main_loop(self):
        """Bucle principal del nodo."""
        print("🔄 Nodo ejecutándose... (Presiona Ctrl+C para detener)")
        
        try:
            while self.is_running and not self.shutdown_event.is_set():
                # Verificar estado de la blockchain
                if not self.blockchain.is_chain_valid():
                    print("⚠️ Advertencia: La cadena de bloques no es válida")
                
                # Mostrar estadísticas periódicamente
                if self._should_show_stats():
                    self._show_node_stats()
                
                # Pausa entre verificaciones
                time.sleep(30)
                
        except KeyboardInterrupt:
            print("\n🛑 Señal de interrupción recibida")
        except Exception as e:
            print(f"❌ Error en el bucle principal: {e}")
        finally:
            self.shutdown()
    
    def _should_show_stats(self) -> bool:
        """Determina si se deben mostrar estadísticas."""
        # Mostrar cada 5 minutos
        return int(time.time()) % 300 == 0
    
    def _show_node_info(self):
        """Muestra información inicial del nodo."""
        print("\n" + "="*50)
        print("📋 INFORMACIÓN DEL NODO")
        print("="*50)
        print(f"🆔 ID del nodo: {self.network_manager.node_id if self.network_manager else 'N/A'}")
        print(f"🌐 Host: {self.host}")
        print(f"🔌 Puerto: {self.port}")
        print(f"⛏️ Minería: {'✅ Habilitada' if self.enable_mining else '❌ Deshabilitada'}")
        print(f"🌐 Red P2P: {'✅ Habilitada' if self.enable_network else '❌ Deshabilitada'}")
        print(f"💰 Wallet por defecto: {self.wallet_manager.get_wallet().get_address() if self.wallet_manager.get_wallet() else 'N/A'}")
        print("="*50)
    
    def _show_node_stats(self):
        """Muestra estadísticas del nodo."""
        try:
            print("\n" + "📊 ESTADÍSTICAS DEL NODO")
            print("-" * 30)
            
            # Estadísticas de blockchain
            blockchain_info = self.blockchain.get_blockchain_info()
            print(f"📦 Bloques totales: {blockchain_info['total_blocks']}")
            print(f"💸 Transacciones totales: {blockchain_info['total_transactions']}")
            print(f"⏳ Transacciones pendientes: {blockchain_info['pending_transactions']}")
            print(f"🎯 Dificultad actual: {blockchain_info['difficulty']}")
            print(f"🏆 Recompensa por bloque: {blockchain_info['block_reward']:.8f} BTC")
            
            # Estadísticas de red
            if self.network_manager:
                network_stats = self.network_manager.get_network_stats()
                print(f"🌐 Nodos activos: {network_stats['active_nodes']}")
                print(f"🔗 Nodos conocidos: {network_stats['known_nodes']}")
            
            # Estadísticas de minería
            if self.miner and self.miner.is_mining:
                mining_stats = self.miner.get_mining_stats()
                print(f"⛏️ Bloques minados: {mining_stats['blocks_mined']}")
                print(f"⏱️ Tiempo total de minería: {mining_stats['total_mining_time']:.2f}s")
                print(f"🚀 Hashrate: {mining_stats['hashrate']:.2f} bloques/hora")
            
            # Balance del wallet por defecto
            default_wallet = self.wallet_manager.get_wallet()
            if default_wallet:
                balance = self.blockchain.get_balance(default_wallet.get_address())
                print(f"💰 Balance del wallet por defecto: {balance:.8f} BTC")
            
            print("-" * 30)
            
        except Exception as e:
            print(f"❌ Error al mostrar estadísticas: {e}")
    
    def _signal_handler(self, signum, frame):
        """Maneja señales de terminación."""
        print(f"\n🛑 Señal {signum} recibida, cerrando nodo...")
        self.shutdown()
    
    def shutdown(self):
        """Detiene todos los servicios del nodo."""
        print("🔄 Cerrando nodo de Belcoin...")
        
        try:
            # Detener minería
            if self.miner and self.miner.is_mining:
                self.miner.stop_mining()
                print("⛏️ Minería detenida")
            
            # Detener red
            if self.network_manager:
                self.network_manager.stop_network()
                print("🌐 Servicio de red detenido")
            
            # Marcar nodo como detenido
            self.is_running = False
            self.shutdown_event.set()
            
            print("✅ Nodo de Belcoin cerrado correctamente")
            
        except Exception as e:
            print(f"❌ Error al cerrar el nodo: {e}")
        
        finally:
            sys.exit(0)

def main():
    """Función principal del programa."""
    parser = argparse.ArgumentParser(description="Nodo de Belcoin - Blockchain en Python")
    
    parser.add_argument("--host", default="localhost", 
                       help="Host para el nodo (default: localhost)")
    parser.add_argument("--port", type=int, default=5000,
                       help="Puerto para el nodo (default: 5000)")
    parser.add_argument("--mining", action="store_true",
                       help="Habilitar minería automática")
    parser.add_argument("--no-network", action="store_true",
                       help="Deshabilitar red P2P")
    parser.add_argument("--difficulty", type=int, default=4,
                       help="Dificultad inicial de minería (default: 4)")
    
    args = parser.parse_args()
    
    try:
        # Crear e iniciar nodo
        node = BelcoinNode(
            host=args.host,
            port=args.port,
            enable_mining=args.mining,
            enable_network=not args.no_network
        )
        
        # Configurar dificultad si se especifica
        if args.difficulty != 4:
            node.blockchain.difficulty = args.difficulty
            print(f"🎯 Dificultad configurada a: {args.difficulty}")
        
        # Iniciar nodo
        node.start()
        
    except KeyboardInterrupt:
        print("\n🛑 Programa interrumpido por el usuario")
    except Exception as e:
        print(f"❌ Error fatal: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
