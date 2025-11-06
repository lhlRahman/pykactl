"""
 * Author: Ulf Lundstrom with inspiration from tinyKACTL
 * Date: 2009-04-14
 * License: CC0
 * Source:
 * Description: Class to handle points in 3D space.
 * 	T can be e.g. double or long long.
 * Usage:
 * Status: tested, except for phi and theta
"""

from math import sqrt, atan2, sin, cos

class Point3D:
    def __init__(self, x=0, y=0, z=0):
        self.x = x
        self.y = y
        self.z = z
    
    def __lt__(self, p):
        return (self.x, self.y, self.z) < (p.x, p.y, p.z)
    
    def __eq__(self, p):
        return (self.x, self.y, self.z) == (p.x, p.y, p.z)
    
    def __add__(self, p):
        return Point3D(self.x + p.x, self.y + p.y, self.z + p.z)
    
    def __sub__(self, p):
        return Point3D(self.x - p.x, self.y - p.y, self.z - p.z)
    
    def __mul__(self, d):
        return Point3D(self.x * d, self.y * d, self.z * d)
    
    def __truediv__(self, d):
        return Point3D(self.x / d, self.y / d, self.z / d)
    
    def dot(self, p):
        return self.x * p.x + self.y * p.y + self.z * p.z
    
    def cross(self, p):
        return Point3D(self.y * p.z - self.z * p.y,
                      self.z * p.x - self.x * p.z,
                      self.x * p.y - self.y * p.x)
    
    def dist2(self):
        return self.x * self.x + self.y * self.y + self.z * self.z
    
    def dist(self):
        return sqrt(self.dist2())
    
    def phi(self):  # Azimuthal angle (longitude) to x-axis in interval [-pi, pi]
        return atan2(self.y, self.x)
    
    def theta(self):  # Zenith angle (latitude) to the z-axis in interval [0, pi]
        return atan2(sqrt(self.x * self.x + self.y * self.y), self.z)
    
    def unit(self):  # makes dist()=1
        return self / self.dist()
    
    def normal(self, p):  # returns unit vector normal to self and p
        return self.cross(p).unit()
    
    def rotate(self, angle, axis):  # returns point rotated 'angle' radians ccw around axis
        s = sin(angle)
        c = cos(angle)
        u = axis.unit()
        return u * self.dot(u) * (1 - c) + self * c - self.cross(u) * s

