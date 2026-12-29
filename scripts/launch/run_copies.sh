#!/bin/bash
# Runs N independent testbed copies, each in its own network namespace (hoK),
# so the fixed ZMQ/UDP/S1AP ports and the srsue0 interface cannot collide.
#   scripts/launch/run_copies.sh start 2
#   scripts/launch/run_copies.sh stop
# Each copy has a run directory results/testbed_copies/K (own logs/, own MongoDB
# holding a copy of the open5gs subscriber DB). Talk to a copy with:
#   sudo ip netns exec hoK sudo -u $USER .venv/bin/python <script>
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO" || exit 1
RUNS="$REPO/results/testbed_copies"
USER_NAME="${SUDO_USER:-$USER}"
MIN_FREE_MB=4500   # one copy needs ~3 GB; always leave ~1.5 GB for the desktop

stop_all() {
  # The single-copy testbed (run_env.sh) uses the same binaries: stop it too.
  sudo pkill -9 -x srsue; sudo pkill -9 -x srsenb; sudo pkill -9 '^open5gs-'
  sudo pkill -9 -f '^[^ ]*python3? -m handover\.broker$'
  sudo pkill -9 -f '^ping 10\.45\.0\.1 '
  for ns in $(ip netns list | awk '$1 ~ /^ho[0-9]+$/ {print $1}'); do
    pids=$(sudo ip netns pids "$ns"); [ -n "$pids" ] && sudo kill $pids 2>/dev/null
    sleep 1
    pids=$(sudo ip netns pids "$ns"); [ -n "$pids" ] && sudo kill -9 $pids 2>/dev/null
    sudo ip netns del "$ns"
  done
}

start_copy() {
  local k=$1 ns=ho$1 dir="$RUNS/$1"
  local free_mb; free_mb=$(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo)
  if [ "$free_mb" -lt "$MIN_FREE_MB" ]; then
    echo "copy $k NOT started: only $free_mb MB available"; return 1
  fi
  mkdir -p "$dir/logs" "$dir/db"
  ln -sfn "$REPO/configs" "$dir/configs"
  sudo rm -f "$dir"/logs/*.log
  for f in enb0 enb1 broker enb0_stdout enb1_stdout ue_out ue core ping; do
    touch "$dir/logs/$f.log"; chmod 666 "$dir/logs/$f.log"
  done
  sudo ip netns add "$ns"
  local X="sudo ip netns exec $ns" U="sudo ip netns exec $ns sudo -u $USER_NAME"
  $X ip link set lo up
  $X ip tuntap add name ogstun mode tun
  cd "$dir" || return 1
  $U mongod --dbpath "$dir/db" --bind_ip 127.0.0.1 --nounixsocket --wiredTigerCacheSizeGB 0.25 \
     > logs/mongod.log 2>&1 < /dev/null &
  for _ in $(seq 20); do $U mongosh --quiet --eval 1 >/dev/null 2>&1 && break; sleep 0.5; done
  $U mongorestore --quiet --drop "$RUNS/dump" || return 1
  $X "$REPO/scripts/launch/run_core.sh" > logs/core.log 2>&1 < /dev/null &
  sleep 3
  $U env PYTHONPATH="$REPO" HANDOVER_LOG_DIR="$dir/logs" "$REPO/.venv/bin/python" -m handover.broker \
     > logs/broker.log 2>&1 < /dev/null &
  sleep 2
  for e in 0 1; do
    tail -f /dev/null | $X "$REPO/srsRAN_4G/build/srsenb/src/srsenb" configs/srsran/enb$e.conf > logs/enb${e}_stdout.log 2>&1 &
  done
  sleep 5
  tail -f /dev/null | $X "$REPO/srsRAN_4G/build/srsue/src/srsue" configs/srsran/ue.conf > logs/ue_out.log 2>&1 &
  for _ in $(seq 30); do grep -q "Network attach successful" logs/ue_out.log && break; sleep 1; done
  $X ping 10.45.0.1 -I srsue0 -i 0.1 > logs/ping.log 2>&1 < /dev/null &
  grep -q "Network attach successful" logs/ue_out.log && echo "copy $k attached" || { echo "copy $k FAILED to attach"; return 1; }
}

case "$1" in
  stop) stop_all; echo "stopped" ;;
  start)
    stop_all >/dev/null 2>&1
    mkdir -p "$RUNS"
    rm -rf "$RUNS/dump"; mongodump --quiet --db open5gs --out "$RUNS/dump" || exit 1
    for k in $(seq "${2:-2}"); do ( start_copy "$k" ) || exit 1; done
    echo "ALL COPIES READY" ;;
  *) echo "usage: $0 start N | stop"; exit 2 ;;
esac
