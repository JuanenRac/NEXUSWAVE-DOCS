# Manuel d'utilisation et d'installation de NEXUSWAVE

[English](MANUAL.md) | [Español](MANUAL_spa.md) | [Deutsch](MANUAL_deu.md) | **Français** | [Italiano](MANUAL_ita.md) | [日本語](MANUAL_jpn.md) | [简体中文](MANUAL_zho.md) | [Português](MANUAL_por.md)

## Avant de commencer

* Ce manuel décrit la branche `main` des dépôts après la version 0.0.2. **Une grande partie n'est dans aucune version publiée** : les paquets 0.0.2 sont antérieurs (le paquet serveur 0.0.2 ne convient pas au programme d'installation), il faut donc compiler depuis les sources.
* **Très peu a été essayé sur du matériel réel** : au banc, le micrologiciel de l'écran démarre et affiche ses pages, et le serveur et Studio fonctionnent sur un Raspberry Pi Compute Module 5 ; aucune carte de nœud ni aucun émetteur n'ont été essayés. Les données radio visibles aujourd'hui sont simulées.
* NEXUSWAVE travaille sur le signal MPX en bande de base. Il ne génère ni n'amplifie de RF. Les protections critiques sont physiques ou assurées par un contrôleur indépendant, et aucun rôle ni ordre ne les neutralise.

## Ce qui est utilisable aujourd'hui

| Élément | Ce qu'il fait aujourd'hui |
|---|---|
| NEXUSWAVE-SERVER | conserve nœuds, alarmes, ordres et comptes ; API HTTP et WebSocket |
| NEXUSWAVE-STUDIO | console web : nœuds, alarmes, chaîne audio, comptes, mises à jour, système |
| NEXUSWAVE-MONITORING | un programme qui lève des alarmes à partir des relevés des nœuds |
| Micrologiciel des nœuds (ESP32-P4-ETH) | réseau, réglages par le port série et mises à jour signées ; la fonction de chaque nœud ne tourne pas sur la carte (NODE-IP-MPX calcule sa chaîne audio puis la jette) |
| NEXUSWAVE-HMI-LOCAL | état, alarmes et, si elles sont activées, actions de l'opérateur sur un écran de 7 pouces ; non exécuté sur la carte |
| NEXUSWAVE-HMI-NETWORK | la même chose sur un pupitre autonome de 10,1 pouces par le réseau ; non exécuté sur la carte |
| NEXUSWAVE-ANDROID | application de téléphone : état, alarmes, chaînes et ordres confirmés ; pas de version publiée, à compiler |
| NEXUSWAVE-IOS | application iPhone, portage de l'application de téléphone : état, alarmes, chaînes et ordres confirmés ; à compiler, non essayée sur un iPhone |
| NEXUSWAVE-WATCH-ANDROID | état, alarmes, chaînes et RDS ; acquitte les alarmes après confirmation ; pas de release, compilée depuis les sources |
| NEXUSWAVE-AUDIO-DSP | bibliothèques : MPX, RDS et un processeur audio de radiodiffusion ; pas d'interface propre |

## L'essayer sur un seul ordinateur

Il faut git et Node.js 22 ou plus récent. Clonez NEXUSWAVE-SERVER et NEXUSWAVE-STUDIO côte à côte.

1. Démarrez le serveur avec des données de chaîne inventées. Les deux jetons sont des chaînes de votre choix d'au moins 24 caractères, différentes entre elles. Linux ou macOS :

   ```bash
   cd NEXUSWAVE-SERVER
   npm ci && npm run build
   NEXUSWAVE_SIMULATE_CHAIN=1 NEXUSWAVE_DATA_DIR=../nexuswave-data \
   NEXUSWAVE_ADMIN_TOKEN=<votre-jeton-administrateur> NEXUSWAVE_INGEST_TOKEN=<votre-jeton-d-envoi> npm start
   ```

   Sous Windows PowerShell, définissez d'abord chaque variable (`$env:NEXUSWAVE_SIMULATE_CHAIN="1"`, etc.) puis lancez `npm start`. Le serveur répond sur `http://127.0.0.1:18190`, uniquement sur cet ordinateur. Il lit ses réglages dans l'environnement ; `.env.example` les énumère tous.

2. Dans un second terminal, démarrez Studio et ouvrez `http://127.0.0.1:5188` :

   ```bash
   cd NEXUSWAVE-STUDIO
   npm ci && npm run dev
   ```

3. Pour voir des nœuds dans la liste, clonez NEXUSWAVE-TEST (Python 3.11 ou plus récent) et envoyez des battements simulés, avec le même jeton d'envoi dans `NEXUSWAVE_INGEST_TOKEN` :

   ```bash
   cd NEXUSWAVE-TEST
   python -m pip install .
   python -m nexuswave_test.drive sim-1 sim-2 --count 100 --interval 5
   ```

