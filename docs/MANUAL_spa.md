# Manual de usuario e instalación de NEXUSWAVE

[English](MANUAL.md) | **Español** | [Deutsch](MANUAL_deu.md) | [Français](MANUAL_fra.md) | [Italiano](MANUAL_ita.md) | [日本語](MANUAL_jpn.md) | [简体中文](MANUAL_zho.md) | [Português](MANUAL_por.md)

## Antes de empezar

* Este manual describe la rama `main` de los repositorios después de la versión 0.0.2. **Mucho de ello no está en ninguna versión publicada**: los paquetes 0.0.2 son anteriores (el paquete 0.0.2 del servidor no sirve para el instalador), así que se compila desde el código.
* **Se ha probado muy poco en hardware real**: en banco, el firmware de la pantalla arranca y muestra sus páginas, y el servidor y Studio funcionan en una Raspberry Pi Compute Module 5; no se ha probado ninguna placa de nodo ni ningún transmisor. Los datos de radio que se ven hoy son simulados.
* NEXUSWAVE trabaja con la señal MPX en banda base. No genera ni amplifica RF. Las protecciones críticas son físicas o están en un controlador independiente, y ningún rol ni orden las anula.

## Qué se puede usar hoy

| Pieza | Qué hace hoy |
|---|---|
| NEXUSWAVE-SERVER | guarda nodos, alarmas, órdenes y cuentas; API HTTP y WebSocket |
| NEXUSWAVE-STUDIO | consola web: nodos, alarmas, cadena de audio, cuentas, actualizaciones, sistema |
| NEXUSWAVE-MONITORING | un programa que genera alarmas a partir de las lecturas de los nodos |
| Firmware de nodos (ESP32-P4-ETH) | red, ajustes por el puerto serie y actualizaciones firmadas; la función de cada nodo no se ejecuta en la placa (NODE-IP-MPX calcula su cadena de audio y la descarta) |
| NEXUSWAVE-HMI-LOCAL | estado, alarmas y, si se activan, acciones del operador en una pantalla de 7 pulgadas; no ejecutado en la placa |
| NEXUSWAVE-HMI-NETWORK | lo mismo en un panel autónomo de 10,1 pulgadas por red; no ejecutado en la placa |
| NEXUSWAVE-ANDROID | aplicación del teléfono: estado, alarmas, cadenas y órdenes confirmadas; sin versión publicada, se compila |
| NEXUSWAVE-IOS | aplicación para iPhone, adaptación de la del teléfono: estado, alarmas, cadenas y órdenes confirmadas; se compila desde el código, sin probar en un iPhone |
| NEXUSWAVE-WATCH-ANDROID | estado, alarmas, cadenas y RDS; reconoce alarmas tras una confirmación; sin release, se compila desde el código |
| NEXUSWAVE-AUDIO-DSP | librerías: MPX, RDS y un procesador de audio para radiodifusión; sin interfaz propia |

## Probarlo en un solo ordenador

Hacen falta git y Node.js 22 o posterior. Clona NEXUSWAVE-SERVER y NEXUSWAVE-STUDIO uno al lado del otro.

1. Arranca el servidor con datos de cadena inventados. Los dos tokens son palabras tuyas de 24 caracteres o más, distintas entre sí. Linux o macOS:

   ```bash
   cd NEXUSWAVE-SERVER
   npm ci && npm run build
   NEXUSWAVE_SIMULATE_CHAIN=1 NEXUSWAVE_DATA_DIR=../nexuswave-data \
   NEXUSWAVE_ADMIN_TOKEN=<tu-token-de-administrador> NEXUSWAVE_INGEST_TOKEN=<tu-token-de-envio> npm start
   ```

   En PowerShell de Windows define antes cada variable (`$env:NEXUSWAVE_SIMULATE_CHAIN="1"`, etc.) y después ejecuta `npm start`. El servidor responde en `http://127.0.0.1:18190`, solo en este ordenador. Lee sus ajustes del entorno; `.env.example` los enumera todos.

2. En una segunda terminal arranca Studio y abre `http://127.0.0.1:5188`:

   ```bash
   cd NEXUSWAVE-STUDIO
   npm ci && npm run dev
   ```

