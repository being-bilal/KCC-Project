# Kernel Cross Correlator

paper : https://arxiv.org/abs/1709.05936

## Kernel Trick

In support vector machine, when the inputs are not seperated in the lower dimensions, a function is used that raises the input to a higher dimension so that it can be separated by the hyperplane much more easily this process is known as the feature mapping. Then we take the dot product of the vectors in that higher dimension to determine the hyperplane that seperates the dataset. The process of calculating the dot product in higher dimension is computationally extensive so a method known as the kernel trick is used to determine the dot product of the vectors directly from the original data.

### Application to Cross-correlation

In ordinary cross-correlation, we calculate the dot product between a signal and shifted versions of a reference signal in their original feature space.  Therefore, ordinary cross-correlation can be written as:
$$ C(k)=x^Tz_k$$
where, $z$ is the reference signal that gets shifted and $x$ is the measured signal.

In kernel-based cross-correlation, the signals are conceptually mapped into a higher-dimensional feature space, where their dot products are calculated to capture nonlinear relationships between them. However, explicitly transforming the signals and computing their dot products in this higher-dimensional space can be computationally expensive.
To overcome this limitation, we use the kernel trick, which allows us to compute the dot products in the higher-dimensional feature space directly from the original signals, without explicitly performing the transformation.

The purpose of raising the original signals to the higher dimension is that higher-dimensional features are a mathematical means of designing different similarity functions. They are useful when those similarity functions capture or emphasize relationships relevant to the problem being solved. Higher dimensionality alone does not guarantee better results.

## Gaussian RBF Kernel

It is a kernel that is used to determine the similarity between two vectors on the basis of the euclidean distance between the vector, The Gaussian RBF (Radial Basis Function) kernel takes two inputs, calculates the distance between them, and converts that distance into a similarity score between 0 and 1. If two signals output the value close to one then they are similar to each other. For two signals $x$ and $z$, the  similarity score is determined using RBF kernel as :
$${K(x,z)=e^{-\frac{\|x-z\|^2}{2\sigma^2}}}$$
where, $σ$ Sigma is a parameter that controls how quickly similarity decreases as distance increases. This function is equivalent to a dot product in an infinite-dimensional feature space. Therefore it is used as the kernel in KCC to determine the dot product in higher.

In KCC, We calculate a similarity score for every shifted version of the reference signal. We combine these values into a vector, this vector is known as the kernel vector. example of the kernel vector :
$$ z(x)= [0.40, 0.74, 0.68, 0.05, 0.70, 0.37]$$
All the elements in this vector represent the similarity score between the measured and refrence signal with different shifts in this refrence signal. The highest similarity occurs at shift 1. owever, nearby shifts also have relatively high similarity values. We want a response where  value of element having highest similarity is clearly defined, this reponse is known as the ideal response. Ideal Response :
$$z(x) = [0, 1, 0, 0, 0, 0]$$

## Correlation Filter

A correlation filter is essentially a vector of mathematical weights, denoted by \(h\), which operates on the kernel vector. That converts the actual reponse given by the RBF kernel to the ideal response. The fundamental equation of KCC is:
$$\boxed{g=z(x)\star h}$$
here, the $h$ is the correlation filter and star is the Cross-correlation operation. The filter is designed to reshape the kernel vector, ideally strengthening the correct peak relative to unwanted responses.
We get the value of $h$ by training the algorithm, It learns the filter from a known reference signal. During training, we compare the refrence signal against shifted versions of itself to determine the value of h.
$$h=[h_0,h_1,h_2,\ldots,h_{n-1}]$$

### Training of Correlation Filter

The main objective of the KCC is to train the correlation filter that gives the desired response when we take the cross-correlation between the correlation filter and the kernal vector determined from the RGF kernel. To train the correlation filter we we compare the refrence signal against shifted versions of itself. we take determine the kernel vector for the refrence signal and shifted version of it and since we know desired response (as we know the shift in the signal) $g$ we can determine the value of $h$. Our objective is to find a filter that satisfies:
$$\boxed{z(x)\star h\approx g_d}$$
and we calculate $h$ by minimising the least squared error between the actual response and desired response, therefore the objective becomes:
$$min_h(\|z(x)\star h-g_d\|^2)$$
The authors introduce an additional term that penalizes excessively large filter weights.
$$min_h(\|z(x)\star h-g_d\|^2 +\lambda\|h\|^2)$$
where, the lambda is the regularisation term.

## Use of Fourier Transform in KCC

Fourier Transform is a mathematical tool that converts the signal from the time domain to the frequency domain. It helps in deconstructing the time varying complex signal into simpler sinusoidal waves of different frequency. The formula of Fourier Transform is given as :
$$
\boxed{X(f) = \int_{-\infty}^{\infty} x(t)e^{-j2\pi ft} \, dt}
$$

$$
e^{-j2\pi ft} = \cos(2\pi ft) - j\sin(2\pi ft)
$$

where, $f$ is the frequency of the complex wave and $x(t)$ is the original signal in the time domain. The inverse Fourier transform performs the opposite operation. It reconstructs the original signal from its frequency components.

