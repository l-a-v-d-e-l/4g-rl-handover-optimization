#!/bin/bash

# =========================================================================
# 5G RL Handover - Tam Otomatik Eğitim Yöneticisi (Tmux Versiyonu)
# =========================================================================

SESSION_NAME="handover_sim"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$REPO_ROOT" || exit 1
PY="$REPO_ROOT/.venv/bin/python"
[ -x "$PY" ] || PY=python3

echo "[1/4] Önceki zombi işlemler ve arka plan servisleri temizleniyor..."
sudo pkill -9 -f srsenb
sudo pkill -9 -f srsue
sudo pkill -9 open5gs
pkill -9 -f handover.broker
pkill -9 -f train_ppo
pkill -9 -f ping

# Eğer daha önceden açık kalmış tmux oturumu varsa kapat
tmux kill-session -t $SESSION_NAME 2>/dev/null
sleep 2

echo "[2/4] Open5GS Çekirdek Ağı başlatılıyor..."
sudo ./scripts/launch/run_core.sh > /tmp/core.log 2>&1 &
sleep 2

echo "[3/4] Tmux ekranları hazırlanıyor ve bileşenler sırayla başlatılıyor..."
# Yeni bir tmux oturumu başlat (Arka planda)
tmux new-session -d -s $SESSION_NAME

# Ekranı bölme işlemi (4 ana parça + 1 alt parça)
tmux split-window -h      # Ekranı dikey olarak ikiye böl (Sol ve Sağ)
tmux select-pane -t 0
tmux split-window -v      # Sol tarafı yatay olarak ikiye böl
tmux select-pane -t 2
tmux split-window -v      # Sağ tarafı yatay olarak ikiye böl

# En alta tüm genişliği kaplayan bir eğitim ekranı aç (%30 yükseklik)
tmux select-pane -t 1
tmux split-window -v -f -p 30 

# Şu anki Pane Düzeni:
# +----------------+----------------+
# | 0: ZMQ Broker  | 2: eNB1        |
# +----------------+----------------+
# | 1: eNB0        | 3: UE          |
# +----------------+----------------+
# | 4: RL Ajanı (train_ppo.py)      |
# +----------------+----------------+

# --- 1. ZMQ Broker Başlat ---
tmux send-keys -t $SESSION_NAME:0.0 "echo '--- ZMQ BROKER ---'; $PY -m handover.broker" C-m
sleep 2

# --- 2. eNB0 ve eNB1 Başlat ---
tmux send-keys -t $SESSION_NAME:0.1 'echo "--- eNB0 (Kaynak Hücre) ---"; sudo ./srsRAN_4G/build/srsenb/src/srsenb configs/srsran/enb0.conf' C-m
tmux send-keys -t $SESSION_NAME:0.2 'echo "--- eNB1 (Hedef Hücre) ---"; sudo ./srsRAN_4G/build/srsenb/src/srsenb configs/srsran/enb1.conf' C-m
echo "Baz istasyonlarının ayağa kalkması bekleniyor (5 saniye)..."
sleep 5

# --- 3. srsUE Başlat ---
tmux send-keys -t $SESSION_NAME:0.3 'echo "--- KULLANICI EKİPMANI (UE) ---"; sudo ./srsRAN_4G/build/srsue/src/srsue configs/srsran/ue.conf' C-m
echo "UE'nin ağa bağlanması ve IP alması bekleniyor (10 saniye)..."
sleep 10

# --- 4. Can Suyu (Ping) Başlat ---
# Ping komutunu eğitim ekranının arka planında çalıştırıyoruz
tmux send-keys -t $SESSION_NAME:0.4 'echo "Ping (Can Suyu) başlatılıyor..."; ping 10.45.0.1 -I srsue0 -i 0.1 > /dev/null &' C-m
sleep 1

# --- 5. RL Eğitimini Başlat ---
echo "[4/4] Eğitim başlıyor! Tmux arayüzüne bağlanılıyor..."
tmux send-keys -t $SESSION_NAME:0.4 "echo '--- PPO EĞİTİM AJANI ---'; $PY scripts/sanity_check_3gpp.py 15 && $PY scripts/train_ppo.py --env srsran" C-m

# Hazırlanan Tmux ekranını sizin monitörünüze yansıt
tmux attach-session -t $SESSION_NAME
