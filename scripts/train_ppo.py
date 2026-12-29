"""Train PPO on the surrogate or on the live srsRAN testbed.

  python3 scripts/train_ppo.py --env surrogate --scenario corner4_var --steps 1000000 --n-envs 8 --run-name c4v_v1
  python3 scripts/train_ppo.py --env srsran --steps 20000 --init-from models/runs/sur_v6/final.zip --run-name s2r_v6

Each run gets its own folder models/runs/<run-name>/ (checkpoints, final.zip,
step CSV, tensorboard). Resuming continues the same run with --resume.
"""
import _bootstrap  # noqa: F401  (makes `handover` importable)
import argparse
import datetime
import glob
import json
import os
import re

from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import CheckpointCallback
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.monitor import Monitor

from handover import scenarios
from handover.paths import MODELS_DIR


def make_env(kind, log_file, scenario="legacy"):
    if kind == "surrogate":
        from handover.surrogate import SurrogateHandoverEnv
        return SurrogateHandoverEnv(scenarios.get(scenario), log_file=log_file)
    from handover.env import RLHandoverEnv
    return RLHandoverEnv(log_file=log_file)


def latest_checkpoint(run_dir):
    found = []
    for f in glob.glob(os.path.join(run_dir, "ppo_model_*_steps.zip")):
        m = re.search(r"ppo_model_(\d+)_steps\.zip$", f)
        if m:
            found.append((int(m.group(1)), f))
    return max(found)[1] if found else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--env", choices=["surrogate", "srsran"], default="surrogate")
    ap.add_argument("--scenario", choices=scenarios.NAMES, default="legacy")
    ap.add_argument("--steps", type=int, default=500_000, help="timesteps to train in this invocation")
    ap.add_argument("--run-name", default=None)
    ap.add_argument("--resume", action="store_true", help="continue from the newest checkpoint of --run-name")
    ap.add_argument("--init-from", default=None, help="start from these weights (e.g. surrogate -> srsran)")
    ap.add_argument("--n-envs", type=int, default=1, help="parallel envs (surrogate only)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--n-steps", type=int, default=2048, help="PPO rollout length per env")
    ap.add_argument("--ent-coef", type=float, default=0.01)
    args = ap.parse_args()

    if args.env == "srsran" and args.n_envs != 1:
        ap.error("the srsRAN testbed is a single physical system: --n-envs must be 1")
    if args.env == "srsran" and args.scenario != "legacy":
        ap.error("the live testbed only runs the 'legacy' 2-cell scenario")
    run_name = args.run_name or f"{args.env}_{args.scenario}_{datetime.datetime.now():%Y%m%d_%H%M}"
    run_dir = MODELS_DIR / "runs" / run_name
    os.makedirs(run_dir, exist_ok=True)
    with open(run_dir / "args.json", "a") as f:
        f.write(json.dumps(vars(args)) + "\n")

    if args.n_envs > 1:
        env = make_vec_env(lambda: make_env(args.env, None, args.scenario), n_envs=args.n_envs, seed=args.seed)
    else:
        env = Monitor(make_env(args.env, str(run_dir / "steps.csv"), args.scenario))

    ckpt = CheckpointCallback(save_freq=max(1, 20_000 // args.n_envs), save_path=str(run_dir), name_prefix="ppo_model")
    tb = str(run_dir / "tensorboard")
    if args.resume:
        path = latest_checkpoint(run_dir)
        if path is None:
            ap.error(f"--resume: no checkpoint in {run_dir}")
        print(f"Resuming {path}")
        model = PPO.load(path, env=env, device="cpu", tensorboard_log=tb)
    elif args.init_from:
        print(f"Initialising from {args.init_from}")
        model = PPO.load(args.init_from, env=env, device="cpu", tensorboard_log=tb)
    else:
        model = PPO("MlpPolicy", env, learning_rate=3e-4, n_steps=args.n_steps, batch_size=64, n_epochs=10,
                    gamma=0.99, gae_lambda=0.95, clip_range=0.2, ent_coef=args.ent_coef,
                    verbose=1, tensorboard_log=tb, device="cpu", seed=args.seed)

    # reset_num_timesteps only when starting a new run, so --steps always means
    # "this many more steps" and the checkpoint numbering stays continuous.
    model.learn(total_timesteps=args.steps, callback=[ckpt], progress_bar=False,
                reset_num_timesteps=not args.resume)
    model.save(str(run_dir / "final"))
    print(f"Saved {run_dir / 'final.zip'}")
    env.close()


if __name__ == "__main__":
    main()
