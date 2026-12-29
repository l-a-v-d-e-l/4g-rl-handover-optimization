#!/bin/bash
# Starts the full testbed in the background: Open5GS core, ZMQ broker,
# two srsENBs, srsUE and the keep-alive ping. Run from anywhere; the script
# switches to the repository root because srsenb resolves config paths
# relative to the working directory.
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_ROOT" || exit 1

LOG_DIR="${HANDOVER_LOG_DIR:-$REPO_ROOT/logs}"
RUN_USER="${SUDO_USER:-$USER}"
# Project virtualenv (Ubuntu 26.04 does not allow pip into the system Python).
PY="$REPO_ROOT/.venv/bin/python"
[ -x "$PY" ] || PY=python3

echo "Stopping existing srsRAN and open5gs processes..."
# Match process names exactly / anchored command lines: a bare `pkill -f srsenb`
# also kills any shell whose command line merely mentions srsenb.
sudo pkill -9 -x srsenb
sudo pkill -9 -x srsue
sudo pkill -9 '^open5gs-'
sudo pkill -9 -f '^[^ ]*python3? -m handover\.broker$'
sudo pkill -9 -f '^ping 10\.45\.0\.1 '
# Anything still bound to a testbed port (e.g. a broker started by hand under
# another name, or a UE from an aborted launch) would break the new run.
sudo fuser -k -n tcp 2100 2101 2102 2103 2200 2201 5556 >/dev/null 2>&1
sleep 1

mkdir -p "$LOG_DIR"
sudo rm -f "$LOG_DIR"/*.log /tmp/core.log

# srsenb runs as root; pre-creating the files world-writable avoids the
# fs.protected_regular trap that left the logs empty in Phase 9.2.
echo "Pre-creating log files with permissive access..."
touch "$LOG_DIR/enb0.log" "$LOG_DIR/enb1.log" "$LOG_DIR/broker.log" "$LOG_DIR/enb0_stdout.log" "$LOG_DIR/enb1_stdout.log" "$LOG_DIR/ue_out.log" "$LOG_DIR/ue.log"
chmod 666 "$LOG_DIR"/*.log

echo "Starting Open5GS..."
sudo nohup ./scripts/launch/run_core.sh > /tmp/core.log 2>&1 < /dev/null &
sleep 3

echo "Starting Broker..."
sudo -u "$RUN_USER" BROKER_DEBUG="${BROKER_DEBUG:-}" "$PY" -m handover.broker > "$LOG_DIR/broker.log" 2>&1 &
sleep 2

echo "Starting eNB 0 (PCI=1)..."
tail -f /dev/null | sudo ./srsRAN_4G/build/srsenb/src/srsenb configs/srsran/enb0.conf > "$LOG_DIR/enb0_stdout.log" 2>&1 &

echo "Starting eNB 1 (PCI=2)..."
tail -f /dev/null | sudo ./srsRAN_4G/build/srsenb/src/srsenb configs/srsran/enb1.conf > "$LOG_DIR/enb1_stdout.log" 2>&1 &
sleep 5

echo "Starting UE..."
tail -f /dev/null | sudo ./srsRAN_4G/build/srsue/src/srsue configs/srsran/ue.conf > "$LOG_DIR/ue_out.log" 2>&1 &
echo "Waiting 8 seconds for UE network attach..."
sleep 8

echo "Starting Ping traffic (keeps the UE in RRC_CONNECTED)..."
ping 10.45.0.1 -I srsue0 -i 0.1 > "$LOG_DIR/ping.log" 2>&1 &

echo "Environment started successfully! Broker is ready."
