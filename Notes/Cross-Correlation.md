# Notes For Cross-Correlation

* Signal = Signal is the measurable quantity that changes with time, such as the sound, electromagnetic signal or even heartbeat. There are broadly two types of signals : Analog signal and the digital signal signal. Analog signal has a continues values over time and form smooth curves as a result where as the digital signal only have certain discrete values.
* Pulse = A pulse is a short burst of signal that starts and stops quickly.
* Sample = Measuring the value of the signal at a particular instant is known as the sample where as the number of samples collected per second is known as the samplying rate.
* Time series data = It is any set of values recorded at successive points in time, arranged in time order. Each value has a timestamp.
* Example of a signal = x(t) = sin(2π·5t) + 0.5 sin(2π·12t) + noise, This signal has a 5 Hz component, a weaker 12 Hz component, and random noise. The tool that finds these parts is the Fourier transform, which we'll cover later.  
* Complex Signal = A complex signal is a signal whose value at each moment is a complex number, meaning it has a real part and an imaginary part.

## Correlation

Correlation measures how similar two signals are, and how far one must be shifted to best match the other. It is used to determine the similarity between the signals by converting the signals (for eg : s1 and s2 )into a time series data then s1 = {-1, 1}, s2 = {0, -1, 1, 0} ans then comparing two lists at one position, multiply the matching values and add the results. For this we consider the lag between the signals which is defined as how late one signal is compared with another. We have the pulse s = {1, −1}. We also have a recording r = {0, 0, 1, −1, 0}. The pulse is inside the recording, but we don't know where. It could start at the beginning, in the middle, or near the end. So we try the pulse at every possible starting position, one at a time, and check how well it fits each time. The position that fits best tells us where the pulse is :

$$R[m] = Σ r[n] · s[n − m]$$  -> For Discrete signal

$$ R(τ) = ∫ r(t) · s(t − τ) dt $$  -> For continuous signal

Where, r(t) is the received signal at time t. s(t − τ) is the pulse, shifted to start at time τ. At time t, the pulse shows the value it had τ seconds earlier.

* If the correlation have a large positive value then the signals have high similarity between the signals.
* If the correlation have a negative value then two signals match in shape, but one is flipped upside down.
* if the correlation have a small value (near zero) then the signals are not similar to each other.

## Types of Correlation

* Auto-Correlation : It is the type of correlation that compares the signal with the time shifted copy of itself to determine the delay between the copies and to remove the unnecessary noise from the signal. It is used in DVL to determine the doppler shift in the signal.
  * $$ R(τ) = ∫ x(t) · x(t − τ) dt $$ where, $τ$ is the delay
  
* Cross-Correlation : It is the type of correlation that compares the similarity between two signals of different origins at every possible time shift. it is used to measure time delay between the signals and to identy the peak match between the signals. Therefore, cross-correlation give two values : time lag (time difference between the peaks of two signals), and the similarity between the peaks.
  * $$ R(τ) = ∫ r(t) · s(t − τ) dt $$
  * In cross-correlation the order of the signals matter (one of them is taken as the refrence with which other is compared)
  * $$ X12(τ) ≠ X21(τ) $$

## Coda Wave Interferometry

When the UPV concrete testing, the transmitter transmit the ultrasonic wave that is recieved by the reciever at the other end, Concrete contains aggregates, pores and other irregularities. As the wave travels through concrete, it scatters in different directions. The portion of the wave thaat doesnt get scattered at all reaches the fastest to the receiver and is known as the direct wave while the later portion of the wave reaches the receiver much later due to internal scaterring of the wave, this is called the coda wave. The direct wave remain the same for both the healthy and cracked concrete but the coda wave changes as the scattering changing due to the formation of the internal cracks. Therefore the coda waves are selected for the cross correlation rather than the direct wave. We determine the cross-correlation between the coda wave of the healthy concrete and the cracked concrete and then determine the de-correlation, given as :
$$DC=1-CC$$

## Crack Localisation

Coda wave interferometry is used in the paper to determine the location of the crack in a 2D concrete slab, To localise the crack use multiple pairs of transmitter and receiver that calculate the cross correlation at those different locations. The concrete slab is divided into matrix of smaller regions and then we arrange transmitter–receiver pairs. The concrete slab is divided into what is called a senstivity matrix, A crack appearing in one region might substantially change the signal recorded by a particular receiver, while a crack in another region might have very little effect. This relationship is called sensitivity. The sensitivity matrix stores this information for every measurement and every possible damage location.