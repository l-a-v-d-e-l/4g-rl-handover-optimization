#!/bin/bash
trap 'kill $(jobs -p) 2>/dev/null; wait' SIGINT SIGTERM EXIT
cd "$(dirname "${BASH_SOURCE[0]}")/../../open5gs/install/bin" || exit 1

echo "Starting Open5GS 4G/5G Core Network..."

# EPC components
./open5gs-hssd &
./open5gs-pcrfd &
./open5gs-mmed &
./open5gs-sgwcd &
./open5gs-sgwud &

# 5GC components
./open5gs-nrfd &
./open5gs-scpd &
./open5gs-smfd &
./open5gs-amfd &
./open5gs-upfd &
./open5gs-ausfd &
./open5gs-udmd &
./open5gs-udrd &
./open5gs-pcfd &
./open5gs-nssfd &
./open5gs-bsfd &

echo "All Core components started. Press Ctrl+C to stop."
wait
