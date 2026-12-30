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





