import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from handover.paths import TENSORBOARD_DIR
import os
import matplotlib.pyplot as plt
import seaborn as sns
from tensorboard.backend.event_processing.event_accumulator import EventAccumulator

def extract_and_plot():
    # Setup aesthetic style
    sns.set_theme(style="whitegrid")
    
    import glob
    # usage: extract_tb.py [models/runs/<run>]  (default: legacy models/tensorboard)
    base = Path(sys.argv[1]) / 'tensorboard' if len(sys.argv) > 1 else TENSORBOARD_DIR
    log_dirs = sorted(glob.glob(str(base / 'PPO_*')))
    log_dir = log_dirs[-1] if log_dirs else None
    
    if not log_dir:
        print("No TensorBoard logs found.")
        return
        
    event_files = [os.path.join(log_dir, f) for f in os.listdir(log_dir) if 'events.out.tfevents' in f]
    
    if not event_files:
        print("No event files found.")
        return
        
    event_file = event_files[0]
    
    # Load events
    ea = EventAccumulator(event_file, size_guidance={'scalars': 0})
    ea.Reload()
    
    # 1. Plot Episode Length
    if 'rollout/ep_len_mean' in ea.Tags()['scalars']:
        events = ea.Scalars('rollout/ep_len_mean')
        steps = [e.step for e in events]
        vals = [e.value for e in events]
        
        plt.figure(figsize=(8, 5))
        sns.lineplot(x=steps, y=vals, color='purple', linewidth=2)
        plt.title('Episode Survival Length Over Time (No RLF)', fontsize=14)
        plt.xlabel('Training Timesteps', fontsize=12)
        plt.ylabel('Mean Episode Length (Steps)', fontsize=12)
        plt.tight_layout()
        plt.savefig('tb_ep_len.png', dpi=300)
        print("Saved tb_ep_len.png")
        
    # 2. Plot Entropy Loss
    if 'train/entropy_loss' in ea.Tags()['scalars']:
        events = ea.Scalars('train/entropy_loss')
        steps = [e.step for e in events]
        vals = [e.value for e in events]
        
        plt.figure(figsize=(8, 5))
        sns.lineplot(x=steps, y=vals, color='orange', linewidth=2)
        plt.title('Agent Entropy (Exploration Rate) Decay', fontsize=14)
        plt.xlabel('Training Timesteps', fontsize=12)
        plt.ylabel('Entropy Loss', fontsize=12)
        plt.tight_layout()
        plt.savefig('tb_entropy.png', dpi=300)
        print("Saved tb_entropy.png")
        
    # 3. Plot Value Loss
    if 'train/value_loss' in ea.Tags()['scalars']:
        events = ea.Scalars('train/value_loss')
        steps = [e.step for e in events]
        vals = [e.value for e in events]
        
        plt.figure(figsize=(8, 5))
        sns.lineplot(x=steps, y=vals, color='green', linewidth=2)
        plt.title('PPO Value Loss Convergence', fontsize=14)
        plt.xlabel('Training Timesteps', fontsize=12)
        plt.ylabel('Value Loss', fontsize=12)
        plt.tight_layout()
        plt.savefig('tb_loss.png', dpi=300)
        print("Saved tb_loss.png")

if __name__ == '__main__':
    extract_and_plot()
