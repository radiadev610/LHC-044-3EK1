import numpy as np
from unitary_signals import unit_step, unit_impulse

a = np.arange(-3, 4)
print("a =", a)
print("unit_stepa(a) =", unit_step(a))
print("unit_impulse(a) =", unit_impulse(a))
from unitary_signals import ramp
print("ramp(a) =", ramp(a))