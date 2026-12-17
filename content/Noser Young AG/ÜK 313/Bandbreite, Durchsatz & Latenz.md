---
tags: [uek313, netzwerk, bandbreite, latenz, durchsatz]
datum: 03.12.2026
quelle: ÜK 313 Tag 2
---

# Bandbreite, Durchsatz & Latenz

![[bandbreite-durchsatz-latenz.svg]]

## Bandbreite
- Die Bandbreite ist mit einer **Autobahn** vergleichbar: **Anzahl Spuren und Tempolimit**. Je mehr Bandbreite, desto mehr Pakete können **gleichzeitig** geliefert werden.
- Sie ist das **Maximum**, das möglich ist, gemessen in **Mbit/s** oder **Gbit/s**.
- Sie wird beeinflusst durch:
  - die **Kabelkategorie** und den **Anschlusstyp**
  - den **Standard** von Port und Netzwerkkarte
  - den **Vertrag beim Provider**

> [!warning] Schwächstes Glied
> Das **schwächste Glied** der Kette bestimmt die maximale Geschwindigkeit des gesamten LANs.

## Latenz
- Die Latenz ist die **Verzögerung**, also wie lange ein Paket braucht, um **von A nach B** zu kommen. Auf der Autobahn: Wann ist man am Ende angekommen?
- Gemessen in **Millisekunden (ms)**.
- **LAN:** unter **1 ms** · **Internet:** meistens **10–40 ms**
- Wichtig für **Videocalls**, **VoIP** (Telefonie über Internet) und **Remote Desktop**. Dort merkt man eine hohe Latenz sofort.

## Durchsatz (Throughput)
- Der Durchsatz ist die **effektive Geschwindigkeit**, die wir wirklich haben.
- Er ist **immer kleiner** als die Bandbreite. Gründe:
  - **viele User** gleichzeitig im Netz
  - **Overhead** (Steuerdaten, die mitgeschickt werden)
  - **Übertragungsfehler** (Pakete müssen neu gesendet werden)
  - **WLAN-Störungen**

## Beispiel: Speedtest im ÜK
Ein Speedtest zeigt alle drei Werte:
- **Ping** = die **Latenz** (hier 2 ms)
- **Download / Upload** = der **Durchsatz**, den wir gerade wirklich haben (hier ca. 138 Mbit/s)

![[speedtest-uek313.png|500]]
*Mein Speedtest im ÜK*

## Siehe auch
- [[LAN-Komponenten & Kabel]]
- [[Verbindungen & Störungen]]
- [[ÜK 313 – Überblick]]
