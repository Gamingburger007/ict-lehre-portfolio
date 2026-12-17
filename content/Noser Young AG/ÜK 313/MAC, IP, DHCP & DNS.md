---
tags: [uek313, netzwerk, mac, ip, dhcp, dns]
datum: 03.12.2026
quelle: ÜK 313 Tag 2 und Repetition Tag 3
---

# MAC, IP, DHCP & DNS

## MAC-Adresse
- **MAC** = **Media Access Control**
- Sie ist **6 Byte** (48 Bit) lang und wird als **12 Hexadezimalzahlen** geschrieben, z. B. `00-1A-2B-3C-4D-5E`.
- Sie ist **weltweit eindeutig** für jeden Netzwerkadapter und arbeitet auf **Layer 2**.
- **Byte 1–3:** Herstellernummer (OUI)
- **Byte 4–6:** Seriennummer bzw. Kartenkennung
- Spezielle MAC-Adresse: **`FF-FF-FF-FF-FF-FF`** = Broadcast (an alle)

![[mac-adresse-aufbau.svg]]

## IP-Adresse
- Arbeitet auf **Layer 3** (Network Layer, Vermittlungsschicht).
- Ist eine **logische Adresse** und **kann geändert werden** (die MAC nicht).
- IPv4 hat **32 Bit**, also **4 Byte**, z. B. `192.168.10.25`.
- Jede IP hat einen **Netzteil** und einen **Hostteil**. Die **Subnetzmaske** sagt, was Netz und was Host ist:
  - **Netz-ID:** ist bei allen Geräten im gleichen Netz **gleich**
  - **Host-ID:** ist bei jedem Gerät **anders**
- **127.0.0.1** ist die **Localhost**-Adresse (das Gerät selbst).
- **APIPA** (`169.254.x.x`): Ein Gerät gibt sich **kurzfristig selbst eine IP**, wenn der DHCP-Server keine Antwort gibt. Wer so eine Adresse sieht, weiss: DHCP funktioniert nicht.
- Die Server bei Noser Young sind alle im Netz **10.0.0.0**.
- **cidr.xyz** ist ein Umrechner für CIDR und IP-Adressen.

Mehr dazu: [[IP-Adressierung & Subnetting]], [[IP-Berechnungen – Übungen mit Lösungen]]

## DHCP – DORA
**DORA** ist ein Akronym dafür, wie **DHCP** funktioniert:
1. **Discover:** Der Client sucht per **Broadcast** den DHCP-Server.
2. **Offer:** Der Server **bietet** eine freie Adresse an.
3. **Request:** Der Client **fordert** genau diese Adresse an.
4. **Acknowledge:** Der Server **bestätigt** die Anfrage, und die **Lease** (Ausleihe) beginnt.

![[dhcp-dora.svg]]

## DNS
- **DNS** (Domain Name System) übersetzt **Namen in IP-Adressen**, z. B. `www.google.ch` → `142.250.x.x`.
- Ohne DNS müsste man sich alle IP-Adressen merken.
- Test im CMD: `nslookup www.google.ch`
- Im Firmennetz ist oft der **Server** oder der **Router** der DNS-Server.

## Repetition (Tag 3)
- MAC-Adresse = **6 Byte** = **12 Hexadezimalzahlen**
- Der **Network Layer** ist **Layer 3**.

## Siehe auch
- [[OSI-Modell]]
- [[Netzwerk konfigurieren & testen (Befehle)]]
- [[Umsetzungsplan]] (IP-Konzept)
- [[ÜK 313 – Überblick]]
