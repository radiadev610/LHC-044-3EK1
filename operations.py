import numpy as np

def time_shift(signal, k):
    shifted = np.roll(signal, k)
    print("Shifted by", k, ":", shifted)
    return shifted

def time_scale(signal, k):
    n = np.arange(len(signal))
    scaled = signal[(n // k).clip(0, len(signal)-1)]
    print("Time scaled by", k, ":", scaled)
    return scaled

def signal_addition(signal1, signal2):
    added = signal1 + signal2
    print("Added:", added)
    return added

def signal_multiplication(signal1, signal2):
    multiplied = signal1 * signal2
    print("Multiplied:", multiplied)
    return multiplied

a = np.array([1,2,3,4,5])
b = np.array([5,4,3,2,1])

time_shift(a, 2)
time_scale(a, 2)
signal_addition(a, b)
signal_multiplication(a, b)

import numpy as np

def time_shift(signal, k):
    shifted = np.roll(signal, k)
    print("Shifted by", k, ":", shifted)
    return shifted

def time_scale(signal, k):
    n = np.arange(len(signal))
    scaled = signal[(n // k).clip(0, len(signal)-1)]
    print("Time scaled by", k, ":", scaled)
    return scaled

def signal_addition(signal1, signal2):
    added = signal1 + signal2
    print("Added:", added)
    return added

def signal_multiplication(signal1, signal2):
    multiplied = signal1 * signal2
    print("Multiplied:", multiplied)
    return multiplied

a = np.array([1,2,3,4,5])
b = np.array([5,4,3,2,1])

time_shift(a, 2)
time_scale(a, 2)
signal_addition(a, b)
signal_multiplication(a, b)