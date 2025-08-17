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

1. Clona este repositorio
2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

### Ejecutar el nodo principal:
```bash
python main.py
```

### Ejecutar un nodo minero:
```bash
python miner.py
```

### Ejecutar la interfaz web:
```bash
python web_interface.py
```

## Estructura del Proyecto

- `blockchain.py` - Implementación core de la blockchain
- `block.py` - Clase para bloques individuales
- `transaction.py` - Clase para transacciones
- `wallet.py` - Generación y gestión de wallets
- `miner.py` - Algoritmo de minería PoW
- `network.py` - Comunicación entre nodos
- `main.py` - Nodo principal de la red
- `web_interface.py` - Interfaz web para visualizar la blockchain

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
