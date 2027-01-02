import numpy as np
from config import *

def gaussian_kernel(xf, yf, sigma):
    """
    Calculate the Gaussian kernel vector.
    xf, yf : Fourier-transformed input signals
    sigma : kernel bandwidth.
    """

    xf = np.asarray(xf).squeeze()
    yf = np.asarray(yf).squeeze()
    if xf.ndim != 1 or yf.ndim != 1 or xf.shape != yf.shape:
        raise ValueError("Expected equal-length single-channel Fourier vectors")
    N = xf.size
    xx = np.vdot(xf, xf).real / N
    yy = np.vdot(yf, yf).real / N

    # Gaussian RBF kernel calculation using the Fourier transform
    xy = np.fft.ifft(xf * np.conj(yf)).real
    exponent = -(xx + yy - 2 * xy) / (N * sigma**2)
    kf = np.exp(exponent)

    return kf
