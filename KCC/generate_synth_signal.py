import numpy as np
import matplotlib.pyplot as plt
from scipy.io import savemat
from config import *

# Signal parameters
fs = 2_000_000       # Sampling frequency: 2 MHz
N = 2048             # Number of samples
f0 = 100_000         # Central frequency: 100 kHz

t = np.arange(N) / fs

# Reproducible noise
rng = np.random.default_rng(42)


def pulse(center, width):
    tau = t - center

    envelope = np.exp(-0.5 * (tau / width)**2)
    sinusoid = np.sin(2 * np.pi * f0 * tau)

    return envelope * sinusoid


# Generate healthy reference signal
reference = (
    pulse(100e-6, 15e-6)
    + 0.35 * pulse(240e-6, 22e-6)
    - 0.22 * pulse(420e-6, 28e-6)
)

# Scale reference amplitude
reference /= np.max(np.abs(reference))


# Generate controlled test cases
identical = reference.copy()

shifted = np.roll(reference, 40)

attenuated = 0.6 * reference

noisy = reference + 0.03 * rng.standard_normal(N)

distorted = reference + 0.10 * pulse(
    390e-6, 18e-6
)


tests = np.column_stack([
    identical,
    shifted,
    attenuated,
    noisy,
    distorted
])

names = [
    "Identical",
    "Shifted",
    "Attenuated",
    "Noisy",
    "Distorted"
]


# Save identical inputs for MATLAB and Python
savemat("synthetic_signals.mat", {
    "reference": reference[:, None],
    "tests": tests,
    "time": t[:, None],
    "fs": fs,
    "sigma": SIGMA,
    "lambda": LAMBDA
})


# Plot the signals
fig, axes = plt.subplots(5, 1, figsize=(12, 10))

for i, ax in enumerate(axes):
    ax.plot(t * 1e6, reference,
            label="Reference", alpha=0.7)

    ax.plot(t * 1e6, tests[:, i],
            label=names[i], alpha=0.7)

    ax.set_title(names[i])
    ax.set_ylabel("Amplitude")
    ax.grid(True)
    ax.legend()

axes[-1].set_xlabel("Time (µs)")

plt.tight_layout()
plt.show()