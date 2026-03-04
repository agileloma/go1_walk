# mjlab example: go1_walk

Learn how to integrate a custom robot into an existing mjlab task. This tutorial 
demonstrates the process by training a Unitree GO1 quadruped to master locomotion 
on a flat plane.

## How it works

### 1. Depend on mjlab

In `pyproject.toml`, depend on `mjlab` and declare an entry point so mjlab
auto-discovers your tasks on import:

```
[build-system]
requires = ["uv_build>=0.8.18,<0.9.0"]
build-backend = "uv_build"

[project]
dependencies = ["mjlab>=1.1.0"]

[project.entry-points."mjlab.tasks"]
go1_walk = "go1_walk"
```

The `[build-system]` table is required. Without a build backend, the package
won't be installed into the environment and the entry point won't be registered.

## Usage

```
# Sanity check: watch your robot stand and fall under zero actions
uv run play Mjlab-Walk-Flat-Go1 --agent zero

# Train
uv run train Mjlab-Walk-Flat-Go1 --env.scene.num-envs 4096 --agent.max-iterations 2000

# Play the trained checkpoint
uv run play Mjlab-Walk-Flat-Go1 --checkpoint-file <logs-run-path>
uv run play Mjlab-Walk-Flat-Go1 --wandb-run-path <wandb-run-path>