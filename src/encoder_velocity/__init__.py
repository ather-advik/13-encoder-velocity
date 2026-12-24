from __future__ import annotations

import math
def solve(delta_counts, counts_per_rev, dt_s):
    if counts_per_rev<=0 or dt_s<=0: raise ValueError("counts and dt must be positive")
    return 2*math.pi*delta_counts/(counts_per_rev*dt_s)
