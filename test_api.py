#!/usr/bin/env python3
"""
Script de prueba para la API de Belcoin.
Demuestra cómo interactuar con todos los endpoints.
"""

import requests
import json
import time
from typing import Dict, Any

class BelcoinAPITester:
    """Clase para probar la API de Belcoin."""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.session = requests.Session()
        
        # Headers para las peticiones
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
    
    def test_health_check(self) -> bool:
        """Prueba el endpoint de salud del sistema."""
        print("🏥 Probando health check...")
        
        try:
            response = self.session.get(f"{self.base_url}/health")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Sistema saludable: {data['status']}")
                print(f"   📊 Altura de blockchain: {data['blockchain_height']}")
                print(f"   💸 Transacciones pendientes: {data['pending_transactions']}")
                print(f"   ✅ Cadena válida: {data['is_chain_valid']}")
                return True
            else:
                print(f"❌ Health check falló: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error en health check: {e}")
            return False
    
    def test_blockchain_info(self) -> bool:
        """Prueba el endpoint de información de la blockchain."""
        print("\n📊 Probando información de blockchain...")
        
        try:
            response = self.session.get(f"{self.base_url}/blockchain")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Información obtenida:")
                print(f"   📦 Bloques totales: {data['total_blocks']}")
                print(f"   💸 Transacciones totales: {data['total_transactions']}")
                print(f"   ⏳ Transacciones pendientes: {data['pending_transactions']}")
                print(f"   🎯 Dificultad: {data['difficulty']}")
                print(f"   🏆 Recompensa por bloque: {data['block_reward']:.8f} BTC")
                return True
            else:
                print(f"❌ Error al obtener información: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def test_get_blocks(self) -> bool:
        """Prueba el endpoint de obtención de bloques."""
        print("\n📦 Probando obtención de bloques...")
        
        try:
            response = self.session.get(f"{self.base_url}/blocks")
            if response.status_code == 200:
                blocks = response.json()
                print(f"✅ {len(blocks)} bloques obtenidos")
                
                if blocks:
                    latest_block = blocks[-1]
                    print(f"   📦 Último bloque: #{latest_block['index']}")
                    print(f"   🔐 Hash: {latest_block['hash'][:20]}...")
                    print(f"   ⏰ Timestamp: {time.ctime(latest_block['timestamp'])}")
                
                return True
            else:
                print(f"❌ Error al obtener bloques: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def test_get_block_by_index(self, index: int = 0) -> bool:
        """Prueba el endpoint de obtención de bloque por índice."""
        print(f"\n🔍 Probando obtención de bloque #{index}...")
        
        try:
            response = self.session.get(f"{self.base_url}/blocks/{index}")
            if response.status_code == 200:
                block = response.json()
                print(f"✅ Bloque #{index} obtenido:")
                print(f"   🔐 Hash: {block['hash'][:20]}...")
                print(f"   🔗 Hash anterior: {block['previous_hash'][:20]}...")
                print(f"   ⏰ Timestamp: {time.ctime(block['timestamp'])}")
                print(f"   🎯 Nonce: {block['nonce']}")
                print(f"   💸 Transacciones: {len(block['transactions'])}")
                return True
            else:
                print(f"❌ Error al obtener bloque #{index}: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def test_create_wallet(self, name: str = "test_wallet") -> Dict[str, Any]:
        """Prueba el endpoint de creación de wallet."""
        print(f"\n👛 Probando creación de wallet '{name}'...")
        
        try:
            data = {"name": name}
            response = self.session.post(f"{self.base_url}/wallets", json=data)
            
            if response.status_code == 200:
                result = response.json()
                wallet_info = result['wallet']
                print(f"✅ Wallet creado exitosamente:")
                print(f"   📝 Nombre: {wallet_info['name']}")
                print(f"   🔑 Dirección: {wallet_info['address']}")
                print(f"   🔐 Clave pública: {wallet_info['public_key'][:20]}...")
                print(f"   🔒 Clave privada: {wallet_info['private_key'][:20]}...")
                return wallet_info
            else:
                print(f"❌ Error al crear wallet: {response.status_code}")
                return {}
        except Exception as e:
            print(f"❌ Error: {e}")
            return {}
    
    def test_get_wallets(self) -> bool:
        """Prueba el endpoint de obtención de wallets."""
        print("\n📋 Probando obtención de wallets...")
        
        try:
            response = self.session.get(f"{self.base_url}/wallets")
            if response.status_code == 200:
                wallets = response.json()
                print(f"✅ {len(wallets)} wallets encontrados:")
                
                for wallet in wallets:
                    print(f"   📝 {wallet['name']}: {wallet['address']} - {wallet['balance']:.8f} BTC")
                
                return True
            else:
                print(f"❌ Error al obtener wallets: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def test_get_wallet_balance(self, wallet_name: str) -> bool:
        """Prueba el endpoint de obtención de balance de wallet."""
        print(f"\n💰 Probando balance del wallet '{wallet_name}'...")
        
        try:
            response = self.session.get(f"{self.base_url}/wallets/{wallet_name}/balance")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Balance obtenido:")
                print(f"   📝 Wallet: {data['wallet']}")
                print(f"   🔑 Dirección: {data['address']}")
                print(f"   💰 Balance: {data['balance']:.8f} BTC")
                return True
            else:
                print(f"❌ Error al obtener balance: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def test_start_mining(self, wallet_name: str) -> bool:
        """Prueba el endpoint de inicio de minería."""
        print(f"\n⛏️ Probando inicio de minería con wallet '{wallet_name}'...")
        
        try:
            data = {"wallet_name": wallet_name}
            response = self.session.post(f"{self.base_url}/mining/start", json=data)
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Minería iniciada: {result['message']}")
                return True
            else:
                print(f"❌ Error al iniciar minería: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def test_get_mining_status(self) -> bool:
        """Prueba el endpoint de estado de minería."""
        print("\n📊 Probando estado de minería...")
        
        try:
            response = self.session.get(f"{self.base_url}/mining/status")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Estado de minería:")
                print(f"   ⛏️ Minando: {data['is_mining']}")
                print(f"   📦 Bloques minados: {data['blocks_mined']}")
                print(f"   ⏱️ Tiempo total: {data['total_mining_time']:.2f}s")
                print(f"   🎯 Dificultad: {data['current_difficulty']}")
                print(f"   🔑 Wallet: {data['wallet_address']}")
                return True
            else:
                print(f"❌ Error al obtener estado: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def test_stop_mining(self) -> bool:
        """Prueba el endpoint de detención de minería."""
        print("\n🛑 Probando detención de minería...")
        
        try:
            response = self.session.post(f"{self.base_url}/mining/stop")
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Minería detenida: {result['message']}")
                return True
            else:
                print(f"❌ Error al detener minería: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def test_network_info(self) -> bool:
        """Prueba el endpoint de información de red."""
        print("\n🌐 Probando información de red...")
        
        try:
            response = self.session.get(f"{self.base_url}/network")
            if response.status_code == 200:
                data = response.json()
                stats = data['stats']
                nodes = data['nodes']
                print(f"✅ Información de red:")
                print(f"   🆔 ID del nodo: {stats['node_id']}")
                print(f"   🌐 Nodos activos: {stats['active_nodes']}")
                print(f"   🔗 Nodos conocidos: {stats['known_nodes']}")
                print(f"   🔄 Sincronizando: {stats['is_syncing']}")
                print(f"   📡 Total de conexiones: {stats['total_connections']}")
                return True
            else:
                print(f"❌ Error al obtener información de red: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def test_explorer_address(self, address: str) -> bool:
        """Prueba el endpoint de exploración de dirección."""
        print(f"\n🔍 Probando exploración de dirección: {address[:20]}...")
        
        try:
            response = self.session.get(f"{self.base_url}/explorer/address/{address}")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Información de dirección:")
                print(f"   🔑 Dirección: {data['address']}")
                print(f"   💰 Balance: {data['balance']:.8f} BTC")
                print(f"   💸 Transacciones: {len(data['transactions'])}")
                return True
            else:
                print(f"❌ Error al explorar dirección: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def run_all_tests(self) -> bool:
        """Ejecuta todas las pruebas de la API."""
        print("🚀 INICIANDO PRUEBAS COMPLETAS DE LA API DE BELCOIN")
        print("=" * 70)
        
        tests_passed = 0
        total_tests = 0
        
        # Pruebas básicas
        if self.test_health_check():
            tests_passed += 1
        total_tests += 1
        
        if self.test_blockchain_info():
            tests_passed += 1
        total_tests += 1
        
        if self.test_get_blocks():
            tests_passed += 1
        total_tests += 1
        
        if self.test_get_block_by_index(0):
            tests_passed += 1
        total_tests += 1
        
        # Pruebas de wallets
        if self.test_get_wallets():
            tests_passed += 1
        total_tests += 1
        
        wallet_info = self.test_create_wallet("api_test_wallet")
        if wallet_info:
            tests_passed += 1
        total_tests += 1
        
        if self.test_get_wallet_balance("api_test_wallet"):
            tests_passed += 1
        total_tests += 1
        
        # Pruebas de minería
        if self.test_start_mining("api_test_wallet"):
            tests_passed += 1
        total_tests += 1
        
        time.sleep(2)  # Esperar un poco para que la minería se inicie
        
        if self.test_get_mining_status():
            tests_passed += 1
        total_tests += 1
        
        if self.test_stop_mining():
            tests_passed += 1
        total_tests += 1
        
        # Pruebas de red
        if self.test_network_info():
            tests_passed += 1
        total_tests += 1
        
        # Pruebas de exploración
        if wallet_info and self.test_explorer_address(wallet_info['address']):
            tests_passed += 1
        total_tests += 1
        
        # Resumen
        print("\n" + "=" * 70)
        print("📊 RESUMEN DE PRUEBAS")
        print("=" * 70)
        print(f"✅ Pruebas exitosas: {tests_passed}")
        print(f"❌ Pruebas fallidas: {total_tests - tests_passed}")
        print(f"📈 Porcentaje de éxito: {(tests_passed / total_tests) * 100:.1f}%")
        
        if tests_passed == total_tests:
            print("\n🎉 ¡TODAS LAS PRUEBAS PASARON EXITOSAMENTE!")
        else:
            print(f"\n⚠️ {total_tests - tests_passed} pruebas fallaron")
        
        return tests_passed == total_tests

def main():
    """Función principal."""
    print("🧪 TESTER DE API DE BELCOIN")
    print("=" * 50)
    
    # Verificar que la API esté ejecutándose
    base_url = input("Ingresa la URL base de la API (default: http://localhost:5000): ").strip()
    if not base_url:
        base_url = "http://localhost:5000"
    
    print(f"🔗 Conectando a: {base_url}")
    
    # Crear tester
    tester = BelcoinAPITester(base_url)
    
    try:
        # Ejecutar todas las pruebas
        success = tester.run_all_tests()
        
        if success:
            print("\n🎯 La API de Belcoin está funcionando correctamente")
        else:
            print("\n⚠️ Algunas pruebas fallaron. Revisa los logs para más detalles")
            
    except KeyboardInterrupt:
        print("\n\n🛑 Pruebas interrumpidas por el usuario")
    except Exception as e:
        print(f"\n❌ Error durante las pruebas: {e}")
        print("Asegúrate de que la API esté ejecutándose: python main.py")

if __name__ == "__main__":
    main()
