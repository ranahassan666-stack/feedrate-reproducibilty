# -*- coding: utf-8 -*-
"""
Created on Sun Dec 12 19:16:32 2026

@author: lenovo
"""

import numpy as np
from scipy.interpolate import BSpline
eps = 0.02

# 1. COMPLETE TOOLPATH A–R
P = np.array([[0, 0], [3, 0], [3, -3], [-3, -3],
              [-3, 3], [6, 3], [6, -6], [-6, -6], [-6, 6]], float)
theta = np.deg2rad([150, 120, 90, 75, 60, 45, 30, 15, 0])
P = np.vstack([P, np.column_stack([6 * np.cos(theta),
                                  6 + 6 * np.sin(theta)])])
# 2. CORNER SMOOTHING
control_points = []
for i in range(1, len(P) - 1):
    B = P[i]
    # Incoming and outgoing unit vectors
    a = B - P[i - 1]
    a /= np.linalg.norm(a)
    b = P[i + 1] - B
    b /= np.linalg.norm(b)
# Rounding distance based on contour tolerance
    d = min(eps / (np.linalg.norm(b - a) / 6),
        0.49 * min(np.linalg.norm(B - P[i - 1]),
                       np.linalg.norm(P[i + 1] - B)))
    # Five control points for the cubic B-spline
    control_points.append(
        [B - d*a, B - 2*d*a/3, B,
         B + 2*d*b/3, B + d*b])
  
  # 3. B-SPLINE CONSTRUCTION
knots = [0, 0, 0, 0, 0.5, 1, 1, 1, 1]
u = np.linspace(0, 1, 201)[:-1]
curves = [BSpline(knots, cp, 3) for cp in control_points]
bends = [curve(u) for curve in curves]