3. Para ver nodos en la lista, clona NEXUSWAVE-TEST (Python 3.11 o posterior) y envía latidos simulados, con el mismo token de envío en `NEXUSWAVE_INGEST_TOKEN`:

   ```bash
   cd NEXUSWAVE-TEST
   python -m pip install .
   python -m nexuswave_test.drive sim-1 sim-2 --count 100 --interval 5
   ```

## Instalar en una máquina Linux

Para una máquina con systemd que quede encendida. Se ha probado en máquinas desechables de GitHub Actions, no en hardware arm64 real. Hacen falta Node.js 22 o posterior con npm, `openssl`, `tar` y acceso al registro de npm.

1. Genera los dos paquetes desde `main`, con la versión que diga `nexuswave.project.json` (aquí 0.0.2):

   ```bash
   cd NEXUSWAVE-SERVER && npm ci && npm run build
   tar -czf nexuswave-server-0.0.2.tgz dist package.json package-lock.json LICENSE
   cd ../NEXUSWAVE-STUDIO && npm ci && npm run build
   tar -czf nexuswave-studio-0.0.2.tgz dist nginx LICENSE
   ```

2. Mira lo que haría el instalador. No cambia nada:

   ```bash
   cd ../NEXUSWAVE-SERVER
   ./deploy/install.sh --plan --lan --server nexuswave-server-0.0.2.tgz --studio ../NEXUSWAVE-STUDIO/nexuswave-studio-0.0.2.tgz
   ```

3. Instala con la misma línea, sin `--plan` y con `sudo` delante. Avisa de que no hay `SHA256SUMS`, porque los paquetes los has generado tú.

Sin `--lan`, Studio solo responde en la propia máquina. El instalador no toca el cortafuegos: abre tú el puerto TCP 18543 si tienes uno. Al terminar imprime la dirección y la huella SHA-256 del certificado que ha creado; compárala con la que muestra el navegador antes de aceptarlo.

Los programas quedan en `/opt/nexuswave`, los datos en `/var/lib/nexuswave` y los ajustes en `/opt/nexuswave/etc`. Los servicios son `nexuswave-server`, `nexuswave-web` y `nexuswave-maintenance`. Para ver qué ha pasado: `journalctl -u nexuswave-server -u nexuswave-web`. Cómo quitarlo: `docs/DEPLOY.md` del servidor.

## Cuentas y roles

No hay ninguna cuenta por defecto. Una instalación pide iniciar sesión para leer.

1. Obtén el token de administrador: `sudo grep ADMIN_TOKEN /opt/nexuswave/etc/server.env` (en tu propio ordenador es el que elegiste).
2. En Studio abre **Cuentas**, usa el campo del token de administrador y crea la primera cuenta, que debe ser de administrador. Las contraseñas tienen de 12 a 128 caracteres.
3. Entra. Cada persona puede activar un **segundo factor** (apagado por defecto) con una aplicación de autenticación, y debe guardar los diez códigos de recuperación, que se muestran una sola vez.

| Rol | Lee | Reconoce alarmas, envía órdenes | Registro de auditoría, panel de sistema, buscar actualizaciones | Cuentas, instalar actualizaciones, copia |
|---|---|---|---|---|
| administrador | sí | sí | sí | sí |
| técnico | sí | sí | sí | no |
| operador | sí | sí | no | no |
| observador | sí | no | no | no |

Un operador envía todas las órdenes salvo `restart`: solo un administrador o un técnico reinician un nodo. Además, el servidor atiende como máximo 300 peticiones por minuto de una misma dirección (`NEXUSWAVE_RATE_LIMIT_PER_MINUTE`, `0`: sin límite).

La sesión vive solo en la página: al recargar se cierra. El token de administrador sigue valiendo y es la forma de volver a entrar si se pierde una contraseña o un segundo factor.

## Usar Studio

El idioma se elige arriba (ocho idiomas), junto al tema de colores.

* **Resumen**: todos los nodos de los que el servidor tiene noticia, en línea o fuera de línea.
* **Alarmas**: las activas, primero las peores, con qué hacer, y el historial.
* **Cadena de audio**: nivel, deriva de reloj, paquetes recibidos y perdidos, limitador de picos y RDS de cada nodo. Los valores marcados como simulados no se han medido. Los nodos reales solo llegan a esta vista a través de un broker MQTT (`NEXUSWAVE_MQTT_URL`), y ningún firmware de nodo publica todavía en él.
* **Cuentas**, **Actualizaciones**, **Sistema** y **Ayuda y acerca de**.
* **RDS**: comprueba los ajustes RDS de una emisora, los guarda en un fichero y lo vuelve a abrir. Un operador, técnico o administrador con sesión puede además enviarlos a un nodo RDS a través del servidor, tras elegir el nodo y confirmar; la respuesta del nodo aparece con las órdenes a nodos. El envío no se ha probado con un nodo real; NEXUSWAVE-NODE-RDS describe los ajustes en `docs/RDS.md`, y la subportadora aún no se genera en su chip.

