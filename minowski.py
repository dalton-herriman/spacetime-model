from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

import numpy as np
import sqlite3
import matplotlib.pyplot as plt



@dataclass(frozen=True)
class Event:
    """An event in flat (special-relativistic) spacetime."""

    t: float
    x: float
    y: float
    z: float

    def __sub__(self, other: "Event") -> "Event":
        """4-vector difference Δ = self - other."""
        return Event(
            self.t - other.t, self.x - other.x, self.y - other.y, self.z - other.z
        )

# --- helper functions --- #
def minkowski_interval2(a: Event, b: Event) -> float:
    """s^2 = Δt^2 - Δx^2 - Δy^2 - Δz^2"""
    dt = a.t - b.t
    dx = a.x - b.x
    dy = a.y - b.y
    dz = a.z - b.z
    return dt * dt - (dx * dx + dy * dy + dz * dz)


