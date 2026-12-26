#!/bin/sh
# LT-018.1 · Als root ausführen. Bei vorhandener Datenbank nie neu erzeugen.
set -eu
umask 077
key=/etc/learntok/pilot_schluessel
if ! test -e "$key"; then
    test ! -s /var/lib/learntok-web/zugang.sqlite3
    (set -C; head -c 32 /dev/urandom > "$key")
fi
test "$(wc -c < "$key")" -eq 32
chown root:root "$key"
chmod 0600 "$key"