En Studio, un administrador, técnico u operador con sesión puede identificar un nodo y parar un transmisor (reiniciar solo se ofrece a administradores y técnicos). Studio nunca arranca un transmisor.

## Alarmas

El servidor guarda las alarmas que se le envían; él no mide nada. **Reconocer una alarma no la borra**: sigue activa hasta que quien la generó diga que ha terminado.

NEXUSWAVE-MONITORING las genera: silencio, nivel, desviación de frecuencia, piloto estéreo, inyección de RDS, temperatura, búfer, pérdida de paquetes, deriva de reloj y falta de datos. Los límites están en su `config/service.json`; son valores de partida para la simulación, no contrastados con ningún instrumento.

```bash
cd NEXUSWAVE-MONITORING
python -m pip install -e .
NEXUSWAVE_INGEST_TOKEN=<tu-token-de-envio> python -m nexuswave_monitoring serve --server http://127.0.0.1:18190 --chain
```

Toma las lecturas de la entrada estándar (un mensaje por línea) y, con `--chain`, de la cadena de audio del servidor. Con un servidor que pide token de lectura, define también `NEXUSWAVE_READ_TOKEN`. `--dry-run` solo imprime. Se puede producir un fallo inventado con `monitor_sim` de NEXUSWAVE-NODE-MONITOR (CMake y un compilador de C++17):

```bash
cmake -S . -B build && cmake --build build
build/tests/monitor_sim silence 90 0 --live | python -m nexuswave_monitoring serve --dry-run
```

## Órdenes a los nodos

Solo por la API (`POST /api/v1/nodes/{node_id}/commands`), con una cuenta iniciada o el token de administrador, y con un broker MQTT configurado. Las órdenes son `identify`, `restart`, `transmitter.start` y `transmitter.stop`. `transmitter.start` enciende la RF y exige `"confirm": true`. El servidor nunca envía una orden por su cuenta.

**Ningún firmware de nodo recibe órdenes todavía**, así que con placas reales una orden acaba en `timed_out`. Eso significa que el servidor no sabe qué ha pasado, no que no haya pasado nada. El nodo de control del transmisor tiene la lógica de respuesta solo como software en un PC, sobre una secuencia de encendido simulada; el arranque necesita además un permiso local apagado por defecto.

## Copia, actualizaciones y diagnóstico

* **Copia** (administrador): cuentas y lista de nodos, cifradas con una frase de paso de 12 caracteres o más que no se guarda en ningún sitio. No incluye las alarmas, el registro de auditoría ni `server.env`: cópialos aparte. Una restauración cierra todas las sesiones.
* **Actualizaciones**: desde las versiones publicadas en GitHub o desde un archivo firmado, las dos **apagadas** hasta activarlas en `server.env` y `maintenance.env` (`docs/UPDATES.md` del servidor). Se rechaza un paquete sin firma válida de la clave configurada en la máquina; si la versión nueva no responde, se vuelve a la anterior.
* **Sistema** (administrador o técnico): estado, registro del servidor y un archivo de diagnóstico sin secretos ni direcciones (sí nombra los nodos). El botón de reinicio solo aparece con `NEXUSWAVE_RESTART=1`.

## Nodos

Los cinco nodos (IP-MPX, RDS, AUDIO-PROCESSOR, MONITOR, TRANSMITTER-CONTROL) tienen firmware para la **Waveshare ESP32-P4-ETH**. Nada de él se ha ejecutado en una placa. El `docs/FLASHING.md` de cada repositorio tiene los pasos: obtén las imágenes de su flujo `Firmware build (manual)`, comprueba `SHA256SUMS`, averigua la revisión del chip con `esptool`, graba la imagen `-complete.bin` en la dirección 0, abre el puerto serie a 115200 baudios y escribe `help`, `set`, `status` y `reboot`. La red es DHCP salvo que se fije una dirección. Las actualizaciones por red están apagadas por defecto.

