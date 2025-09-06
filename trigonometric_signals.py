import numpy as np
import matplotlib.pyplot as plt

def sine_wave(A, f, phi, t):
    y = A * np.sin(2 * np.pi * f * t + phi)
    print("Sine wave values: \n", y)
    return y

def cosine_wave(A, f, phi, t):
    y = A * np.cos(2 * np.pi * f * t + phi)
    print("Cosine wave values: \n", y)
    return y

def exponential_signal(A, a, t):
    y = A * np.exp(a * t)
    print("Exponential signal values: \n", y)
    return y

if __name__ == "__main__":
   
    S = sine_wave(1, 2, 5, 1)
    C = cosine_wave(1, 2, 5, 2)
    E = exponential_signal(1, -1, 5)

    plt.plot( S, label="Sine")
    plt.plot( C, label="Cosine")
    plt.plot( E, label="Exponential")
    plt.legend(); plt.grid(); plt.show()
    
    plt.show() 