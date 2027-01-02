import numpy as np
from config import *

def gaussian_kernel(x, y, sigma):
    """
    Calculate the Gaussian kernel vector.
    x, y : input signals
    sigma : kernel bandwidth.
    """

    xf = np.fft.fft(x)
    yf = np.fft.fft(y)
    N = xf.size
    xx = np.vdot(xf, xf).real / N
    yy = np.vdot(yf, yf).real / N

    # Gaussian RBF kernel calculation using the Fourier transform
    xy = np.fft.ifft(xf * np.conj(yf)).real
    exponent = -(xx + yy - 2 * xy) / (N * sigma**2)
    kf = np.exp(exponent)

    return kf

if __name__ == "__main__":
    x = np.array([0, 1, 2, 0])
    y = np.array([1, 2, 0, 0])
    kf = gaussian_kernel(x, y, sigma=SIGMA)
    print(kf)