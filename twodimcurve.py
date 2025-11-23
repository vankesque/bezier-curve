#Visualization of a bezier curve with any ammount of points.  

import numpy as np
import matplotlib.pyplot as plt
from math import comb



#hardcoded control points (P0, P1, P2)
P = np.array([[0.0, 0.0],[-4, -3],[4,-5], [4.0, 0.0]])

#number of points
bezpower = P.shape[0]

#P ist the points matrix and B must be the bernstein basis in vector form
#calculate bernstein vector for t and bezpower
def bernsteinbasis(t):
    tvector = np.array([t**i for i in range(bezpower)])
    oneminust_vector = np.array([(1-t)**(bezpower-i-1) for i in range(bezpower)]) 
    scalar = np.array([comb(bezpower-1,i)*tvector[i]*oneminust_vector[i] for i in range(bezpower)])
    return scalar

#compute curve
tsteps = np.linspace(0, 1, 50)
curve = np.array([
    bernsteinbasis(t) @ P
    for t in tsteps
])

#plot
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(P[:,0], P[:,1], linestyle='--', marker='o')
ax.plot(curve[:,0], curve[:,1], linewidth=2)

ax.set_aspect('equal', adjustable='box')
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_title('Bézier Curve')
ax.grid(True)
ax.legend()

plt.show()
