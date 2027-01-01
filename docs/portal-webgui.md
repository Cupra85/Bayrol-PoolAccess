# PM5 über das Portal-Webgui lesen (erweiterter Zugriff)

Neben MQTT (473 Werte) lässt sich die PM5 über die Weboberfläche des Portals
lesen. Diese läuft über denselben `webgui.fcgi`, der lokal auf dem Gerät sitzt;
das Portal reicht ihn per VPN durch. Damit sind auch die Werte erreichbar, die
MQTT nicht veröffentlicht (bis Service-Ebene rund 2321 Einstellwerte).

> Noch nicht an einer echten Anlage validiert. Nur aus dem Firmware-Client
> (`www/js/webgui.js`, `www/html/item_*.htm`) abgeleitet.

## Endpunkt

    POST https://www.bayrol-poolaccess.de/cgi-bin/webgui.fcgi?sid=<SID>
    Content-Type: application/json;charset=UTF-8

Die `sid` entsteht bei der Portal-Anmeldung (Benutzer + Passwort). Lokal am
Gerät zeigt dieselbe `fcgi` auf Port 443/55555.

## Anfrage

Der Body ist das Objekt `wui.data` als JSON:

    {"get": ["4.3001", "5.5066", ...], "set": {"<id>": "<wert>"}}

- `get`: **Array von Datenpunkt-IDs**. Jede ID muss mindestens 5 Zeichen haben
  (Schranke `length < 5` in `reg.get`). Die Oberfläche registriert je Bildschirm
  nur ihre IDs; man kann aber beliebige IDs anfragen — die `fcgi` beantwortet,
  was im Array steht, nicht nur den aktuellen Bildschirm.
- `set`: Objekt `{id: wert}` zum Schreiben. Für reinen Lesezugriff leer lassen.

Die Oberfläche pollt im Sekundentakt (`update_interval = 1000`).

## Antwort

    {"event": {"type": <n>, "data": <...>}, "data": {"4.3001": <wert>, ...}}

- `data`: Map Datenpunkt-ID → Wert.
- `event.type > 0`: Meldung/Popup (z. B. falscher Code, Sitzung abgelaufen). Dann
  steht in `data` keine Nutzlast, sondern die Meldung.
- Geparst wird clientseitig per `eval("("+text+")")`, also JSON-nah.

## Folgerungen für die Integration

- **ID-adressierbar:** alle bekannten IDs (aus `data/poolmanager.json`) in Blöcken ins
  `get`-Array legen und einlesen. Kein Durchklicken von Menüs nötig.
- **Single-Prozess:** `lighttpd` startet die `fcgi` mit `min-procs 1 max-procs 1`.
  Also nicht parallelisieren, Blockgröße moderat halten, Taktung schonend.
- **Zugangsebene:** Die Anmeldung bestimmt die Ebene. Mit dem Service-Code sind
  es rund 2321 Werte; Werte oberhalb bleiben gesperrt.
- **Sperrgefahr:** automatische Anmeldungen am Portal können auffallen. Zweite
  Anmeldeart optional, nur lesend, schonende Taktung.

## Ebenen (aus der Firmware)

| Ebene | Einstellwerte kumuliert |
|---|---|
| Gast (0) | 285 |
| Kunde (1) | 659 |
| Kunde (2) | 1316 |
| Service (3) | 2321 |
| Master (4) | 2330 |

Ohne Ebenen-Kennung zusätzlich 406 Anzeige-, Alarm- und Diagnosewerte.
