"""ZMQ channel emulator between two srsENBs and one srsUE.

IQ path: DL mixes g0*eNB0 + g1*eNB1 for the UE, UL copies the UE stream to
both eNBs scaled by g0/g1, in perfect lockstep (see docs/hatalar_ve_cozumler.md
H03). All mobility logic (radio clock, channel, serving cell, RLF, reward
accounting) lives in broker_core.BrokerCore; this file is only transport.

Run from the repository root:  python3 -m handover.broker
"""
import json
import os
import subprocess
import threading
import time

import numpy as np
import zmq

from handover.broker_core import BrokerCore, StreamAligner, mix_dl
from handover.paths import ENB0_LOG, ENB1_LOG, LOG_DIR

# ZMQ Ports
ENB_CELL0_TX = "tcp://localhost:2100"
ENB_CELL0_RX = "tcp://*:2101"
ENB_CELL1_TX = "tcp://localhost:2102"
ENB_CELL1_RX = "tcp://*:2103"
UE_RX = "tcp://*:2200"
UE_TX = "tcp://localhost:2201"
STATE_PORT = 5556
DEBUG = bool(os.environ.get("BROKER_DEBUG"))

os.makedirs(LOG_DIR, exist_ok=True)
core = BrokerCore(event_log_path=str(LOG_DIR / "broker_events.csv"))
assert core.channel.n_cells == 2, "the ZMQ broker wires exactly two srsENBs (eNB0, eNB1)"


def log_monitor_thread(log_file, cell_id):
    print(f"[Log Monitor] Starting tail -F on {log_file}...", flush=True)
    while True:
        process = subprocess.Popen(['tail', '-F', '-n', '0', log_file],
                                   stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT,
                                   text=True)
        try:
            for line in process.stdout:
                core.on_log_line(line, cell_id)
        except Exception as e:
            print(f"[Log Monitor] Error reading {log_file}: {e}")
        finally:
            process.kill()
            process.wait()

        # If process died, wait a bit and restart
        time.sleep(1.0)

