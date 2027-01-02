import numpy as np
from scipy.io import loadmat
from gaussian_kernel import gaussian_kernel
from kcc import kcc
from kcc_train import train_correlation_filter as kcc_train


data = loadmat("synthetic_signals.mat")
matlab = loadmat("matlab_results.mat")
reference = data["reference"].flatten()
tests = data["tests"]
sigma = float(data["sigma"].item())
lambda_ = float(data["lambda"].item())


# Train Python correlation filter
correlator = kcc_train(reference, lambda_, sigma)
names = [
    "Identical",
    "Shifted",
    "Attenuated",
    "Noisy",
    "Distorted"
]


# Compare trained correlation filters
python_filter = correlator["correlator_fft"].squeeze()
matlab_filter = matlab["filter_fft"].squeeze()

assert python_filter.shape == matlab_filter.shape

filter_error = np.max(
    np.abs(python_filter - matlab_filter)
)

print("Filter error:", filter_error)

assert np.allclose(
    python_filter,
    matlab_filter,
    atol=1e-9,
    rtol=1e-7
), "Filter verification failed"

print("Correlation filter verification passed.")


# Compare all test signals
for i in range(tests.shape[1]):

    test = tests[:, i]

    # Calculate Python Gaussian kernel vector
    kernel = gaussian_kernel(
        np.fft.fft(test),
        correlator["sample_fft"],
        sigma
    ).squeeze()

    # Calculate Python KCC response
    peak, output = kcc(test, correlator)

    output = output.squeeze()
    python_lag = int(np.argmax(output))

    # Extract original MATLAB results
    matlab_kernel = matlab["kernel_vectors"][:, i]
    matlab_output = matlab["outputs"][:, i]
    matlab_peak = matlab["peaks"].flatten()[i]
    matlab_lag = int(matlab["lags"].flatten()[i])

    # Verify matching array shapes
    assert kernel.shape == matlab_kernel.shape
    assert output.shape == matlab_output.shape

    # Calculate errors
    kernel_error = np.max(
        np.abs(kernel - matlab_kernel)
    )

    response_error = np.max(
        np.abs(output - matlab_output)
    )

    peak_error = abs(peak - matlab_peak)

    # Display results
    print("\n" + "-" * 40)
    print("Test:", names[i])
    print("Python peak:", peak)
    print("MATLAB peak:", matlab_peak)
    print("Python lag:", python_lag)
    print("MATLAB lag:", matlab_lag)
    print("Kernel error:", kernel_error)
    print("Response error:", response_error)
    print("Peak error:", peak_error)

    # Verify kernel vectors
    assert np.allclose(
        kernel,
        matlab_kernel,
        atol=1e-9,
        rtol=1e-7
    ), f"Kernel verification failed: {names[i]}"

    # Verify correlation responses
    assert np.allclose(
        output,
        matlab_output,
        atol=1e-9,
        rtol=1e-7
    ), f"Response verification failed: {names[i]}"

    # Verify peak values
    assert np.isclose(
        peak,
        matlab_peak,
        atol=1e-9,
        rtol=1e-7
    ), f"Peak verification failed: {names[i]}"

    # Verify estimated lags
    assert python_lag == matlab_lag, \
        f"Lag verification failed: {names[i]}"

    print("Verification: PASSED")

