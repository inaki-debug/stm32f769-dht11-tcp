# Monitor de Temperatura y Humedad (DHT11) sobre TCP/IP con STM32F769

Proyecto de sistemas embebidos que lee temperatura y humedad desde un sensor **DHT11** usando un microcontrolador **STM32F769NIH6 (STM32F769I-DISCO)** y envía las lecturas cada 2 segundos hacia una PC mediante **TCP/IP (LwIP Raw API, sin FreeRTOS)**.

## Arquitectura

* **STM32F769I-DISCO (Cliente TCP):** IP estática `192.168.50.10`. Se conecta al servidor, lee el DHT11 usando temporización por microsegundos (`TIM6`) y envía los datos con reconexión automática.
* **PC (Servidor TCP):** IP estática `192.168.50.1`, puerto `5000`. Recibe y muestra las lecturas en consola mediante Python (o Hercules TCP Server).

## Conexiones de Hardware

| Pin DHT11 | Pin STM32F769I-DISCO | GPIO |
| :--- | :--- | :--- |
| `VCC` | `3V3` | — |
| `GND` | `GND` | — |
| `DATA` | `D4` (header Arduino) | `PJ0` |

* Cable Ethernet directo conectado entre el puerto RJ45 de la placa y la PC.

## Configuración clave en STM32CubeMX

* **Reloj:** HSE en `BYPASS Clock Source` (25 MHz) → `HCLK = 216 MHz`, `APB1 Timers = 108 MHz`.
* **Cortex-M7:** `CPU ICache = Enabled`, `CPU DCache = Disabled` (evita incoherencias con el DMA de Ethernet).
* **Timer (`TIM6`):** Prescaler `107` (1 tick = 1 µs) para el protocolo del DHT11.
* **Ethernet (`ETH`):** Modo `RMII` en `Polling Mode`, PHY `LAN8742` (`PHY Address = 0`), pines de transmisión en `PG11`, `PG13` y `PG14` (`Very High` speed).
* **LwIP:** `NO_SYS = 1` (sin FreeRTOS), DHCP desactivado, IP `192.168.50.10`, máscara `255.255.255.0`, gateway `192.168.50.1`.
* **Linker Script (`STM32F769NIHX_FLASH.ld`):** Incluye la sección `.lwip_sec (NOLOAD)` para ubicar `.RxDecripSection` (`0x2007C000`) y `.TxDecripSection` (`0x2007C0A0`) en SRAM2.

## Uso

### 1. Configurar red en la PC
Asignar IP estática al adaptador Ethernet:
* **IP:** `192.168.50.1`
* **Máscara:** `255.255.255.0`
* **Puerta de enlace:** *(vacía)*

### 2. Cargar el firmware
1. Importar la carpeta `firmware/` en **STM32CubeIDE** (*File → Open Projects from File System*).
2. Compilar y flashear en la STM32F769I-DISCO.
3. Verificar conectividad con `ping 192.168.50.10`.

### 3. Ejecutar el servidor TCP
```bash
python3 server/servidor_dht11.py