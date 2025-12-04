# -*- coding: utf-8 -*-
"""
Created on Fri Nov  7 10:17:31 2025

@author: rozbe
"""
import math

def horizon_km(h_metres):
    # How far away is the horizon given your current altitude?
    # (Line of sight distance)
    R = 6378 #km
    h = h_metres*1e-3 #km
    return math.sqrt((R+h)**2-R**2) 

def distance_km(h_metres, delta_milliradians):
    # How far away is an object at a given declination from the horizon?
    # (Line of sight distance)
    R = 6378 #km
    h = h_metres*1e-3 #km
    delta = delta_milliradians*1e-3 #radians
    # eta, angle to horizon
    eta = math.asin(R/(R+h))
    # theta, angle to object
    theta = eta - delta
    
    # phi, angle at object
    # sin(phi)/(R+h) = sin(theta)/R
    # AMBIGUOUS CASE, two triangles satisfy this relationship
    # thus we use pi - asin(.)... rather than asin(.)...
    phi = math.pi - math.asin((R+h)/R*math.sin(theta))
    
    # psi, angle at origin
    psi = math.pi - theta - phi
    
    # L/sin(psi) = R/sin(theta)
    L = math.sin(psi)/math.sin(theta)*R
    
    return L

def inv_distance_mrad(h_metres, distance_km):
    """
    Inverse of distance_km
    
    Given a known distance to an object down from the horizon,
    What is the angle of declination between the horizon
    And that object?
    
    This helps us learn how accurate our measuring devices need to be.
    """
    R = 6378 #km
    h = h_metres*1e-3 #km
    D = distance_km #km
    eta = math.asin(R/(R+h))
    theta = math.acos((D**2 + (R+h)**2 - R**2) / (2*D*(R+h)))
    delta = eta-theta
    delta *= 1e3 # milliradians
    return delta
    
def coastline_km(distance_to_coastline_km,
                 height_m,
                 delta_milliradians):
    # How far away is an object at a given declination from some other object
    # at known distance (e.g. a coastline)?
    # (Distance on a flat surface)
    D = distance_to_coastline_km #km
    h = height_m*1e-3 #km
    delta = delta_milliradians*1e-3
    
    return h*math.tan(math.atan(D/h)-delta)

def main():
    angles = list(i*0.5 for i in range(1, 21))
    altitudes = list(i*10 for i in range(1,11))
    altitudes.insert(0, 1.6)
    
    results = []
    row = []
    for h in altitudes:
        row.append(round(horizon_km(h),2))
    results.append(row)
    for a in angles:
        row = []
        for h in altitudes:
            row.append(round(distance_km(h, a),2))
        results.append(row)
    
    print(altitudes)
    print()
    angles_for_print = angles[:]
    angles_for_print.insert(0, 0)
    for i, row in enumerate(results):
        print(angles_for_print[i], row)
        print()
    print(altitudes)
    
if __name__ == "__main__":
    main()
