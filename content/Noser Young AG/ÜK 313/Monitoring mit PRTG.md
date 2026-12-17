---
tags: [uek313, monitoring, prtg, snmp, überwachung]
datum: 04.12.2026
quelle: ÜK 313 Tag 3, Auftrag 10 Monitoring mit PRTG
---

# Monitoring mit PRTG

Mit **Monitoring** überwacht man das Netzwerk, damit man Störungen merkt, **bevor** die Benutzer anrufen. Wir haben dafür **PRTG Network Monitor** von Paessler benutzt.

## Zentrales und dezentrales Monitoring

![[monitoring-zentral-dezentral.svg]]

| | Zentral | Dezentral |
|---|---|---|
| **Wie?** | Von **einem gebündelten Ort** aus wird die ganze Umgebung angeschaut und überwacht | Jeder Standort oder jedes System wird **einzeln** überwacht |
| **Vorteile** | einfache Installation, spart Ressourcen, **Gesamtübersicht** | **keine Belastung** des Netzwerks, **keine Verzögerung** beim Monitoring, günstiger, wenn die Lizenz pro Sensor kostet |
| **Nachteile** | je nach Grösse des Netzwerks **unübersichtlich**, kann je nach Lizenzkosten teuer werden, braucht **mehr Planung** | **keine Gesamtübersicht**, braucht mehr Zeit für die Kontrollen, aufwändig und zeitintensiv bei der Installation |

## Begriffe
| Begriff | Bedeutung |
|---|---|
| **Device / Host** | das Gerät, das überwacht wird |
| **Sensor** | misst einen Aspekt eines Geräts (z. B. Ping, CPU Load) |
| **Kanal (Channel)** | ein einzelner Messwert innerhalb eines Sensors (z. B. «Ping Time», «Total») |
| **Messwerte** | die geprüften Punkte bzw. Zahlen |
| **Logs** | speichern die Messwerte und Ereignisse |
| **Schwellwert / Limit** | ab wann eine **Warnung** oder ein **Fehler** ausgelöst wird |
| **Alarm** | die **Benachrichtigung**, wenn ein Limit überschritten wird (E-Mail, Ticket, SMS …) |

![[prtg-hierarchie.svg]]

## Sensor-Kategorien
Die Sensoren schauen die Geräte an: **CPU**, **Storage**, **General**, **Memory**, **Services** und **Simple Check** (z. B. Ping).
Man kann meistens darauf vertrauen, dass die Sensoren richtig eingestellt sind. Wenn nicht, merkt man es an **merkwürdigen Zahlen**.

## Typische Messpunkte in einem kleinen LAN
| Messpunkt | Was wird geprüft? |
|---|---|
| **Erreichbarkeit** | **Ping**: Ist das Gerät da, und wie schnell antwortet es? |
| **Interface** | **Up/Down**: Ist der Netzwerkport aktiv? |
| **CPU / RAM** | Sind die zentralen Geräte **überlastet**? |
| **Durchsatz** | **Mbit/s**: Wie stark wird das Netzwerk benutzt (Auslastung)? |
| **Temperatur** | Wird die Hardware **zu warm**? |
| **Dienste** | Sind die zentralen Dienste (z. B. DHCP, DNS) **funktionsfähig**? |

Je nach Gerät ist der Prozentwert, ab dem ein Alarm kommt, anders. Ein Server darf z. B. kurz 90 % CPU haben, ein Router eher nicht.

## Eskalationsmatrix
Eine **Tabelle**, in der festgehalten ist, **wann** was passiert und **wer** informiert wird:

| System | Sensor | Warning | Error | Wer wird informiert? |
|---|---|---|---|---|
| Router | Ping Time | > 50 ms | keine Antwort > 60 s | IT-Support (Ticket + SMS) |
| Server | CPU Load | > 80 % | > 95 % | IT-Support (Ticket) |
| Server | Freier Speicher C: | < 20 % | < 10 % | IT-Support (Ticket) |

Zusätzlich legt man **Prioritäten** fest, z. B. **P1 kritisch** (sofort reagieren), **P2 hoch** (innert Stunden), **P3 normal** (innert 1–2 Tagen).

## SNMP mit Read-Only
- Damit PRTG Werte über **SNMP** auslesen kann, muss man auf dem Gerät eine **Community** erstellen, z. B. **`public`**, mit dem Recht **READ ONLY**.
- **Read Only** heisst: PRTG darf alles **anschauen**, aber nichts verändern.
- Achtung: Die Community ist **case-sensitive** (`public` ≠ `Public`), und die Anfragen müssen vom PRTG-Rechner erlaubt sein (nicht nur von localhost).

## Praxis: mein Auftrag
- **PRTG** auf meinem Laptop installiert. Gruppen: **Lokal**, **Netzwerk** und **Internet**.
- Als zusätzliches Gerät hatte ich meine **Windows-Server-VM** in Hyper-V mit Ping-, WMI- und SNMP-Sensoren. Bei der VM musste ich in der Firewall **Ping (ICMP)** und **WMI** freigeben.
- **Limits** gesetzt, z. B. CPU Load «Total»: Warnung 80 %, Fehler 95 %.
- **Test:** Netzwerkadapter der VM getrennt. Nach 1–2 Minuten kam ein **PRTG-Ticket**, weil der Trigger erst nach **60 s im Fehlerzustand** auslöst. So gibt es keine Fehlalarme bei kurzen Aussetzern.
- Die **E-Mail kam nicht an**: Der eingebaute Mailserver von PRTG konnte nicht senden (Port 25 blockiert). Lösung wäre ein richtiger **SMTP-Relay** mit Login (z. B. Port 587).

## Siehe auch
- [[Netzwerk testen – Testkonzept & Sicherheit]]
- [[Umsetzungsplan]]
- [[ÜK 313 – Überblick]]
