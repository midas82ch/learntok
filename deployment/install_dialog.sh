#!/bin/sh
# In einem privaten Übertragungsverzeichnis mit den Dateien aus deployment/README.md.
set -eu
test "$(id -u)" -eq 0
test -s /var/lib/learntok-katalog/katalog.sqlite3
test -s /etc/learntok/openai_api_key
/usr/bin/python3 -I -B -c "import yaml"
if ! id -u learntok-dialog >/dev/null 2>&1; then
  useradd --system --user-group --no-create-home --home-dir /nonexistent \
    --shell /usr/sbin/nologin learntok-dialog
fi
if runuser -u learntok-dialog -- test -r /var/lib/learntok-katalog/katalog.sqlite3; then
  echo "Unerwarteter Datenbankzugriff des Dialogkontos." >&2
  exit 1
fi
dir=/usr/local/lib/learntok/dialogdienst
install -d -o root -g root -m 0755 "$dir" "$dir/dialog" "$dir/katalog" "$dir/deployment" "$dir/paedagogik"
install -o root -g root -m 0644 dialogregeln.yaml dialogzustaende.yaml "$dir/paedagogik/"
install -o root -g root -m 0644 __init__.py dienst.py freigaben.py freitext.py limit.py modell.py regeln.py steuerung.py wissen.py zustand.py "$dir/dialog/"
install -o root -g root -m 0644 catalog.py methoden.json "$dir/katalog/"
install -o root -g root -m 0644 check_openai.py dialogdienst.py "$dir/deployment/"
install -o root -g root -m 0644 learntok-freigaben.socket learntok-freigaben@.service /etc/systemd/system/
install -o root -g root -m 0755 learntok-dialog /usr/local/sbin/
systemd-analyze verify /etc/systemd/system/learntok-freigaben.socket /etc/systemd/system/learntok-freigaben@.service
systemctl daemon-reload
systemctl enable --now learntok-freigaben.socket
systemctl is-active learntok-freigaben.socket
