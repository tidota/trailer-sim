#!/usr/bin/python

import numpy as np

def delta_theta(omega, v, l, theta, t):
    return v/l * np.sin(omega * t - theta)

def rk4(omega, v, l, theta, t, delta_t):
    k_1 = delta_theta(omega, v, l, theta, t)
    k_2 = delta_theta(omega, v, l, theta + k_1 * delta_t / 2, t + delta_t / 2)
    k_3 = delta_theta(omega, v, l, theta + k_2 * delta_t / 2, t + delta_t / 2)
    k_4 = delta_theta(omega, v, l, theta + k_3 * delta_t, t + delta_t)
    return (k_1 + 2 * k_2 + 2 * k_3 + k_4) / 6

def print_angle(t, theta, vehicle):
    print(f"{t:3.2f} sec: absolute = {theta / np.pi * 180.0:.2f} deg, "
          f"relative = {(theta - vehicle) / np.pi * 180.0:.2f} deg")

def sim():
    theta_0 = 30.0 / 180.0 * np.pi  # 30 deg

    delta_t = 0.01  # seconds
    omega = 10.0 / 180.0 * np.pi  # 5 deg/s
    v = 3.0  # m/s
    l = 4.0  # m

    theta = theta_0
    print_angle(0, theta, 0)
    for i in range(1000):
        t = delta_t * i
        theta += rk4(omega, v, l, theta, t, delta_t) * delta_t
        print_angle(t, theta, omega * t)
    
    R = v / omega
    print(f"R = {R} m")
    theta_stable = np.pi / 2 - np.arccos(l/R)
    print(f"theta_stable = {theta_stable / np.pi * 180.0} deg")

if __name__ == '__main__':
    sim()