## Installer sur une machine Linux

Pour une machine avec systemd qui reste allumée. Essayé sur des machines jetables de GitHub Actions, pas sur du matériel arm64 réel. Il faut Node.js 22 ou plus récent avec npm, `openssl`, `tar` et l'accès au registre npm.

1. Fabriquez les deux paquets depuis `main`, avec la version indiquée par `nexuswave.project.json` (ici 0.0.2) :

   ```bash
   cd NEXUSWAVE-SERVER && npm ci && npm run build
   tar -czf nexuswave-server-0.0.2.tgz dist package.json package-lock.json LICENSE
   cd ../NEXUSWAVE-STUDIO && npm ci && npm run build
   tar -czf nexuswave-studio-0.0.2.tgz dist nginx LICENSE
   ```

2. Regardez ce que ferait l'installateur. Il ne change rien :

   ```bash
   cd ../NEXUSWAVE-SERVER
   ./deploy/install.sh --plan --lan --server nexuswave-server-0.0.2.tgz --studio ../NEXUSWAVE-STUDIO/nexuswave-studio-0.0.2.tgz
   ```

3. Installez avec la même ligne, sans `--plan` et précédée de `sudo`. Il signale l'absence de `SHA256SUMS`, puisque vous avez fabriqué les paquets vous-même.

Sans `--lan`, Studio ne répond que sur la machine elle-même. L'installateur ne touche pas au pare-feu : ouvrez vous-même le port TCP 18543 si vous en avez un. À la fin, il affiche l'adresse et l'empreinte SHA-256 du certificat qu'il a créé ; comparez-la avec celle du navigateur avant de l'accepter.

Les programmes vont dans `/opt/nexuswave`, les données dans `/var/lib/nexuswave`, les réglages dans `/opt/nexuswave/etc`. Les services sont `nexuswave-server`, `nexuswave-web` et `nexuswave-maintenance`. Pour voir ce qui s'est passé : `journalctl -u nexuswave-server -u nexuswave-web`. Pour désinstaller : `docs/DEPLOY.md` du serveur.

## Comptes et rôles

Il n'y a aucun compte par défaut. Une installation exige une connexion pour lire.

1. Récupérez le jeton d'administrateur : `sudo grep ADMIN_TOKEN /opt/nexuswave/etc/server.env` (sur votre propre ordinateur, c'est celui que vous avez choisi).
2. Dans Studio, ouvrez **Comptes**, utilisez le champ du jeton d'administrateur et créez le premier compte, qui doit être administrateur. Les mots de passe comptent de 12 à 128 caractères.
3. Connectez-vous. Chacun peut activer un **second facteur** (désactivé par défaut) avec une application d'authentification, et doit conserver les dix codes de récupération affichés une seule fois.

| Rôle | Lire | Acquitter les alarmes, envoyer des ordres | Journal d'audit, panneau système, chercher des mises à jour | Comptes, installer des mises à jour, sauvegarde |
|---|---|---|---|---|
| administrateur | oui | oui | oui | oui |
| technicien | oui | oui | oui | non |
| opérateur | oui | oui | non | non |
| observateur | oui | non | non | non |

Un opérateur envoie tous les ordres sauf `restart` : seul un administrateur ou un technicien redémarre un nœud. De plus, le serveur répond au plus à 300 requêtes par minute d'une même adresse (`NEXUSWAVE_RATE_LIMIT_PER_MINUTE`, `0` : aucune limite).

La session n'existe que dans la page : un rechargement déconnecte. Le jeton d'administrateur reste valable et permet de revenir si un mot de passe ou un second facteur est perdu.

## Utiliser Studio

La langue se choisit en haut (huit langues), à côté du thème de couleurs.

* **Vue d'ensemble** : tous les nœuds dont le serveur a entendu parler, en ligne ou hors ligne.
* **Alarmes** : les actives, les plus graves d'abord, avec la marche à suivre, et l'historique.
* **Chaîne audio** : niveau, dérive d'horloge, paquets reçus et perdus, limiteur de crêtes et RDS de chaque nœud. Les valeurs marquées comme simulées n'ont pas été mesurées. Les vrais nœuds n'arrivent dans cette vue que par un broker MQTT (`NEXUSWAVE_MQTT_URL`), et aucun micrologiciel de nœud n'y publie encore.
* **Comptes**, **Mises à jour**, **Système** et **Aide et à propos**.
* **RDS** : vérifie les réglages RDS d'une station, les enregistre dans un fichier et le rouvre. Un opérateur, technicien ou administrateur connecté peut aussi les envoyer à un nœud RDS par le serveur, après avoir choisi le nœud et confirmé ; la réponse du nœud figure avec les ordres aux nœuds. L'envoi n'a pas été essayé avec un nœud réel ; NEXUSWAVE-NODE-RDS décrit les réglages dans `docs/RDS.md`, et la sous-porteuse n'est pas encore produite sur sa puce.

