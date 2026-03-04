# Copyright (c) 2026, Harbin Institute of Technology, Weihai.
# All rights reserved.
# SPDX-License-Identifier: BSD-3-Clause

from mjlab.tasks.registry import register_mjlab_task
from mjlab.tasks.velocity.rl import VelocityOnPolicyRunner

from go1_walk.env_cfgs import make_walk_flat_cfg
from go1_walk.rl_cfg import go1_ppo_runner_cfg

register_mjlab_task(
  task_id="Mjlab-Walk-Flat-Go1",
  env_cfg=make_walk_flat_cfg(),
  play_env_cfg=make_walk_flat_cfg(),
  rl_cfg=go1_ppo_runner_cfg(),
  runner_cls=VelocityOnPolicyRunner,
)