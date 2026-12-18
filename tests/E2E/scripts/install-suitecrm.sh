#!/usr/bin/env bash
set -euo pipefail
e2e_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
repo_dir="$(cd -- "$e2e_dir/../.." && pwd)"
action="${1:-install}"
env_file="${E2E_ENV_FILE:-$e2e_dir/.env}"
project="${E2E_PROJECT_NAME:-suitecrm-e2e}"
if [[ ! "$project" =~ ^suitecrm-e2e(-[a-z0-9]+)*$ ]]; then
    echo 'Project names must start with suitecrm-e2e.' >&2
    exit 1
fi
if [[ ! -f "$env_file" ]]; then
    if [[ "$action" != install ]]; then
        echo 'Install first or select an existing E2E_ENV_FILE.' >&2
        exit 1
    fi
    mkdir -p -- "$(dirname -- "$env_file")"
    umask 077
    {
        printf 'E2E_DB_PASSWORD=%s\n' "$(openssl rand -hex 24)"
        printf 'E2E_DB_ROOT_PASSWORD=%s\n' "$(openssl rand -hex 24)"
        printf 'E2E_ADMIN_PASSWORD=%s\n' "$(openssl rand -hex 24)"
        printf 'E2E_ADMIN_USER=e2e_admin\nE2E_PORT=%s\n' "${E2E_PORT:-8097}"
    } > "$env_file"
fi
export E2E_SOURCE_SHA
git_repo_dir="$repo_dir"
if command -v cygpath >/dev/null 2>&1; then
    git_repo_dir="$(cygpath -m "$repo_dir")"
fi
E2E_SOURCE_SHA="$(git -C "$git_repo_dir" rev-parse HEAD)"
compose_file="$e2e_dir/compose.yaml"
# Git Bash must pass container paths literally while Compose receives native file paths.
if command -v cygpath >/dev/null 2>&1; then
    env_file="$(cygpath -m "$env_file")"
    compose_file="$(cygpath -m "$compose_file")"
    export MSYS_NO_PATHCONV=1
fi
dc=(docker compose --project-name "$project" --env-file "$env_file" -f "$compose_file")
ready() {
    for ((attempt=1; attempt<=60; attempt++)); do
        if "${dc[@]}" exec -T app curl --fail --silent --output /dev/null http://localhost/; then
            return 0
        fi
        sleep 2
    done
    echo 'Application HTTP readiness timed out.' >&2
    return 1
}
probe() {
    ready
    "${dc[@]}" exec -T --user www-data app php /opt/e2e/probe.php
}
case "$action" in
    install)
        "${dc[@]}" up -d --build --wait --wait-timeout 180
        ready
        # Keep installer output private inside the dedicated container; it may contain configuration.
        "${dc[@]}" exec -T --user www-data app sh -c 'php /opt/e2e/provision.php > /tmp/suitecrm-provision.log 2>&1'
        "${dc[@]}" exec -T --user www-data app php /opt/e2e/seed.php
        probe
        ;;
    status) "${dc[@]}" ps; probe ;;
    logs) "${dc[@]}" logs --no-color --tail 120 ;;
    restart) "${dc[@]}" restart; probe ;;
    stop) "${dc[@]}" stop ;;
    reset)
        if [[ "${E2E_CONFIRM_RESET:-}" != "$project" ]]; then
            echo "Reset deletes only this project's application and database volumes. Set E2E_CONFIRM_RESET=$project to proceed." >&2
            exit 1
        fi
        "${dc[@]}" down --volumes
        bash "$0" install
        ;;
    *) echo 'Usage: install-suitecrm.sh {install|status|logs|restart|stop|reset}' >&2; exit 2 ;;
esac
