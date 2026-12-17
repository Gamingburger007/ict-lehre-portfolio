---
tags: [betriebssysteme, modul187, sicherheit, bitlocker, verschlüsselung]
---

# BitLocker – Datenlaufwerk verschlüsseln

> [!info] Lernziel der Lektion
> Ein **Datenlaufwerk** mit **BitLocker** verschlüsseln.

## Was ist BitLocker?
BitLocker ist die **Laufwerksverschlüsselung von Windows**. Die Daten auf dem Laufwerk werden verschlüsselt gespeichert. Wird ein Laptop oder eine Festplatte gestohlen, kann der Dieb ohne Passwort oder Wiederherstellungsschlüssel **nichts lesen**.

| Begriff | Bedeutung |
|---|---|
| **Betriebssystemlaufwerk** | Das Laufwerk mit Windows (meist `C:`), wird meist mit dem **TPM-Chip** entsperrt |
| **Datenlaufwerk** | Ein zusätzliches internes Laufwerk (z. B. `D:`), wird mit **Passwort** oder automatisch entsperrt |
| **Wechseldatenträger** | USB-Stick oder externe Festplatte, dafür gibt es **BitLocker To Go** |
| **Wiederherstellungsschlüssel** | 48-stelliger Notfallschlüssel, falls man das Passwort vergisst |

> [!important] Voraussetzung
> BitLocker gibt es in Windows **Pro, Enterprise und Education**, nicht in Windows Home.

## Schritt für Schritt
1. Im Explorer **Rechtsklick auf das Datenlaufwerk** → **BitLocker aktivieren** (oder Systemsteuerung → **BitLocker-Laufwerkverschlüsselung**).
2. **Entsperrmethode** wählen: **Kennwort** festlegen (oder Smartcard).
3. **Wiederherstellungsschlüssel sichern**: im Microsoft-Konto, als Datei oder ausgedruckt. **Nicht** auf dem Laufwerk selbst speichern, das man gerade verschlüsselt.
4. Wählen, wie viel verschlüsselt wird:
   - **Nur verwendeten Speicherplatz**: schneller, gut für neue Laufwerke
   - **Gesamtes Laufwerk**: langsamer, sicherer für Laufwerke, auf denen schon Daten waren
5. **Verschlüsselungsmodus** wählen:
   - **Neuer Verschlüsselungsmodus (XTS-AES)** für fest eingebaute Laufwerke
   - **Kompatibler Modus** für Laufwerke, die auch an älteren Windows-Versionen laufen sollen
6. **Verschlüsselung starten** und warten, bis sie fertig ist.

> [!tip] Automatisch entsperren
> Bei einem Datenlaufwerk kann man **„Automatisch entsperren“** einschalten. Dann wird es beim Anmelden ohne Passwort geöffnet, solange das Systemlaufwerk ebenfalls mit BitLocker verschlüsselt ist.

## Status prüfen
In einer **Eingabeaufforderung als Administrator**:
```cmd
manage-bde -status
```
Zeigt pro Laufwerk, ob es verschlüsselt ist, wie weit die Verschlüsselung ist und welche Schutzmethoden aktiv sind.

## Siehe auch
- [[Benutzerverwaltung – Admin vs. Standardbenutzer]] (nur Admins dürfen BitLocker einschalten)
- [[Firewall-Integration & Arbeitsplatzanalyse]]
- [[BIOS & UEFI]] (TPM-Chip)
