#!/bin/sh

if [ "$#" -ne 1 ]; then
    echo 'Usage: sh dev.sh {start|status|stop}' >&2
    exit 2
fi

case "$1" in
    start)  set -- up --build --wait ;;
    status) set -- ps --all ;;
    stop)   set -- stop ;;
    *)      echo 'Usage: sh dev.sh {start|status|stop}' >&2; exit 2 ;;
esac

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || exit 1
exec docker compose --file "$script_dir/compose.yaml" "$@"
