 # Feedrate reproducibility — Geometry stage
I extended the previous A–I path to the complete A–R toolpath shown in Figure 7(a). The remaining coordinates were calculated using the radius and angular divisions of the semicircle.I also updated the corner rounding distance using the change in direction and the contour tolerance of 0.02 mm, instead of directly using the tolerance as the rounding distance.
The five control points are calculated for each interior corner. 
I used the five control points calculated in the previous step to create a cubic B-spline for each corner. I then evaluated these curves at different parameter values to obtain the rounded corners.
