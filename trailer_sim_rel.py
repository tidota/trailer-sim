#!/usr/bin/python

import numpy as np

# This version directly calculates the relative angle with respect to the velocity vector.
# d theta_rel / d t = - v/l * sin(theta_rel) - omega
def delta_theta_rel(omega, v, l, theta, t):
    return -v/l * np.sin(theta) - omega

# Runge-Kutta method to calculate delta theta, given delta_t
def rk4(omega, v, l, theta, t, delta_t):
    k_1 = delta_theta_rel(omega, v, l, theta, t)
    k_2 = delta_theta_rel(omega, v, l, theta + k_1 * delta_t / 2, t + delta_t / 2)
    k_3 = delta_theta_rel(omega, v, l, theta + k_2 * delta_t / 2, t + delta_t / 2)
    k_4 = delta_theta_rel(omega, v, l, theta + k_3 * delta_t, t + delta_t)
    return (k_1 + 2 * k_2 + 2 * k_3 + k_4) / 6

def print_angle_rel(t, theta):
    print(f"{t:3.2f} sec: directly calculated relative = {theta / np.pi * 180.0:.2f} deg")

def sim():
    # initial angle
    theta_0 = 30.0 / 180.0 * np.pi  # 30 deg

    # time interval
    delta_t = 0.01  # seconds
    # yaw rate
    omega = 10.0 / 180.0 * np.pi  # 5 deg/s
    # longitudial speed
    v = 3.0  # m/s
    # distance from the hitch point to the axis
    l = 4.0  # m

    theta_rel = theta_0
    print_angle_rel(0, theta_rel)
    for i in range(1000):
        t = delta_t * i
        theta_rel += rk4(omega, v, l, theta_rel, t, delta_t) * delta_t
        print_angle_rel(t, theta_rel) 
    
    # Rotation radius
    R = v / omega if omega != 0 else float('inf')
    print(f"R = {R} m")
    # For comparison, this calculates the converged angle directly
    theta_stable = np.pi / 2 - np.arccos(l/R)
    print(f"theta_stable = {theta_stable / np.pi * 180.0} deg")

if __name__ == '__main__':
    sim()