def downlink_thread():
    context = zmq.Context()
    req0 = context.socket(zmq.REQ)
    req0.setsockopt(zmq.RCVTIMEO, 60000)
    req0.connect(ENB_CELL0_TX)
    req1 = context.socket(zmq.REQ)
    req1.setsockopt(zmq.RCVTIMEO, 60000)
    req1.connect(ENB_CELL1_TX)
    rep_ue = context.socket(zmq.REP)
    rep_ue.setsockopt(zmq.RCVTIMEO, 60000)
    rep_ue.bind(UE_RX)
    
    rng = np.random.default_rng()
    aligner = StreamAligner()
    print("[Broker DL] Thread started...", flush=True)
    count_dl = 0
    
    while True:
        try:
            _ = rep_ue.recv()
            
            req0.send(b'\xff')
            msg0 = req0.recv()
            
            req1.send(b'\xff')
            msg1 = req1.recv()
                
            g0, g1 = core.gains
            if DEBUG and (count_dl < 300 or count_dl % 1000 == 0):
                print(f"[DL dbg] n={count_dl} len0={len(msg0)} len1={len(msg1)} g0={g0:.4g} g1={g1:.4g} "
                      f"t={core.radio_time:.4f}", flush=True)

            if len(msg0) < 8:
                msg0 = bytes(8)
            elif len(msg0) % 8 != 0:
                msg0 = msg0[:len(msg0) - (len(msg0)%8)]
            if len(msg1) < 8:
                msg1 = bytes(8)
            elif len(msg1) % 8 != 0:
                msg1 = msg1[:len(msg1) - (len(msg1)%8)]
                
            iq0 = np.frombuffer(msg0, dtype=np.complex64)
            iq1 = aligner.align(iq0, np.frombuffer(msg1, dtype=np.complex64))
            rep_ue.send(mix_dl(iq0, iq1, g0, g1, core.dl_noise_rel, rng).tobytes())

            # Advance the radio clock by what eNB0 actually produced.
            core.on_samples(len(msg0) // 8)

            count_dl += 1
            if count_dl % 5000 == 0:
                print(f"[DL] count={count_dl}", flush=True)
                
        except zmq.error.ZMQError as e:
            print(f"[Broker DL] Timeout/Error: {e}. Recreating DL sockets to recover...", flush=True)
            req0.close(linger=0)
            req1.close(linger=0)
            rep_ue.close(linger=0)
            req0 = context.socket(zmq.REQ)
            req0.setsockopt(zmq.RCVTIMEO, 60000)
            req0.connect(ENB_CELL0_TX)
            req1 = context.socket(zmq.REQ)
            req1.setsockopt(zmq.RCVTIMEO, 60000)
            req1.connect(ENB_CELL1_TX)
            rep_ue = context.socket(zmq.REP)
            rep_ue.setsockopt(zmq.RCVTIMEO, 60000)
            rep_ue.bind(UE_RX)
            continue

def uplink_thread():
    context = zmq.Context()
    req_ue = context.socket(zmq.REQ)
    req_ue.setsockopt(zmq.RCVTIMEO, 60000)
    req_ue.connect(UE_TX)
    
    rep0 = context.socket(zmq.REP)
    rep0.setsockopt(zmq.RCVTIMEO, 60000)
    rep0.bind(ENB_CELL0_RX)
    rep1 = context.socket(zmq.REP)
    rep1.setsockopt(zmq.RCVTIMEO, 60000)
    rep1.bind(ENB_CELL1_RX)
    
    print("[Broker UL] Thread started...", flush=True)
    count_ul = 0
    
    while True:
        try:
            # PERFECT LOCKSTEP: Wait for BOTH eNB0 and eNB1 to ask for UL
            _ = rep0.recv()
            _ = rep1.recv()
                
            # Ask UE for ONE chunk
            req_ue.send(b'\xff')
            ue_msg = req_ue.recv()
                
            if len(ue_msg) < 8:
                ue_msg = bytes(8)
            elif len(ue_msg) % 8 != 0:
                ue_msg = ue_msg[:len(ue_msg) - (len(ue_msg)%8)]
                
            g0, g1 = core.gains

            if g0 == 1.0:
                rep0.send(ue_msg)
            else:
                iq = np.frombuffer(ue_msg, dtype=np.complex64)
                rep0.send((iq * g0).astype(np.complex64, copy=False).tobytes())
                
            if g1 == 1.0:
                rep1.send(ue_msg)
            else:
                iq = np.frombuffer(ue_msg, dtype=np.complex64)
                rep1.send((iq * g1).astype(np.complex64, copy=False).tobytes())
                
            count_ul += 1
            if count_ul % 5000 == 0:
                print(f"[UL] count={count_ul}", flush=True)
                
        except zmq.error.ZMQError as e:
            print(f"[Broker UL] Timeout/Error: {e}. Recreating UL sockets to recover...", flush=True)
            req_ue.close(linger=0)
            rep0.close(linger=0)
            rep1.close(linger=0)
            req_ue = context.socket(zmq.REQ)
            req_ue.setsockopt(zmq.RCVTIMEO, 60000)
            req_ue.connect(UE_TX)
            rep0 = context.socket(zmq.REP)
            rep0.setsockopt(zmq.RCVTIMEO, 60000)
            rep0.bind(ENB_CELL0_RX)
            rep1 = context.socket(zmq.REP)
            rep1.setsockopt(zmq.RCVTIMEO, 60000)
            rep1.bind(ENB_CELL1_RX)
            continue


def state_server_thread():
    context = zmq.Context()
    sock = context.socket(zmq.REP)
    sock.setsockopt(zmq.RCVTIMEO, 60000)
    sock.bind(f"tcp://*:{STATE_PORT}")
    print(f"[State Server] Listening on {STATE_PORT}...", flush=True)

    while True:
        try:
            msg = sock.recv_json()
        except zmq.error.Again:
            continue
        try:
            reply = core.handle(msg)
        except Exception as e:  # never leave the REQ peer hanging
            reply = {"error": repr(e)}
        sock.send_string(json.dumps(reply))


def _die_on_thread_crash(args):
    # An IQ thread that dies leaves srsRAN blocked in lockstep forever; fail
    # loudly instead so the environment sees "broker unreachable" at once.
    import traceback
    traceback.print_exception(args.exc_type, args.exc_value, args.exc_traceback)
    print(f"[Broker] thread {args.thread.name} crashed; exiting", flush=True)
    os._exit(1)


if __name__ == "__main__":
    threading.excepthook = _die_on_thread_crash
    threads = [
        threading.Thread(target=state_server_thread, daemon=True),
        threading.Thread(target=downlink_thread, daemon=True),
        threading.Thread(target=uplink_thread, daemon=True),
        threading.Thread(target=log_monitor_thread, args=(str(ENB0_LOG), 0), daemon=True),
        threading.Thread(target=log_monitor_thread, args=(str(ENB1_LOG), 1), daemon=True),
    ]
    for t in threads:
        t.start()

    print("[Broker] All threads started. Press Ctrl+C to exit.\n", flush=True)

    while True:
        time.sleep(10)
        st = core.handle({"cmd": "status"})
        print(f"[Broker] radio_time={st['radio_time']:.1f}s serving={st['serving_cell']} "
              f"radio/wall={st['radio_rate']}", flush=True)