Un nodo no se anuncia al servidor: no aparecerá en Studio. NODE-IP-MPX puede abrir una entrada de audio RTP (UDP 5004, apagada por defecto), pero de la placa no sale audio ni RF.

## Pantalla, teléfono y reloj

* **Pantalla** (Guition JC1060P470C): muestra la cadena de audio, los nodos y las alarmas leídos del servidor por HTTP sin cifrar; solo lee salvo que se activen las acciones del operador. Compílala con el flujo `Firmware check` y sigue `docs/SCREEN.md`; guarda antes una copia de la memoria flash. Sus ajustes, con la contraseña del Wi-Fi y el token, se guardan sin cifrar. El servidor de una instalación solo escucha HTTP sin cifrar en su propia máquina, así que tal como queda instalado una pantalla en la red no puede alcanzarlo. La sesión del operador se cierra a los 15 minutos sin tocar la pantalla (se ajusta en ella; 0: nunca) y al rol operador no se le ofrece reiniciar un nodo.
* **Teléfono** (Android 8 o posterior): compila con `./gradlew assembleDebug` (SDK de Android y JDK 21) e instala el APK. Escribe la dirección HTTPS (puerto 18543) y la huella del certificado, y entra. Muestra el enlace, los nodos, las alarmas, el audio y el RDS y las cadenas principal y de reserva; los roles autorizados reconocen alarmas, dan órdenes, buscan e instalan actualizaciones y guardan una copia. Una emisión solo arranca si la permites en la página de órdenes y la confirmas.
* **Reloj**: compila con `./gradlew -PnexuswaveWear :wear:assembleDebug` e instala el APK. Se conecta por HTTPS (puerto 18543) después de que compares la huella del certificado, inicia sesión o toma la sesión que envía el móvil. Muestra los nodos, los niveles de audio y el RDS, las alarmas y las cadenas, y reconoce una alarma tras una confirmación si el rol puede; no envía órdenes a nodos ni a cadenas. No ha funcionado en un reloj.

## Actualizador y herramientas

* **NEXUSWAVE-UPDATER** instala y actualiza los repositorios en un ordenador (Python). Ejecuta una vez `build.bat` o `./build.sh` y luego `run-gui.vbs` o `./run.sh`; en una terminal, `run.bat --cli status`. Solo actualiza lo que le pides.
* **NEXUSWAVE-TOOLS**: tras `python -m pip install .`, `python -m nexuswave_tools server` dice si un servidor responde y qué nodos están en línea.

## Procesador de audio

NEXUSWAVE-AUDIO-DSP tiene un procesador de audio por software: ganancia de entrada, control automático de ganancia, compresor de tres bandas y limitador de picos con anticipación, con medidores y los perfiles `safe` (por defecto, solo el limitador), `speech` y `music`. NODE-AUDIO-PROCESSOR lo coloca después de la elección entre una fuente principal y una de reserva. Hoy solo funciona en programas en un PC con señales inventadas: la placa no procesa audio. Ajustes: `docs/PROCESSOR.md` de AUDIO-DSP.

## Puertos y problemas

| Puerto | Uso |
|---|---|
| 18190 | servidor, HTTP sin cifrar, por defecto solo en su propia máquina |
| 18543 | HTTPS de una instalación (Studio y API) |
| 5188 | Studio en desarrollo |

| Lo que ves | Qué revisar |
|---|---|
| El servidor no arranca | un ajuste con un valor erróneo o un archivo de datos ilegible; sus últimas líneas dicen cuál |
| Studio dice que el servidor no responde | que el servidor está en marcha y en qué puerto |
| Studio pide un token o iniciar sesión | el servidor lo exige para leer |
| Demasiados intentos (429) | espera un minuto |
| El servidor se niega a escuchar en la red | define un token de lectura, o `NEXUSWAVE_ALLOW_OPEN_READ=1` si aceptas la lectura abierta |
| No hay ninguna alarma | nadie las envía: ejecuta NEXUSWAVE-MONITORING |
| Una orden responde `no_broker` | define `NEXUSWAVE_MQTT_URL` |

Sin HTTPS, las contraseñas y los tokens viajan sin cifrar. No los pongas nunca en un repositorio. Más detalle (en inglés): [instalación](INSTALL.md), [puertos y ajustes](CONFIGURATION.md) y [base de seguridad](SECURITY_BASELINE.md).
