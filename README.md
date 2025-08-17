# Belcoin - Implementación de Blockchain en Python

Belcoin es una implementación completa de blockchain inspirada en Bitcoin, desarrollada en Python. Esta implementación incluye todas las características principales de Bitcoin:

## Características Principales

- **Minería de bloques** con algoritmo Proof of Work (PoW)
- **Transacciones** con firmas digitales ECDSA
- **Wallet** para generar pares de claves pública/privada
- **Mempool** para transacciones pendientes
- **Consenso** de red distribuida
- **API REST** para interactuar con la blockchain
- **Interfaz web** para visualizar la blockchain

## Parámetros de Bitcoin Implementados

- **Tiempo objetivo de bloque**: 10 minutos
- **Dificultad de minería**: ajuste automático cada 2016 bloques
- **Recompensa de bloque**: 50 Belcoins (halving cada 210,000 bloques)
- **Tamaño máximo de bloque**: 1MB
- **Algoritmo de hash**: SHA-256
- **Firma digital**: ECDSA con curva secp256k1

## Instalación

### Opción 1: Instalación Rápida (Recomendada)

**Windows:**
```bash
# Hacer doble clic en run.bat
# O ejecutar desde la línea de comandos:
run.bat
```

**Linux/Mac:**
```bash
# Dar permisos de ejecución:
chmod +x run.sh

# Ejecutar:
./run.sh
```

### Opción 2: Instalación Avanzada

1. Clona este repositorio:
```bash
git clone https://github.com/tu_usuario/belcoin-blockchain.git
cd belcoin-blockchain
```

2. Ejecuta el instalador avanzado:
```bash
python installer.py
```

3. O instala manualmente:
```bash
pip install -r requirements.txt
```

## Uso

### Ejecutar el nodo principal:
```bash
# Opción 1: Directamente
python main.py

# Opción 2: Si instalaste como paquete
belcoin

# Opción 3: Usando los scripts de ejecución
# Windows: run.bat
# Linux/Mac: ./run.sh
```

### Ejecutar demostraciones:
```bash
# Demostración básica
python demo.py

# Si instalaste como paquete
belcoin-demo

# Ejemplos avanzados
python examples.py
```

### Ejecutar tests:
```bash
# Test de la API
python test_api.py

# Si instalaste como paquete
belcoin-test
```

## Opciones de Instalación Avanzadas

### 1. Instalación como Paquete Python
```bash
# Instalar en modo desarrollo
pip install -e .

# Ahora puedes usar los comandos:
belcoin          # Iniciar nodo
belcoin-demo     # Ejecutar demostración
belcoin-test     # Ejecutar tests
```

### 2. Crear Ejecutable Standalone
```bash
# Usar el script de construcción
python build.py executable

# O manualmente con PyInstaller
pip install pyinstaller
pyinstaller --onefile --name belcoin main.py
```

### 3. Crear Instalador de Windows
```bash
# Requiere NSIS instalado
python installer.py
# Selecciona opción 3
```

### 4. Crear Versión Portable
```bash
python installer.py
# Selecciona opción 4
```

## Estructura del Proyecto

- `blockchain.py` - Implementación core de la blockchain
- `block.py` - Clase para bloques individuales
- `transaction.py` - Clase para transacciones
- `wallet.py` - Generación y gestión de wallets
- `miner.py` - Algoritmo de minería PoW
- `network.py` - Comunicación entre nodos
- `main.py` - Nodo principal de la red
- `api.py` - API REST para interactuar con la blockchain
- `demo.py` - Demostraciones del sistema
- `examples.py` - Ejemplos de uso programático
- `installer.py` - Instalador avanzado
- `build.py` - Script de construcción
- `run.bat` / `run.sh` - Scripts de ejecución rápida

## API Endpoints

- `GET /blocks` - Obtener todos los bloques
- `GET /blocks/<hash>` - Obtener bloque específico
- `POST /transactions` - Crear nueva transacción
- `GET /pending` - Obtener transacciones pendientes
- `GET /balance/<address>` - Obtener balance de una dirección

## Contribuir

Las contribuciones son bienvenidas. Por favor, abre un issue o pull request.

## Licencia

MIT License
