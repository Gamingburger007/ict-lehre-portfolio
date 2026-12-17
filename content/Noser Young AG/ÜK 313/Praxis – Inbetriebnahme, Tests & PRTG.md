---
tags: [uek313, praxis, inbetriebnahme, test, prtg, lb2]
datum: 11.12.2026
quelle: ÜK 313, eigene Screenshots vom Aufbau im Serverraum (10.–11.12.2026)
---

# Praxis – Inbetriebnahme, Tests & PRTG

Screenshots aus unserem Aufbau im Serverraum der Noser Young. Sie zeigen, wie die Kapitel **Inbetriebnahme-Protokoll**, **Testprotokolle** und **Monitoring** der [[Betriebsdokumentation]] in echt aussehen.

## Unser Netz auf einen Blick
| Gerät | Name | IP-Adresse | Wie vergeben | Aufgabe |
|---|---|---|---|---|
| Router | – | 192.168.1.1 | statisch | Gateway, **DHCP-Server** und **DNS** |
| Access Point (Cudy) | – | 192.168.1.11 | statisch | WLAN |
| Server | SRVBE-013 | 192.168.1.20 | statisch | Hyper-V, **PRTG** |
| Switch | RMON | 192.168.1.100 | statisch | wird per **SNMP** überwacht |
| Client | nnb053 | 192.168.1.101 | **DHCP** | Arbeitsplatz |

Netz: **192.168.1.0/24**, Subnetzmaske 255.255.255.0. Mehr zur Planung: [[MAC, IP, DHCP & DNS]] und [[Umsetzungsplan#IP-Adressplan und IP-Konzept]].

## Inbetriebnahme

### Server mit statischer IP
![[server-ipconfig.png]]
Der Server hat auf dem Adapter *Ethernet 2* die feste Adresse **192.168.1.20** mit Gateway **192.168.1.1**.

> [!warning] 169.254.x.x heisst: keine Adresse bekommen
> Der virtuelle Switch *vEthernet (LAN)* hat **169.254.126.198**. Das ist eine **APIPA-Adresse**: Windows vergibt sie sich selbst, wenn **kein DHCP-Server antwortet**. Das ist ein Hinweis, dass dieser Adapter (noch) nicht am richtigen Netz hängt.

### Access Point mit statischer IP
![[accesspoint-statische-ip.png]]
Im Webinterface des Cudy-APs: **Static address** eingeschaltet, IP **192.168.1.11**, Gateway und DNS auf den Router **192.168.1.1**. Infrastrukturgeräte bekommen feste Adressen, damit man sie immer unter derselben IP findet.

### Client bekommt seine IP per DHCP
![[client-ipconfig-dhcp.png]]
Mit `ipconfig /all` sieht man alles auf einen Blick:
- **DHCP Enabled: Yes** und **DHCP Server: 192.168.1.1**: Der Router hat die Adresse vergeben.
- **IPv4 Address: 192.168.1.101**: die erste Adresse aus dem DHCP-Bereich.
- **Physical Address**: die **MAC-Adresse**, die in die Geräteliste gehört.
- **Lease Obtained / Expires**: wann die Adresse vergeben wurde und wie lange sie gilt.

![[client-ipconfig-all.webp]]
Oben stehen der **Host Name** (nnb053) und die virtuellen WLAN-Adapter, die gerade nicht verbunden sind.

## Testprotokoll
| Nr. | Testfall | Erwartetes Ergebnis | Ergebnis | Status |
|---|---|---|---|---|
| T01 | Client erhält IP per DHCP | IP aus 192.168.1.x vom DHCP-Server 192.168.1.1 | 192.168.1.101 erhalten | OK |
| T02 | Client erreicht das Internet (`ping 1.1.1.1`) | Antworten, 0 % Verlust | 4/4 Antworten, 2 ms | OK |
| T03 | Client erreicht den Server per Name (`ping SRVBE-013`) | Antworten | zuerst 100 % Verlust, nach Korrektur 4/4 | OK nach Korrektur |
| T04 | Client erreicht den Server per IP (`ping 192.168.1.20`) | Antworten | 4/4 Antworten, < 1 ms | OK |

![[ping-server-internet.png]]
Erster Versuch: Das Internet (1.1.1.1) antwortet, der Server **nicht**.

![[ping-server-ok.png]]
Zweiter Versuch: Der Server antwortet per Name und per IP.

> [!tip] Was man beim Ping sieht
> - `ping SRVBE-013` wurde zu `SRVBE-013.local` mit einer **IPv6-Link-Local-Adresse** (`fe80::…`) aufgelöst. Der Name wurde also lokal gefunden, nicht über den DNS-Server.
> - **Request timed out** obwohl der Name aufgelöst wird: Meist blockiert die **Windows-Firewall** auf dem Server den Ping (ICMP). Siehe [[Arbeitsplatzaufbau & IPv4-Netzwerkkonfiguration]].
> - **TTL=128** ist typisch für Windows-Geräte, **TTL=56** beim Internet zeigt, dass das Paket über mehrere Router kam.

Wie ein Testprotokoll aufgebaut ist: [[Betriebsdokumentation#12. Testprotokolle]].

## Monitoring mit PRTG

### Geräte und Sensoren
![[prtg-geraetebaum.png]]
PRTG läuft auf dem Server (`https://192.168.1.20`). Die **Auto-Discovery** hat die Geräte im Netz gefunden: Router, Access Point, Server, Switch (RMON) und ein Ping aufs Internet. Pro Gerät gibt es **Sensoren** wie Ping, DNS, HTTP/HTTPS, SSL, RDP oder beim Switch die **Port-Auslastung per SNMP**. Grün heisst *Up*, blau heisst *pausiert*.

### Grenzwerte einstellen
![[prtg-cpu-grenzwerte.png]]
Beim Sensor **CPU Load** (Kanal *Total*):
- **Upper Warning Limit 80 %**: Ab 80 % wird der Sensor **gelb** (Warnung).
- **Upper Error Limit 95 %**: Ab 95 % wird er **rot** (Fehler) und löst einen Alarm aus.

### Ausfall testen und benachrichtigen
![[prtg-log-ausfall.png]]
Zum Testen haben wir den Ping-Sensor von **SRV01** ausfallen lassen. Im Log sieht man die Kette: **Pausing → Warning → Down**.

![[prtg-log-benachrichtigung.png]]
Danach wird der **State Trigger** aktiv und die Benachrichtigung **„Mail IT-Chef Marco Brunner“** soll ein E-Mail schicken. Das ist unsere **Eskalationsmatrix** in der Praxis.

> [!warning] Mail kam nicht an
> Im Log steht **„Error while trying to send Email“** bei der **SMTP Configuration**. Ohne richtig eingestellten Mailserver (SMTP) kann PRTG keine Mails verschicken. Das gehört ins Testprotokoll als **nicht OK** mit Begründung.

Mehr zur Theorie: [[Monitoring mit PRTG]].

## Siehe auch
- [[Betriebsdokumentation]]
- [[LB2 – Ablauf & Meilensteine]]
- [[Monitoring mit PRTG]]
- [[MAC, IP, DHCP & DNS]]