Dans Studio, un administrateur, technicien ou opérateur connecté peut identifier un nœud et arrêter un émetteur (le redémarrage n'est proposé qu'aux administrateurs et aux techniciens). Studio ne démarre jamais un émetteur.

## Alarmes

Le serveur conserve les alarmes qu'on lui envoie ; il ne mesure rien lui-même. **Acquitter une alarme ne l'efface pas** : elle reste active tant que celui qui l'a levée ne dit pas qu'elle est terminée.

NEXUSWAVE-MONITORING les lève : silence, niveau, excursion de fréquence, pilote stéréo, injection RDS, température, tampon, perte de paquets, dérive d'horloge et absence de données. Les limites se trouvent dans son `config/service.json` ; ce sont des valeurs de départ pour la simulation, comparées à aucun instrument.

```bash
cd NEXUSWAVE-MONITORING
python -m pip install -e .
NEXUSWAVE_INGEST_TOKEN=<votre-jeton-d-envoi> python -m nexuswave_monitoring serve --server http://127.0.0.1:18190 --chain
```

Il lit les relevés sur l'entrée standard (un message par ligne) et, avec `--chain`, dans la chaîne audio du serveur. Si le serveur demande un jeton de lecture, définissez aussi `NEXUSWAVE_READ_TOKEN`. `--dry-run` se contente d'afficher. Un défaut inventé se produit avec `monitor_sim` de NEXUSWAVE-NODE-MONITOR (CMake et un compilateur C++17) :

```bash
cmake -S . -B build && cmake --build build
build/tests/monitor_sim silence 90 0 --live | python -m nexuswave_monitoring serve --dry-run
```

## Ordres aux nœuds

Uniquement par l'API (`POST /api/v1/nodes/{node_id}/commands`), avec un compte connecté ou le jeton d'administrateur, et un broker MQTT configuré. Les ordres sont `identify`, `restart`, `transmitter.start` et `transmitter.stop`. `transmitter.start` met la RF en marche et exige `"confirm": true`. Le serveur n'envoie jamais un ordre de lui-même.

**Aucun micrologiciel de nœud ne reçoit encore d'ordres** : avec des cartes réelles, un ordre finit donc en `timed_out`. Cela signifie que le serveur ignore ce qui s'est passé, pas qu'il ne s'est rien passé. Le nœud de pilotage de l'émetteur n'a la logique de réponse que sous forme de logiciel sur PC, sur une séquence de mise sous tension simulée ; le démarrage demande en plus une autorisation locale désactivée par défaut.

## Sauvegarde, mises à jour et diagnostic

* **Sauvegarde** (administrateur) : comptes et liste des nœuds, chiffrés avec une phrase secrète d'au moins 12 caractères qui n'est conservée nulle part. Les alarmes, le journal d'audit et `server.env` n'y sont pas : copiez-les à part. Une restauration déconnecte tout le monde.
* **Mises à jour** : depuis les versions publiées sur GitHub ou depuis un fichier signé, les deux **désactivées** tant qu'elles ne sont pas activées dans `server.env` et `maintenance.env` (`docs/UPDATES.md` du serveur). Un paquet sans signature valide de la clé définie sur la machine est refusé ; si la nouvelle version ne répond pas, on revient à la précédente.
* **Système** (administrateur ou technicien) : état, journal du serveur et fichier de diagnostic sans secrets ni adresses (il nomme les nœuds). Le bouton de redémarrage n'apparaît qu'avec `NEXUSWAVE_RESTART=1`.

## Nœuds

Les cinq nœuds (IP-MPX, RDS, AUDIO-PROCESSOR, MONITOR, TRANSMITTER-CONTROL) ont un micrologiciel pour la **Waveshare ESP32-P4-ETH**. Rien de cela n'a tourné sur une carte. Le `docs/FLASHING.md` de chaque dépôt donne les étapes : récupérez les images du workflow `Firmware build (manual)`, vérifiez `SHA256SUMS`, trouvez la révision de la puce avec `esptool`, écrivez l'image `-complete.bin` à l'adresse 0, ouvrez le port série à 115200 bauds et tapez `help`, `set`, `status` et `reboot`. Le réseau est en DHCP sauf si une adresse fixe est définie. Les mises à jour par le réseau sont désactivées par défaut.

