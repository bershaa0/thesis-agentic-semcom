#!/bin/sh
set -eu
[ "$(id -u)" = 0 ]
[ "$#" = 2 ]
[ "$1" = /opt/fd001-v2-generated-smoke-attempt02 ]
exec /usr/bin/python3 -B "$1/dispatch_fd001_attempt02.py" "$2"
