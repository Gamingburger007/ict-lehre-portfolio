---
tags: [uek313, netzwerk, lan-komponenten, kabel, glasfaser]
datum: 02.12.2026
quelle: ÜK 313 Tag 1, Aufgabe 01 LAN-Komponenten (Factsheet)
---

# LAN-Komponenten & Kabel

> [!info] Auftrag 01 – LAN-Komponenten
> Pro Person ein **Factsheet (1 A4-Seite)** über eine Komponente schreiben und vorstellen. **Ich hatte den Router**, als Beispiel habe ich meinen eigenen **TP-Link Archer NX200** genommen. Zeit: bis 10:15 Uhr.

![[lan-komponenten-uebersicht.svg]]

## Router
- **Verbindet verschiedene Netze**, z. B. das LAN mit dem Internet.
- Arbeitet auf **Layer 3** (Vermittlungsschicht) mit **IP-Adressen** und entscheidet, wohin ein Paket weitergeleitet wird (**Routing**).
- Ist das **Standard-Gateway** für alle Geräte im LAN.
- Zuhause macht der Router meistens noch mehr: **DHCP**, **WLAN**, **Firewall** und **NAT** (viele private IPs teilen sich eine öffentliche IP).

## Switch
- **Verbindet Geräte im LAN** und sorgt dafür, dass sie miteinander kommunizieren können.
- Er merkt sich die **MAC-Adressen** der angeschlossenen Geräte und schickt die Daten nur an den richtigen Port.
- Er arbeitet auf **Layer 2**, der Sicherungsschicht.
- Es gibt auch **Layer-3-Switches**, die zusätzlich mit **IP-Adressen** arbeiten und **routen** können.
- **Unmanaged** Switch: keine IP, keine Konfiguration, einfach einstecken. **Managed** Switch: hat eine IP, kann VLANs und lässt sich überwachen (SNMP).

