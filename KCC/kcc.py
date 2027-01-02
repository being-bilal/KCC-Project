import numpy as np
from gaussian_kernel import gaussian_kernel


def kcc(test, correlator):

    test = np.asarray(test).squeeze()
    if test.ndim != 1 or test.shape != correlator["sample_fft"].shape:
        raise ValueError("Test and reference must be equal-length single-channel signals")

    # Taking the FFT of the test signal and the correlator's sample
    test_fft = np.fft.fft(test, axis=0)
    kernel_fft = np.fft.fft(
        gaussian_kernel(
            test_fft,
            correlator["sample_fft"],
            correlator["sigma"]
        ),
        axis=0
    )
    # Compute the output by multiplying the correlator's FFT with the kernel FFT and taking the inverse FFT
    output = np.abs(
        np.fft.ifft(
            correlator["correlator_fft"]
            * kernel_fft,
            axis=0
        )
    )
    response = np.max(output)
    return response, output
