"""Named scenarios: a 2x2 design that separates the two candidate sources of
adaptation headroom, cell geometry and speed variation.

                   constant speed     variable speed
 2 cells, straight  legacy             straight2_var
 4 cells, L-route   corner4_const      corner4_var

`legacy` is the live-testbed scenario and the negative control (headroom
~0.2 %, Deney 10). Only `legacy` can run on the 2-eNB testbed today.
"""
from dataclasses import replace

from .config import ChannelConfig, MotionConfig, ScenarioConfig

# Four sites on a 500 m square grid. The road runs 60 m off the site rows and
# turns next to site 1, so the UE crosses 0->1 near x=250 and 1->2 near
# y=250 while site 3 only interferes.
_CORNER4 = ChannelConfig(
    sites=((0.0, 0.0), (500.0, 0.0), (500.0, 500.0), (0.0, 500.0)),
    route=((20.0, 60.0), (440.0, 60.0), (440.0, 520.0)),
)
_VARIABLE = MotionConfig(kind="variable", speed_min_mps=0.0, speed_max_mps=33.0)


def get(name: str) -> ScenarioConfig:
    if name == "legacy":
        return ScenarioConfig()
    if name == "straight2_var":
        return ScenarioConfig(motion=_VARIABLE)
    if name == "corner4_const":
        return ScenarioConfig(channel=replace(_CORNER4))
    if name == "corner4_var":
        return ScenarioConfig(channel=replace(_CORNER4), motion=_VARIABLE)
    raise KeyError(f"unknown scenario {name!r}; choose from {NAMES}")


NAMES = ("legacy", "straight2_var", "corner4_const", "corner4_var")
