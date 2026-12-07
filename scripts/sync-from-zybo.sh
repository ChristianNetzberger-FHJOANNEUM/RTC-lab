#!/usr/bin/env bash
# Zybo -> PC: nur *.py aus rtc_lab1/2/3 nach zybo-sources-local/ (rsync über SSH).
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
CONFIG_FILE="${SCRIPT_DIR}/zybo-sync.config"
LOCAL_ROOT="${REPO_ROOT}/zybo-sources-local"

DRY_RUN=()
if [[ "${1:-}" == "--dry-run" ]]; then
  DRY_RUN=(--dry-run)
  shift
fi
if [[ $# -gt 0 ]]; then
  echo "Usage: $0 [--dry-run]" >&2
  exit 1
fi

if [[ ! -f "${CONFIG_FILE}" ]]; then
  echo "Fehler: ${CONFIG_FILE} fehlt." >&2
  echo "Kopiere scripts/zybo-sync.config.example nach scripts/zybo-sync.config und passe ZYBO_HOST an." >&2
  exit 1
fi

# shellcheck source=/dev/null
source "${CONFIG_FILE}"

: "${ZYBO_HOST:?ZYBO_HOST in zybo-sync.config setzen}"
: "${ZYBO_USER:=debian}"
: "${ZYBO_PORT:=22}"
: "${REMOTE_HOME:=.}"
: "${ZYBO_LABS:=rtc_lab1 rtc_lab2 rtc_lab3}"

if ! command -v rsync >/dev/null 2>&1; then
  echo "Fehler: rsync ist nicht installiert (in WSL: sudo apt install rsync openssh-client)." >&2
  exit 1
fi

if [[ -n "${ZYBO_RSYNC_RSH:-}" ]]; then
  RSYNC_RSH="${ZYBO_RSYNC_RSH}"
else
  SSH_BIN=(ssh -p "${ZYBO_PORT}" -o ConnectTimeout=10)
  if [[ -n "${ZYBO_SSH_IDENTITY:-}" ]]; then
    SSH_BIN+=(-i "${ZYBO_SSH_IDENTITY}")
  fi
  # WSL2: Linux-SSH erreicht oft kein LAN; Windows-OpenSSH kann das Board erreichen.
  if grep -qi microsoft /proc/version 2>/dev/null; then
    WIN_SSH="/mnt/c/Windows/System32/OpenSSH/ssh.exe"
    if [[ -x "${WIN_SSH}" ]] && ! ping -c 1 -W 2 "${ZYBO_HOST}" &>/dev/null; then
      SSH_BIN=("${WIN_SSH}" -p "${ZYBO_PORT}" -o ConnectTimeout=10)
      if [[ -n "${ZYBO_SSH_IDENTITY:-}" ]]; then
        SSH_BIN+=(-i "${ZYBO_SSH_IDENTITY}")
      fi
      echo "Hinweis: WSL2 ohne direktes LAN — nutze Windows OpenSSH (${WIN_SSH})."
      echo "         Passwort bei Aufforderung: debian (Standard-Image)."
      echo
    fi
  fi
  RSYNC_RSH="${SSH_BIN[*]}"
fi

mkdir -p "${LOCAL_ROOT}"

echo "Quelle:  ${ZYBO_USER}@${ZYBO_HOST}:${REMOTE_HOME}/<lab>/"
echo "Ziel:    ${LOCAL_ROOT}/"
echo "Filter:  nur *.py (Unterordner bleiben erhalten)"
[[ ${#DRY_RUN[@]} -gt 0 ]] && echo "Modus:   --dry-run (es wird nichts geschrieben)"
echo

for lab in ${ZYBO_LABS}; do
  remote="${ZYBO_USER}@${ZYBO_HOST}:${REMOTE_HOME}/${lab}/"
  dest="${LOCAL_ROOT}/${lab}/"
  mkdir -p "${dest}"

  echo "==> ${lab}"
  rsync -avz "${DRY_RUN[@]}" -e "${RSYNC_RSH}" \
    --prune-empty-dirs \
    --include='*/' \
    --include='*.py' \
    --exclude='*' \
  "${remote}" "${dest}"
done

echo
echo "Fertig."