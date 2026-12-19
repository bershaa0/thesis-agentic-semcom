#!/bin/sh
# Use the fixed, hash-bound appliance adjacent to the generated-only shim.
set -eu
case "$0" in /*) ;; *) exit 126 ;; esac
export LIBGUESTFS_PATH="${0%/*}/guestfish-appliance"
for member in README.fixed kernel initrd root; do
    path=$LIBGUESTFS_PATH/$member
    if [ ! -f "$path" ] || [ ! -r "$path" ] || [ -L "$path" ]; then
        printf 'Fixed guestfish appliance member missing or unreadable: %s\n' "$member" >&2
        exit 126
    fi
done
exec /usr/bin/guestfish "$@"
