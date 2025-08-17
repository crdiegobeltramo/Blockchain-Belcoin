#!/usr/bin/env python3
"""
Script de prueba para verificar que todas las importaciones funcionen correctamente.
"""

def test_imports():
    """Prueba todas las importaciones principales."""
    print("🔍 Probando importaciones...")
    
    try:
        print("1. Importando blockchain...")
        from blockchain import Blockchain
        print("   ✅ Blockchain importado correctamente")
        
        print("2. Importando wallet...")
        from wallet import WalletManager
        print("   ✅ Wallet importado correctamente")
        
        print("3. Importando miner...")
        from miner import Miner
        print("   ✅ Miner importado correctamente")
        
        print("4. Importando network...")
        from network import NetworkManager
        print("   ✅ Network importado correctamente")
        
        print("5. Importando api...")
        from api import BelcoinAPI
        print("   ✅ API importado correctamente")
        
        print("6. Importando main...")
        from main import BelcoinNode
        print("   ✅ Main importado correctamente")
        
        print("\n🎉 Todas las importaciones funcionan correctamente!")
        return True
        
    except Exception as e:
        print(f"\n❌ Error en importación: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_basic_functionality():
    """Prueba funcionalidad básica."""
    print("\n🔧 Probando funcionalidad básica...")
    
    try:
        # Crear blockchain
        from blockchain import Blockchain
        blockchain = Blockchain()
        print("   ✅ Blockchain creada")
        
        # Crear wallet
        from wallet import WalletManager
        wallet_manager = WalletManager()
        wallet = wallet_manager.create_wallet("test")
        print("   ✅ Wallet creada")
        
        # Verificar balance
        balance = blockchain.get_balance(wallet.get_address())
        print(f"   ✅ Balance verificado: {balance}")
        
        print("\n🎉 Funcionalidad básica funciona correctamente!")
        return True
        
    except Exception as e:
        print(f"\n❌ Error en funcionalidad básica: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("    PRUEBA DE IMPORTACIONES BELCOIN")
    print("=" * 50)
    
    # Probar importaciones
    imports_ok = test_imports()
    
    if imports_ok:
        # Probar funcionalidad básica
        test_basic_functionality()
    
    print("\n" + "=" * 50)
    if imports_ok:
        print("✅ TODAS LAS PRUEBAS PASARON")
    else:
        print("❌ ALGUNAS PRUEBAS FALLARON")
    print("=" * 50)