![[switch-foto.jpg|450]]
*Switches mit Patchkabeln im Rack. Bild: ShakataGaNai, [CC BY-SA 3.0](https://commons.wikimedia.org/wiki/File:Network_switches.jpg), Wikimedia Commons*

## Access Point (AP)
- Verbindet Geräte **per Funk (WLAN)** mit dem LAN und hängt meistens an der **Decke oder Wand**.
- Zuhause ist der Access Point meistens **im Router eingebaut**.
- Man kann sich einen AP vorstellen wie einen **Switchport ohne Kabel**.
- **WiFi 7** ist **2024** herausgekommen, mit theoretisch bis zu **46 Gbit/s**. → [[WLAN-Standards]]
- **Ubiquiti** ist beim Preis-Leistungs-Verhältnis sehr gut, managt sehr viel selber mit wenig Konfiguration und ist sehr benutzerfreundlich.
- Viele APs werden per **PoE** (Power over Ethernet) über das Netzwerkkabel mit Strom versorgt. Dann braucht der Switch PoE.

![[access-point-foto.jpg|350]]
*Access Point an der Decke. Bild: Rodrigo César, [Public Domain](https://commons.wikimedia.org/wiki/File:Access-point-wireless.jpg), Wikimedia Commons*

## Patchpanel
- **Passive** Anschlussleiste im Rack, ohne Strom und ohne eigene Logik.
- Dort **enden die fest verlegten Installationskabel** von den Netzwerkdosen.
- Mit kurzen **Patchkabeln** verbindet man die Ports des Patchpanels mit dem Switch. So kann man umstecken, ohne die Kabel in der Wand anzufassen.
- Gute Regel: **Dose = Patchpanel-Port = Switch-Port** (gleiche Nummern), so findet man Fehler schnell. → [[Universelle Gebäudeverkabelung (UGV)]]

## Kabelarten
**Kupfer** und **Glasfaser** sind die gängigsten Kabelarten.

| | Kupfer (Twisted Pair) | Glasfaser |
|---|---|---|
| Überträgt | **elektrische Signale** | **Lichtwellen** |
| Geschwindigkeit | bis **10 Gbit/s** (Cat 6A) | im LAN typisch **10–100 Gbit/s**, auch mehr möglich |
| Reichweite | max. **100 m** | **Multimode** ca. 300–550 m, **Singlemode** 10–80 km und mehr |
| Störungen | anfällig für elektrische Störungen | praktisch **keine Störungen** |
| Stecker | **RJ45** | **LC** oder **SC** (die grössten Unterschiede sind die Stecker am Kopf) |

![[rj45-patchkabel-foto.jpg|250]]
*RJ45-Stecker an einem Patchkabel. Bild: www.heimnetzwerke.net, [CC BY 4.0](https://commons.wikimedia.org/wiki/File:Patch_cable_with_RJ45_connector.jpg), Wikimedia Commons*

### Glasfaser am Switch
- Glasfaser kann man bei den meisten Switches **nicht direkt einstecken**. Man braucht ein **SFP-Modul** (Transceiver), das man in einen SFP-Port steckt und das Licht in elektrische Signale übersetzt.
- Hat der Switch keinen SFP-Port, nimmt man einen **Medienkonverter**, der Glasfaser auf **RJ45** umsetzt.
- **Multimode** (kürzere Strecken, im Gebäude) und **Singlemode** (lange Strecken) sind wichtige Optionen. Kabel und SFP-Modul müssen zusammenpassen.

![[sfp-modul-foto.jpg|350]]
*SFP-Modul für Glasfaser. Bild: Aurélien Rinaldi, [CC BY-SA 4.0](https://commons.wikimedia.org/wiki/File:Exemple_d%27un_SFP_Module_Fibre.jpg), Wikimedia Commons*

![[glasfaser-lc-sc-foto.jpg|300]]
*Glasfaser-Stecker: links LC, rechts SC. Bild: [CC BY-SA 3.0](https://commons.wikimedia.org/wiki/File:Lc-sc-fiber-connectors.jpg), Wikimedia Commons*

### OTO-Dose
- Die **OTO-Dose** (Optical Telecommunication Outlet) ist die **Glasfaser-Anschlussdose** in der Wohnung oder im Büro.
- Dort schliesst man den **Router** (bzw. das Glasfasermodem) an.
- Glasfaser hat praktisch keine Limitierung, wie schnell es sein kann. Für Privat- und KMU-Anschlüsse gibt es in der Schweiz bis ca. **25 Gbit/s**. Für mehr müsste man beim Provider extra Anträge stellen.

> [!warning] Das schwächste Glied bestimmt die Geschwindigkeit
> Damit man die volle Geschwindigkeit hat, müssen **alle Teile** in der Kette sie unterstützen: Leitung vom Anbieter, Router, Switch, Kabel und Netzwerkkarte.

## Kabelkategorien (Kupfer)

| Kategorie | Geschwindigkeit | Bemerkung |
|---|---|---|
| Cat 3 / Cat 4 | 10 / 16 Mbit/s | veraltet |
| Cat 5 | 100 Mbit/s | alt |
| Cat 5e | 1 Gbit/s | wird noch oft verwendet |
| Cat 6 | 1 Gbit/s, 10 Gbit/s nur bis ca. 55 m | wird langsam Standard |
| **Cat 6A** | **10 Gbit/s bis 100 m** | heute für Firmen empfohlen |
| Cat 7 | 10 Gbit/s | immer geschirmt (S/FTP), oft als Installationskabel |
| Cat 8 | 25–40 Gbit/s | **nur bis 30 m**, für Rechenzentren |

> [!important] Max. Kabellänge
> Bei fast allen Kategorien (Cat 5e bis Cat 7) ist die maximale Länge **100 m**. Ausnahme: **Cat 8 nur 30 m**.

## Schirmung
Die Schirmung ist wie die **Ummantelung** des Kabels und schützt vor Störungen. Die Bezeichnung hat immer das Muster **Gesamtschirm / Paarschirm + TP**:
- **U** = ungeschirmt, **F** = Folie (foiled), **S** = Geflecht (screened), **SF** = Geflecht + Folie
- Vor dem Schrägstrich: Schirm um das **ganze Kabel**. Nach dem Schrägstrich: Schirm um **jedes Adernpaar**.

| Bezeichnung | Gesamtschirm | Paarschirm |
|---|---|---|
| U/UTP | keiner | keiner |
| F/UTP | Folie | keiner |
| SF/UTP | Geflecht + Folie | keiner |
| U/FTP | keiner | Folie |
| F/FTP | Folie | Folie |
| S/FTP | Geflecht | Folie |
| **SF/FTP** | Geflecht + Folie | Folie → **am besten geschirmt** |

Mehr dazu: [[Kabel, Stecker & Ethernet-Varianten]]

## Komponenten vergleichen
Beim Auswählen haben wir angeschaut, wie man Komponenten vergleicht und worauf man achten muss:
- **Anzahl Ports** und **Reserve** für später (genügend Switches)
- **Geschwindigkeit** (1 Gbit/s, 10 Gbit/s) und **Uplink** zum Router
- **PoE** für Access Points
- **Managed oder unmanaged**
- **WLAN-Standard** beim Access Point
- **Preis** im Verhältnis zum Budget
- **Einheitlich**: möglichst gleiche Hersteller und Modelle, dann ist die Verwaltung einfacher

> [!tip] Empfehlung begründen
> Eine gute Empfehlung vergleicht **messbare Eigenschaften** mit den **Anforderungen der Kundin**, z. B. «24 Ports reichen für 20 Arbeitsplätze plus Drucker und lassen noch Reserve». «Sieht moderner aus» ist keine Begründung.

## Siehe auch
- [[ÜK 313 – Überblick]]
- [[Bandbreite, Durchsatz & Latenz]]
- [[Netzwerkgeräte & Zugriffsverfahren]]
- [[Kundenanforderungen klären]]
