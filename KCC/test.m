clear;
clc;

addpath('/Users/mohammadbilal/Documents/Projects/KCC-Project');

load('synthetic_signals.mat');

% Train using the healthy reference
correlator = kcc_train(reference, lambda, sigma);

filter_fft = correlator.correlator_fft;

num_cases = size(tests, 2);
N = length(reference);

outputs = zeros(N, num_cases);
kernel_vectors = zeros(N, num_cases);

peaks = zeros(1, num_cases);
lags = zeros(1, num_cases);

for i = 1:num_cases

    t = tests(:, i);

    % Store kernel vector
    kernel_vectors(:, i) = gaussian_kernel( ...
        fft(t), correlator.sample_fft, sigma);

    % Calculate KCC response
    [response, output] = kcc(t, correlator);

    outputs(:, i) = output;
    peaks(i) = response;

    % Convert MATLAB indexing to zero-based lag
    [~, index] = max(output);
    lags(i) = index - 1;

end

disp(peaks);
disp(lags);

save('matlab_results.mat', ...
    'kernel_vectors', ...
    'filter_fft', ...
    'outputs', ...
    'peaks', ...
    'lags', '-v7');