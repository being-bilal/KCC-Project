from gaussian_kernel import gaussian_kernel
import numpy as np

def train_correlation_filter(sample, lambda_=0.1, sigma=0.3):

    x = np.asarray(sample).squeeze() # Reference signal
    if x.ndim != 1 or x.size == 0:
        raise ValueError("Expected a single-channel reference signal")
    y = np.ones(x.size) # Desired output signal

    x = np.fft.fft(x, axis=0)
    kernel_fft = np.fft.fft(gaussian_kernel(x,x,sigma),axis=0)

    correlator_fft = (y / (kernel_fft + lambda_))

    return {
        "sigma": sigma,
        "sample_fft": x,
        "correlator_fft": correlator_fft
    }