The main reason the KCC authors use Fourier transforms is the cross-correlation theorem. It states that cross-correlation in the original domain is equivalent to element-wise multiplication involving a complex conjugate in the Fourier domain. It is useful in calculating the cross correlation between the kernel vector and the learned correlation filter. Since the direct cross correlation is mathematically extensive if the number of samples are large.

$$\[
C=x\star h
$$
Taking the Fourier transform:
$$
\boxed{
\widehat C=\widehat x\odot\widehat z^*
}
$$

Taking the inverse Fourier transform:
$$
\boxed{
C=\operatorname{IFFT}
\left[
\operatorname{FFT}(x)
\odot
\operatorname{FFT}(z)^*
\right]
}
$$

## Working of the Kernel Cross-Correlator (KCC)

In conventional cross-correlation, the similarity between a measured signal $x$ and a reference signal $z$ is determined by calculating the dot product between the measured signal and different shifted versions of the reference signal.

$$
C(k)=x^Tz_k
$$

where $z_k$ represents the reference signal shifted by $k$ samples.

KCC extends this concept by implicitly mapping the signals into a higher-dimensional feature space to incorporate nonlinear relationships between their features.

$$
x\rightarrow\phi(x)
$$

$$
z_k\rightarrow\phi(z_k)
$$

The dot product in the transformed feature space is expressed as:

$$
C_\phi(k)=\phi(x)^T\phi(z_k)
$$

Since explicitly transforming the signals and calculating their dot products in a higher-dimensional space can be computationally expensive, the **kernel trick** is employed.

$$
\kappa(x,z_k)=\phi(x)^T\phi(z_k)
$$

### Gaussian RBF Kernel

The Gaussian Radial Basis Function (RBF) kernel calculates the similarity between two signals based on their squared Euclidean distance.

$$
\boxed{
\kappa(x,z_k)=
\exp\left(-\frac{\|x-z_k\|^2}{2\sigma^2}\right)
}
$$

where $\sigma$ is the kernel bandwidth that controls sensitivity to differences between the signals.

The kernel values are calculated for every shifted version of the reference signal and combined to form the **kernel vector**.

$$
\kappa_z(x)=
\begin{bmatrix}
\kappa(x,z_0)\\
\kappa(x,z_1)\\
\vdots\\
\kappa(x,z_{n-1})
\end{bmatrix}
$$

## Fourier Transform for Kernel Vector Calculation

To improve computational efficiency, the squared Euclidean distance can be expressed as:

$$
\|x-z_k\|^2=
\|x\|^2+\|z\|^2-2x^Tz_k
$$

For circular shifts, $x^Tz_k$ represents ordinary cross-correlation. The Fast Fourier Transform (FFT) can be employed to calculate cross-correlation for all shifts simultaneously.

$$
C=\mathcal{F}^{-1}
\left[
\widehat{x}\odot\widehat{z}^{*}
\right]
$$

Consequently, the Gaussian kernel vector can be calculated efficiently as:

$$
\kappa_z(x)=
\exp\left(
-\frac{\|x\|^2+\|z\|^2-2C}{2\sigma^2}
\right)
$$

### Correlation Filter

After obtaining the kernel vector, a trained correlation filter $h$ is applied to generate a more distinct correlation response.

$$
g=\kappa_z(x)\star h
$$

During training, the reference signal is compared with shifted versions of itself, and a desired response $g_d$ is defined, typically as an impulse with a peak at zero shift.

$$
g_d=[1,0,0,\ldots,0]
$$

### Training the Correlation Filter

The optimal filter coefficients are determined using regularized least-squares optimization, which minimizes the difference between the predicted and desired responses while penalizing excessively large filter coefficients.

$$
\boxed{
\min_h
\left\|\kappa_z(z)\star h-g_d\right\|^2
+\lambda\|h\|^2
}
$$

where:

- $\star$ represents cross-correlation.
- $\lambda$ is the regularization parameter.
- $h$ represents the unknown correlation filter.
- $g_d$ represents the desired response.

Using the cross-correlation theorem, the problem is transformed into the Fourier domain, where cross-correlation becomes element-wise multiplication.

$$
\widehat{g}=
\widehat{\kappa_z(z)}
\odot\widehat{h}^{*}
$$

### Testing and Final KCC Response

Once the correlation filter has been trained, the measured signal is compared with the reference signal using the Gaussian RBF kernel to obtain a new kernel vector.

The kernel vector is transformed into the Fourier domain and multiplied element-wise with the previously trained correlation filter.

$$
\widehat{g}=
\widehat{\kappa_z(x)}
\odot\widehat{h}^{*}
$$

Finally, the inverse Fourier transform is applied to obtain the final KCC response.

$$
\boxed{
g=\mathcal{F}^{-1}
\left[
\widehat{\kappa_z(x)}
\odot\widehat{h}^{*}
\right]
}
$$

The resulting response can be analysed through its peak magnitude, peak location and shape to quantify the similarity and alignment between the measured and reference signals.

## Application to Ultrasonic Damage Detection

For ultrasonic damage detection in concrete, the correlation filter can be trained using the healthy reference signal and subsequently applied to damage-affected signals.

Changes in the resulting KCC response can then be used to develop damage measurements for crack detection and localization, subject to numerical and experimental validation.
