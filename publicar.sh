#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
install -d /var/www/html/demanda
install -m 644 index.html /var/www/html/demanda/index.html
service apache2 status >/dev/null 2>&1 || service apache2 start
python3 -c "import urllib.request as u; assert u.urlopen('http://127.0.0.1/demanda/').read()==open('index.html','rb').read()"
