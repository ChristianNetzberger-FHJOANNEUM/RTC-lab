# Python-Skripte vom Zybo auf den PC holen (rsync)

Dieses Repo enthält ein Skript, das **nur vom Zybo zum PC** synchronisiert (**kein** Rückweg aufs Board). Übertragen werden ausschließlich Dateien mit der Endung **`.py`** aus den Ordnern `rtc_lab1`, `rtc_lab2` und `rtc_lab3`.

Die lokale Kopie liegt unter:

```text
RTC-lab/zybo-sources-local/
  rtc_lab1/
  rtc_lab2/
  rtc_lab3/
```

Dort kannst du die Dateien mit Git versionieren. Binaries, `__pycache__`, Bilder usw. werden **nicht** kopiert.

## Voraussetzungen

| Komponente | Hinweis |
|------------|---------|
| **WSL** | z. B. Debian (`wsl -d Debian`) |
| **Pakete in WSL** | `rsync`, `openssh-client` — Installation: `sudo apt update && sudo apt install rsync openssh-client` |
| **Netzwerk** | PC und Zybo im gleichen Netz (oder erreichbare IP) |
| **Zybo-Login** | Standard-Image: Benutzer `debian`, Passwort `debian` |

Das Skript nutzt **rsync über SSH** (direkt zum Board), **nicht** den SSHFS-Laufwerk-Buchstaben `U:`.

## Einmalige Einrichtung

1. Repository klonen bzw. öffnen, z. B. `C:\_Git\RTC-lab`.
2. In WSL ins Repo wechseln:
   ```bash
   cd /mnt/c/_Git/RTC-lab
   ```
3. Konfiguration anlegen:
   ```bash
   cp scripts/zybo-sync.config.example scripts/zybo-sync.config
   ```
4. In `scripts/zybo-sync.config` mindestens **`ZYBO_HOST`** auf die IP deines Zybo setzen (siehe unten).

`zybo-sync.config` ist in `.gitignore` — jede*r Student*in behält seine eigene IP lokal.

## Was du in `zybo-sync.config` anpassen musst

| Variable | Pflicht | Bedeutung |
|----------|---------|-----------|
| **`ZYBO_HOST`** | **ja** | IP oder Hostname des Zybo, z. B. `192.168.2.42` |
| **`ZYBO_USER`** | nein | Standard `debian` (Übungs-Image) |
| **`ZYBO_PORT`** | nein | Standard `22` |
| **`ZYBO_SSH_IDENTITY`** | nein | Pfad zu einem SSH-Key in WSL; wenn leer, fragt SSH nach dem Passwort (`debian`) |
| **`REMOTE_HOME`** | nein | Verzeichnis auf dem Zybo relativ zum Home von `ZYBO_USER`; Standard `.` (= `/home/debian`) |
| **`ZYBO_LABS`** | nein | Welche Ordner kopiert werden; Standard `rtc_lab1 rtc_lab2 rtc_lab3` |
| **`ZYBO_RSYNC_RSH`** | nein | Komplettes `rsync -e …`-Kommando (Experten); überschreibt die automatische SSH-Wahl |

### WSL2 und Netzwerk (wichtig unter Windows)

Unter **WSL2** kann `ping`/`ssh` aus Linux zum Zybo im LAN **fehlschlagen**, obwohl Windows das Board erreicht (z. B. SSHFS-Laufwerk `U:`).

Das Skript erkennt das und wechselt in dem Fall auf **Windows OpenSSH** (`/mnt/c/Windows/System32/OpenSSH/ssh.exe`). Dort Passwort **`debian`** eingeben, wenn kein SSH-Key gesetzt ist.

Alternativen:

- In `%UserProfile%\.wslconfig` den Modus **`networkingMode=mirrored`** setzen (WSL neu starten) — dann funktioniert oft auch Linux-`ssh` direkt.
- Optional **`ZYBO_RSYNC_RSH`** setzen, z. B. mit installiertem **PuTTY** `plink` (Passwort **nicht** ins Repo schreiben; nur in lokaler `zybo-sync.config`).

### IP-Adresse des Zybo finden

Am Zybo (Konsole oder per SSH) z. B.:

```bash
hostname -I
```

Oder im Netzwerk-Setup der Übung nachsehen. Dieselbe Adresse muss aus WSL erreichbar sein:

```bash
ping -c 2 DEINE_ZYBO_IP
ssh debian@DEINE_ZYBO_IP
```

Beim ersten SSH-Verbindungsaufbau den Host-Key mit `yes` bestätigen.

## Skript ausführen

Aus dem Repo-Root in WSL:

```bash
chmod +x scripts/sync-from-zybo.sh   # einmalig
./scripts/sync-from-zybo.sh
```

**Probelauf ohne Schreiben:**

```bash
./scripts/sync-from-zybo.sh --dry-run
```

Unter Windows (PowerShell), ohne manuell in WSL zu wechseln:

```powershell
wsl -d Debian -e bash -lc "cd /mnt/c/_Git/RTC-lab && ./scripts/sync-from-zybo.sh"
```

(Pfad anpassen, wenn das Repo woanders liegt.)

## Was das Skript technisch macht

Für jeden Eintrag in `ZYBO_LABS` (Standard: drei Labs) wird ausgeführt:

```text
rsync über SSH von:
  debian@<ZYBO_HOST>:~/rtc_labN/
nach:
  <Repo>/zybo-sources-local/rtc_labN/
```

**Filterregeln:**

- `--include='*/'` — Verzeichnisstruktur (z. B. `solutions/`) beibehalten
- `--include='*.py'` — nur Python-Dateien übertragen
- `--exclude='*'` — alles andere ignorieren

**Verhalten:**

- Neuere/geänderte `.py` auf dem Zybo werden auf dem PC aktualisiert.
- Es gibt **kein** `--delete`: `.py`, die lokal existieren, der Board-Ordner aber nicht mehr liefert, werden auf dem PC **nicht** automatisch gelöscht (sicherer für den Einstieg).
- Richtung ist **nur Zybo → PC**; ein Push zurück aufs Board ist bewusst nicht vorgesehen.

## Git-Workflow (kurz)

1. `./scripts/sync-from-zybo.sh`
2. `git status` im Repo-Root
3. Änderungen in `zybo-sources-local/` committen

## Fehlerbehebung

| Problem | Mögliche Lösung |
|---------|------------------|
| `ZYBO_HOST in zybo-sync.config setzen` | `zybo-sync.config` anlegen und IP eintragen |
| `Connection timed out` | IP prüfen, Kabel/WLAN, Zybo eingeschaltet |
| `Permission denied` | User `debian`, Passwort `debian`; oder SSH-Key in `ZYBO_SSH_IDENTITY` |
| `No such file or directory` (remote) | Lab-Ordner auf dem Board prüfen (`ls ~/rtc_lab1`); ggf. `ZYBO_LABS` oder `REMOTE_HOME` anpassen |
| `rsync: command not found` | In WSL: `sudo apt install rsync` |

## Hinweis für Lehrende / eigenes Board

Wenn du am Board mit einem **anderen** Benutzer arbeitest (z. B. per SSHFS als `net`), setze in deiner lokalen `zybo-sync.config` nur `ZYBO_USER` und ggf. `REMOTE_HOME` entsprechend — das Skript im Repo bleibt für alle Studierenden unverändert.