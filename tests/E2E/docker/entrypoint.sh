#!/usr/bin/env bash
set -euo pipefail
if [[ ! -e /var/www/html/.e2e-source-sha ]]; then
    if [[ -f /var/www/html/config.php ]]; then
        echo 'Refusing to initialize an existing application volume.' >&2
        exit 1
    fi
    cp -a /opt/suitecrm/. /var/www/html/
    cp /opt/source-sha /var/www/html/.e2e-source-sha
    chown -R www-data:www-data /var/www/html
elif ! cmp -s /opt/source-sha /var/www/html/.e2e-source-sha; then
    echo 'Source revision differs from this volume. Use a new project name or an explicit reset.' >&2
    exit 1
fi
cd /var/www/html
exec docker-php-entrypoint "$@"
