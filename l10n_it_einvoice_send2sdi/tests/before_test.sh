#! /bin/bash
# -*- coding: utf-8 -*-
#
# Prepare the test environment: run Evolve Simulator as daemon in a temporary
# python3 virtual environment. Stop it with after_test.sh
#
# Environment variables (all optional):
#   EVOLVE_SIM_SRC     simulator source (default /home/odoo/devel/pypi/evolve_simulator)
#   EVOLVE_SIM_DIR     working dir for venv, pid, log and db (removed by after_test.sh)
#   EVOLVE_SIM_PYTHON  python3 interpreter (default python3)
#   EVOLVE_SIM_HOST    bind address (default 127.0.0.1)
#   EVOLVE_SIM_PORT    TCP port (default 5099)
# Tests read the same EVOLVE_SIM_HOST / EVOLVE_SIM_PORT to find the simulator.
#
EVOLVE_SIM_SRC="${EVOLVE_SIM_SRC:-/home/odoo/devel/pypi/evolve_simulator}"
EVOLVE_SIM_DIR="${EVOLVE_SIM_DIR:-${TMPDIR:-/tmp}/evolve_simulator_${USER:-odoo}}"
EVOLVE_SIM_PYTHON="${EVOLVE_SIM_PYTHON:-python3}"
EVOLVE_SIM_HOST="${EVOLVE_SIM_HOST:-127.0.0.1}"
EVOLVE_SIM_PORT="${EVOLVE_SIM_PORT:-5099}"
VENV="$EVOLVE_SIM_DIR/venv"
PID_FILE="$EVOLVE_SIM_DIR/evolve_simulator.pid"
LOG_FILE="$EVOLVE_SIM_DIR/evolve_simulator.log"
URL="http://$EVOLVE_SIM_HOST:$EVOLVE_SIM_PORT"

die() {
    echo "before_test.sh: $1" >&2
    exit 1
}

[[ -f "$EVOLVE_SIM_SRC/setup.py" ]] || die "Simulator source $EVOLVE_SIM_SRC not found"
"$EVOLVE_SIM_PYTHON" -c "import sys; sys.exit(sys.version_info < (3, 7))" 2>/dev/null \
    || die "$EVOLVE_SIM_PYTHON is not python 3.7+"

# Stop a simulator left running by a previous session
[[ -x "$(dirname "$0")/after_test.sh" ]] && "$(dirname "$0")/after_test.sh" >/dev/null

# 1. Temporary virtual environment
rm -rf "$EVOLVE_SIM_DIR"
mkdir -p "$EVOLVE_SIM_DIR/filestore" || die "Cannot create $EVOLVE_SIM_DIR"
echo "Creating venv $VENV"
"$EVOLVE_SIM_PYTHON" -m venv "$VENV" || die "Cannot create venv $VENV"

# 2. Install simulator
echo "Installing $EVOLVE_SIM_SRC"
"$VENV/bin/python" -m pip install -q --disable-pip-version-check "$EVOLVE_SIM_SRC" \
    || die "Cannot install $EVOLVE_SIM_SRC"

# 3. Run simulator as daemon; tests drive the SdI workflow by the simulator API
echo "Starting Evolve Simulator at $URL"
cd "$EVOLVE_SIM_DIR" || die "Cannot enter $EVOLVE_SIM_DIR"
setsid nohup "$VENV/bin/evolve-simulator" \
    -H "$EVOLVE_SIM_HOST" -p "$EVOLVE_SIM_PORT" \
    -d "sqlite:///$EVOLVE_SIM_DIR/evolve_simulator.db" \
    --sdi-delay 3600 --outcome-delay 3600 \
    --filestore "$EVOLVE_SIM_DIR/filestore" \
    --pid-file "$PID_FILE" >"$LOG_FILE" 2>&1 </dev/null &
cd - >/dev/null || true

# Wait until simulator answers
for _ in $(seq 30); do
    if "$VENV/bin/python" -c "import urllib.request as u; u.urlopen('$URL/sim/api/settings', timeout=1)" 2>/dev/null; then
        echo "Evolve Simulator running (pid $(cat "$PID_FILE"), log $LOG_FILE)"
        exit 0
    fi
    sleep 1
done
cat "$LOG_FILE" >&2
die "Evolve Simulator did not start"