Un nœud ne s'annonce pas au serveur : il n'apparaîtra pas dans Studio. NODE-IP-MPX peut ouvrir une entrée audio RTP (UDP 5004, désactivée par défaut), mais ni audio ni RF ne sortent de la carte.

## Écran, téléphone et montre

* **Écran** (Guition JC1060P470C) : Lit sur le serveur, en HTTP non chiffré, la chaîne audio, les nœuds et les alarmes ; il ne fait que lire tant que les actions de l'opérateur ne sont pas activées. Compilez avec le workflow `Firmware check` et suivez `docs/SCREEN.md` ; sauvegardez d'abord la mémoire flash. Ses réglages, avec le mot de passe Wi-Fi et le jeton, sont stockés en clair. Le serveur d'une installation n'accepte le HTTP non chiffré que sur sa propre machine : tel qu'il est installé, un écran sur le réseau ne peut pas l'atteindre. Un opérateur connecté est déconnecté après 15 minutes sans toucher l'écran (réglable sur l'écran ; 0 : jamais), et le redémarrage d'un nœud n'est pas proposé au rôle opérateur.
* **Téléphone** (Android 8 ou plus récent) : compilez avec `./gradlew assembleDebug` (SDK Android et JDK 21) et installez l'APK. Saisissez l'adresse HTTPS (port 18543) et l'empreinte du certificat, puis connectez-vous. Montre la liaison, les nœuds, les alarmes, l'audio et le RDS et les chaînes principale et de secours ; les rôles autorisés acquittent les alarmes, donnent des ordres, cherchent et installent les mises à jour et enregistrent une sauvegarde. Une émission ne démarre que si vous l'autorisez sur la page des ordres et la confirmez.
* **Montre** : compilez avec `./gradlew -PnexuswaveWear :wear:assembleDebug` et installez l'APK. L'application se connecte en HTTPS (port 18543) après comparaison de l'empreinte du certificat, ouvre une session ou reprend celle envoyée par le téléphone. Elle montre les nœuds, les niveaux audio et le RDS, les alarmes et les chaînes, et acquitte une alarme après confirmation si le rôle le permet ; elle n'envoie aucun ordre à un nœud ni à une chaîne. Elle n'a pas tourné sur une montre.

## Programme de mise à jour et outils

* **NEXUSWAVE-UPDATER** installe et met à jour les dépôts sur un ordinateur (Python). Lancez une fois `build.bat` ou `./build.sh`, puis `run-gui.vbs` ou `./run.sh` ; dans un terminal, `run.bat --cli status`. Il ne met à jour que ce que vous demandez.
* **NEXUSWAVE-TOOLS** : après `python -m pip install .`, `python -m nexuswave_tools server` indique si un serveur répond et quels nœuds sont en ligne.

## Processeur audio

NEXUSWAVE-AUDIO-DSP contient un processeur audio logiciel : gain d'entrée, contrôle automatique de gain, compresseur à trois bandes et limiteur de crêtes à anticipation, avec des indicateurs et les profils `safe` (par défaut, limiteur seul), `speech` et `music`. NODE-AUDIO-PROCESSOR le place après le choix entre une source principale et une source de secours. Aujourd'hui il ne fonctionne que dans des programmes sur PC avec des signaux inventés : la carte ne traite aucun audio. Réglages : `docs/PROCESSOR.md` d'AUDIO-DSP.

## Ports et problèmes

| Port | Usage |
|---|---|
| 18190 | serveur, HTTP non chiffré, par défaut uniquement sur sa propre machine |
| 18543 | HTTPS d'une installation (Studio et API) |
| 5188 | Studio en développement |

| Ce que vous voyez | Ce qu'il faut vérifier |
|---|---|
| Le serveur ne démarre pas | un réglage à valeur erronée ou un fichier de données illisible ; ses dernières lignes le nomment |
| Studio dit que le serveur ne répond pas | que le serveur fonctionne et sur quel port |
| Studio demande un jeton ou une connexion | le serveur l'exige pour lire |
| Trop de tentatives (429) | attendez une minute |
| Le serveur refuse d'écouter sur le réseau | définissez un jeton de lecture, ou `NEXUSWAVE_ALLOW_OPEN_READ=1` si vous acceptez la lecture ouverte |
| Aucune alarme | personne n'en envoie : lancez NEXUSWAVE-MONITORING |
| Un ordre répond `no_broker` | définissez `NEXUSWAVE_MQTT_URL` |

Sans HTTPS, mots de passe et jetons circulent en clair. Ne les mettez jamais dans un dépôt. Plus de détails (en anglais) : [installation](INSTALL.md), [ports et réglages](CONFIGURATION.md) et [socle de sécurité](SECURITY_BASELINE.md).
