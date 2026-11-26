"""Manim entry point for all six scenes."""

from scenes.scene_01_hook import HookScene as HookSceneImplementation
from scenes.scene_02_surface import SurfaceScene as SurfaceSceneImplementation
from scenes.scene_03_partials import PartialDerivativesScene as PartialsImplementation
from scenes.scene_04_gradient import GradientRevealScene as GradientRevealImplementation
from scenes.scene_05_contours import ContourScene as ContourImplementation
from scenes.scene_06_conclusion import ConclusionScene as ConclusionImplementation

class HookScene(HookSceneImplementation):
    """CLI-visible wrapper for the independently maintained scene module."""


class SurfaceScene(SurfaceSceneImplementation):
    """CLI-visible wrapper for Scene 2."""


class PartialDerivativesScene(PartialsImplementation):
    """CLI-visible wrapper for Scene 3."""


class GradientRevealScene(GradientRevealImplementation):
    """CLI-visible wrapper for Scene 4."""


class ContourScene(ContourImplementation):
    """CLI-visible wrapper for Scene 5."""


class ConclusionScene(ConclusionImplementation):
    """CLI-visible wrapper for Scene 6."""


__all__ = [
    "HookScene", "SurfaceScene", "PartialDerivativesScene",
    "GradientRevealScene", "ContourScene", "ConclusionScene",
]

__all__ = ["HookScene"]
