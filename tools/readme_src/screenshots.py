"""NEXUSWAVE - the pictures of the running software that each README shows.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

Only pictures taken from the software itself belong here: nothing is drawn or made up. Each file lives in docs/screenshots of its
repository, next to the script that takes it again, and every caption says where the data comes from.
Entry: repository key -> list of (file name, width in percent, caption in the order of common.SUFFIXES).
"""

TITLE = ["Screenshots", "Capturas de pantalla", "Bildschirmfotos", "Captures d'écran", "Schermate", "スクリーンショット", "界面截图", "Capturas de ecrã"]

SHOTS = {
    "STUDIO": [
        ("studio-dark.png", 80, [
            "Console in the dark look: node list and audio chain. Simulated data: the server's simulated chain and heartbeats from NEXUSWAVE-TEST.",
            "Consola con el aspecto oscuro: lista de nodos y cadena de audio. Datos simulados: la cadena simulada del servidor y latidos de NEXUSWAVE-TEST.",
            "Konsole in dunkler Darstellung: Knotenliste und Audiokette. Simulierte Daten: die simulierte Kette des Servers und Heartbeats von NEXUSWAVE-TEST.",
            "Console en apparence sombre : liste des nœuds et chaîne audio. Données simulées : la chaîne simulée du serveur et les battements de NEXUSWAVE-TEST.",
            "Console in tema scuro: elenco dei nodi e catena audio. Dati simulati: la catena simulata del server e gli heartbeat di NEXUSWAVE-TEST.",
            "ダークテーマのコンソール。ノード一覧とオーディオチェーン。データは模擬です（サーバーの模擬チェーンと NEXUSWAVE-TEST のハートビート）。",
            "深色外观的控制台：节点列表与音频链。数据为模拟：服务器的模拟链和 NEXUSWAVE-TEST 发出的心跳。",
            "Consola com o aspeto escuro: lista de nós e cadeia de áudio. Dados simulados: a cadeia simulada do servidor e sinais de vida do NEXUSWAVE-TEST.",
        ]),
        ("studio-light.png", 80, [
            "The same screen in the light look, with simulated data.",
            "La misma pantalla con el aspecto claro, con datos simulados.",
            "Derselbe Bildschirm in heller Darstellung, mit simulierten Daten.",
            "Le même écran en apparence claire, avec des données simulées.",
            "La stessa schermata in tema chiaro, con dati simulati.",
            "同じ画面のライトテーマ（模擬データ）。",
            "同一界面的浅色外观，数据为模拟。",
            "O mesmo ecrã com o aspeto claro, com dados simulados.",
        ]),
        ("studio-phone.png", 40, [
            "At the width of a phone, with simulated data.",
            "Al ancho de un teléfono, con datos simulados.",
            "In Telefonbreite, mit simulierten Daten.",
            "À la largeur d'un téléphone, avec des données simulées.",
            "Alla larghezza di un telefono, con dati simulati.",
            "スマートフォンの幅での表示（模擬データ）。",
            "手机宽度下的显示，数据为模拟。",
            "À largura de um telemóvel, com dados simulados.",
        ]),
    ],
}


def section(key: str, index: int) -> str:
    """The Markdown section of a repository, or an empty text when it has no pictures."""
    shots = SHOTS.get(key)
    if not shots:
        return ""
    body = "\n\n".join(
        f'<p align="center">\n  <img src="docs/screenshots/{name}" alt="{captions[index]}" width="{width}%">\n</p>\n\n<p align="center"><em>{captions[index]}</em></p>'
        for name, width, captions in shots)
    return f"\n\n## {TITLE[index]}\n\n{body}"
