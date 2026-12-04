#! /bin/bash
# -*- coding: utf-8 -*-
#
# Stop Evolve Simulator started by before_test.sh and remove its temporary
# directory (venv, db and log). Use -k to keep the directory.
#
EVOLVE_SIM_DIR="${EVOLVE_SIM_DIR:-${TMPDIR:-/tmp}/evolve_simulator_${USER:-odoo}}"
PID_FILE="$EVOLVE_SIM_DIR/evolve_simulator.pid"

if [[ -f "$PID_FILE" ]]; then
    pid=$(cat "$PID_FILE")
    if kill "$pid" 2>/dev/null; then
        for _ in $(seq 10); do
            kill -0 "$pid" 2>/dev/null || break
            sleep 0.5
        done
        kill -0 "$pid" 2>/dev/null && kill -9 "$pid" 2>/dev/null
        echo "Evolve Simulator (pid $pid) stopped"
    fi
    rm -f "$PID_FILE"
else
    echo "Evolve Simulator not running"
fi
[[ $1 == "-k" ]] || rm -rf "$EVOLVE_SIM_DIR"
exit 0
