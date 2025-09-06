import numpy as np

def unit_step(a):
    """Unit step signal"""
    a = np.asarray(a)
    return np.where(a >= 0, 1, 0)

def unit_impulse(a, a0=0):
    """Unit impulse signal"""
    a = np.asarray(a)
    return np.where(a == a0, 1, 0)

def ramp(a):
    """Ramp signal"""
    a = np.asarray(a)
    return np.where(a >= 0, a, 0)