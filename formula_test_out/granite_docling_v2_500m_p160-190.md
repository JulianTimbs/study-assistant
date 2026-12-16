## 3.5 Demodulation of the SSB-AM Signal

The message signal $m(t)$ , which is given in Problem CP-3.1, modulates the carrier $c(t)=\cos2\pi f_{c}t$ and produces the lower SSB signal $u(t)$ . The carrier frequency is $f_{c}=250\text{Hz}$ .

1. By selecting the sampling interval $t_{s}=0.0001$ , generate 1000 samples of the message signal $m(t)$ , its Hilbert transform $\hat{m}(t)$ , and the modulated LSSB signal $u(t)$ . Plot these three signals.
2. Demodulate the sampled LSSB signal $u(t)$ generated in Part 1 by using the demodulator shown in Figure CP-3.4. Perform the demodulation for $\phi=0$ , $\pi/8$ , $\pi/4$ , and $\pi/2$ , and plot the demodulated received message signal $m_{r}(t)$ . The characteristics of the lowpass filter to be designed are given in Part 2 of Problem CP-3.4.
3. Comment on the results obtained in Part 2.
4. Instead of using the time-domain filter in Part 2, suppose the filtering of the frequency components centered at $2f_{c}$ is performed in the frequency domain by using the DFT as described in Part 4 of Problem CP-3.4. Perform the filtering in the frequency domain and compare the demodulated signal with that obtained by time-domain filtering.

## 3.6 Demodulation of Conventional AM

The message signal $m(t)$ , which is given in Problem CP-3.1, modulates the carrier $c(t)=\cos2\pi f_{c}t$ to produce a conventional AM signal. The carrier frequency is $f_{c}=250\text{Hz}$ and the modulation index is $a=0.80$ .

1. By selecting the sampling interval $t_{s}=0.0001$ , generate 1000 samples of the message signal $m(t)$ and the modulated conventional AM signal $u(t)$ . Plot these two signals.
2. Demodulate the sampled conventional AM signal $u(t)$ generated in Part 1 by computing the envelope of $u(t)$ , i.e., by computing

$$e(t)=\sqrt{[1+am(t)]^{2}}=|1+am(t)|$$

and subtracting the DC value term to obtain the demodulated signal $m_{r}(t)$ . Plot the demodulated received-message signal $m_{r}(t)$ .

3. Comment on the results obtained in Part 2.

## Angle Modulation

<!-- image -->

Other

In Chapter 3, we considered amplitude modulation (AM) of the carrier as a means for transmitting the message signal. Amplitude-modulation methods are also called linear- modulation methods, although conventional AM is not linear in the strict sense.

Another class of modulation methods includes frequency modulation (FM) and phase modulation (PM), which are described in this chapter. In FM systems, the frequency of the carrier $f_{c}$ is changed by the message signal; in PM systems, the phase of the carrier is changed according to the variations in the message signal. Both FM and PM are nonlinear, and often they are jointly called angle-modulation methods. In the following sections, we will show that, angle modulation, due to its inherent nonlinearity, is more complex to implement and much more difficult to analyze. In many cases, only an approximate analysis can be done. Another property of angle modulation is its bandwidth-expansion property. The FM and PM systems generally expand the bandwidth such that the effective bandwidth of the modulated signal is usually many times the bandwidth of the message signal.¹ With a higher implementation complexity and a higher bandwidth occupancy, we would naturally question the usefulness of these systems. As our analysis in Chapter 6 will show, the major benefit of these systems is their high degree of noise immunity. In fact, these systems sacrifice bandwidth for high-noise immunity. That is the reason that FM systems are widely used in high-fidelity music broadcasting and point-to-point communication systems, where the transmitter power is quite limited. Another advantage of angle-modulated signals is their constant envelope, which is beneficial when the signal is amplified by nonlinear amplifiers.

## 4.1 REPRESENTATION OF FM AND PM SIGNALS

An angle-modulated signal generally can be written as

$$u(t)=A_{c}\cos(2\pi f_{c}t+\phi(t)),\tag{4.1.1}$$

¹Strictly speaking, the bandwidth of the modulated signal is infinite. That is why we talk about the effective bandwidth.

where $f_{c}$ denotes the carrier frequency and $\phi(t)$ denotes a time-varying phase. The instantaneous frequency of this signal is given by

$$f_{i}(t)=f_{c}+\frac{1}{2\pi}\frac{d}{dt}\phi(t).\tag{4.1.2}$$

If $m(t)$ is the message signal, then in a PM system, the phase is proportional to the message, i.e.,

$$\phi(t)=k_{p}m(t),\tag{4.1.3}$$

and in an FM system, the instantaneous frequency deviation from the carrier frequency is proportional to the message signal, i.e.,

$$f_{i}(t)-f_{c}=k_{f}m(t)=\frac{1}{2\pi}\frac{d}{dt}\phi(t),\tag{4.1.4}$$

where $k_{p}$ and $k_{f}$ are phase and frequency deviation constants. From the preceding relationships, we have

$$\phi(t)=\begin{cases}k_{p}m(t),&PM\\2\pi k_{f}\int_{-\infty}^{t}m(\tau)d\tau,&FM\end{cases}\tag{4.1.5}$$

The foregoing expression shows a close and interesting relationship between FM and PM systems. This close relationship allows us to analyze these systems in parallel and only emphasize their main differences. First, note that if we phase modulate the carrier with the integral of a message, it is equivalent to the frequency modulation of the carrier with the original message. On the other hand, this relation can be expressed as

$$\frac{d}{dt}\phi(t)=\begin{cases}k_{p}\frac{d}{dt}m(t),&PM\\2\pi k_{f}m(t),&FM\end{cases}\tag{4.1.6}$$

which shows that if we frequency modulate the carrier with the derivative of a message, the result is equivalent to the phase modulation of the carrier with the message itself. Figure 4.1 shows the above relation between FM and PM. Figure 4.2 illustrates a square-wave signal and its integral, a sawtooth signal, and their corresponding FM and PM signals.

The demodulation of an FM signal involves finding the instantaneous frequency of the modulated signal and then subtracting the carrier frequency from it. In the demodulation of PM, the demodulation process is done by finding the phase of the signal and then recovering $m(t)$ . The maximum phase deviation in a PM system is given by

$$\Delta\phi_{\max}=k_{p}\max[|m(t)|],\tag{4.1.7}$$

and the maximum frequency deviation in an FM system is given by

$$\Delta f_{\max}=k_{f}\max[|m(t)|].\tag{4.1.8}$$

FM modulator

<!-- image -->

Flow chart

PM modulator

<!-- image -->

Flow chart

Figure 4.1 A comparison of frequency and phase modulators.

<!-- image -->

Line chart

<!-- image -->

Bar chart

Figure 4.2 Frequency and phase modulations of square and sawtooth waves.

## Example 4.1.1

The message signal

$$m(t)=a\cos(2\pi f_{m}t)$$

is used to either frequency modulate or phase modulate the carrier $A_{c}\cos(2\pi f_{c}t)$ . Find the modulated signal in each case.

Solution In PM, we have

$$\phi(t)=k_{p}m(t)=k_{p}a\cos(2\pi f_{m}t),\tag{4.1.9}$$

and in FM, we have

$$\phi(t)=2\pi k_{f}\int_{-\infty}^{t}m(\tau)d\tau=\frac{k_{f}a}{f_{m}}\sin(2\pi f_{m}t).\tag{4.1.10}$$

Therefore, the modulated signals will be

$$u(t)=\begin{cases}A_{c}\cos(2\pi f_{c}t+k_{p}a\cos(2\pi f_{m}t)),&PM\\A_{c}\cos(2\pi f_{c}t+\frac{k_{f}a}{f_{m}}\sin(2\pi f_{n}t)),&FM\end{cases}\tag{4.1.11}$$

By defining

$$\beta_{p}=k_{p}a\tag{4.1.12}$$

and

$$\beta_{f}=\frac{k_{f}a}{f_{m}},\tag{4.1.13}$$

we have

$$u(t)=\begin{cases}A_{c}\cos(2\pi f_{c}t+\beta_{p}\cos(2\pi f_{m}t)),&PM\\A_{c}\cos(2\pi f_{c}t+\beta_{f}\sin(2\pi f_{m}t)),&FM\end{cases}\tag{4.1.14}$$

The parameters $\beta_{p}$ and $\beta_{f}$ are called the modulation indices of the PM and FM systems, respectively. ■

We can extend the definition of the modulation index for a general nonsinusoidal signal $m(t)$ as

$$\beta_{p}=k_{p}\max(|m(t)|];\tag{4.1.15}$$

$$\beta_{f}=\frac{k_{f}\max(|m(t)|]}{W},\tag{4.1.16}$$

where $W$ denotes the bandwidth of the message signal $m(t)$ . In terms of the maximum phase and frequency deviation $\Delta\phi_{\max}$ and $\Delta f_{\max}$ , we have

$$\beta_{p}=\Delta\phi_{\max};\tag{4.1.17}$$

$$\beta_{f}=\frac{\Delta f_{\max}}{W}.\tag{4.1.18}$$

Narrowband Angle Modulation 2. Consider an angle-modulation system in which the deviation constants $k_{p}$ and $k_{f}$ and the message signal $m(t)$ are such that for all $t$ , we have $\phi(t)\ll1$ . Then we can use a simple approximation to expand $u(t)$ in Equation (4.1.1) as

$$\begin{aligned}u(t)&=A_{c}\cos2\pi f_{c}t\cos\phi(t)-A_{c}\sin2\pi f_{c}t\sin\phi(t)\\&\approx A_{c}\cos2\pi f_{c}t-A_{c}\phi(t)\sin2\pi f_{c}t,\end{aligned}\tag{4.1.19}$$

where we have used the approximations $\cos\phi(t)\approx1$ and $\sin\phi(t)\approx\phi(t)$ for $\phi(t)\ll1$ . Equation (4.1.19) shows that in this case, the modulated signal is very similar to a conventional AM signal given in Equation (3.2.5). The only difference is that the message signal $m(t)$ is modulated on a sine carrier rather than a cosine carrier. The bandwidth of this signal is similar to the bandwidth of a conventional AM signal, which is twice the bandwidth of the message signal. Of course, this bandwidth is only an approximation of the real bandwidth of the FM signal. Phasor diagrams for this signal and the comparable conventional AM signal are given in Figure 4.3. Compared to conventional AM, the narrowband angle-modulation scheme has far less amplitude variations. Of course, the angle-modulation system has constant amplitude and, hence, there should be no amplitude variations in the phasor-diagram representation of the system. These slight variations are due to the first-order approximation that we have used for the expansions of $\sin(\phi(t))$ and $\cos(\phi(t))$ . As we will see later, the narrowband angle-modulation method does not provide better noise immunity than a conventional AM system. Therefore, narrowband angle modulation is seldom used in practice for communication purposes. However, these systems can be used as an intermediate stage for the generation of wideband angle-modulated signals, as we will discuss in Section 4.3.

<!-- image -->

Other

Figure 4.3 Phasor diagrams for the conventional AM and narrowband angle modulation.

2 Also known as low-index angle modulation.

## 4.2 SPECTRAL CHARACTERISTICS OF ANGLE-MODULATED SIGNALS

Due to the inherent nonlinearity of angle-modulation systems, the precise characterization of their spectral properties, even for simple message signals, is mathematically intractable. Therefore, the derivation of the spectral characteristics of these signals usually involves the study of simple modulating signals and certain approximations. Then the results are generalized to the more complicated messages. We will study the spectral characteristics of an angle-modulated signal when the modulating signal is a sinusoidal signal.

## 4.2.1 Angle Modulation by a Sinusoidal Signal

Consider the case where the message signal is a sinusoidal signal (to be more precise, sine in PM and cosine in FM). As we have seen in Example 4.1.1, in this case for both FM and PM we have

$$u(t)=A_{c}\cos(2\pi f_{c}t+\beta\sin2\pi f_{m}t),\tag{4.2.1}$$

where $\beta$ is the modulation index that can be either $\beta_{p}$ or $\beta_{f}$ , and in PM $\sin2\pi f_{m}t$ is substituted by $\cos2\pi f_{m}t$ . Using Euler's relation, the modulated signal can be written as

$$u(t)=Re(A_{c}e^{j2\pi f_{c}t}e^{j\beta\sin2\pi f_{m}t}).\tag{4.2.2}$$

Since $\sin2\pi f_{m}t$ is periodic with period $T_{m}=\frac{1}{f_{m}}$ , the same is true for the complex exponential signal

$$e^{j\beta\sin2\pi f_{m}t}.$$

Therefore, it can be expanded in a Fourier-series representation. The Fourier-series coefficients are obtained from the integral

$$\begin{aligned}c_{n}&=f_{m}\int_{0}^{\frac{1}{f_{m}}}e^{j\beta\sin2\pi f_{m}t}e^{-jn2\pi f_{m}t}dt\\&\stackrel{u=2\pi f_{m}t}{=}\frac{1}{2\pi}\int_{0}^{2\pi}e^{j(\beta\sin u-nu)}du.\end{aligned}\tag{4.2.3}$$

This latter expression is a well-known integral called the Bessel function of the first kind of order $n$ and is denoted by $J_{n}(\beta)$ . Therefore, we have the Fourier series for the complex exponential as

$$e^{j\beta\sin2\pi f_{m}t}=\sum_{n=-\infty}^{\infty}J_{n}(\beta)e^{j2\pi nf_{m}t}.\tag{4.2.4}$$

By substituting Equation (4.2.4) into Equation (4.2.2), we obtain

$$\begin{aligned}u(t)&=\text{Re}(A_{c}\sum_{n=-\infty}^{\infty}J_{n}(\beta)e^{j2\pi nf_{m}t}e^{j2\pi f_{c}t})\\&=\sum_{n=-\infty}^{\infty}A_{c}J_{n}(\beta)\cos(2\pi(f_{c}+nf_{m})t).\end{aligned}\tag{4.2.5}$$

The preceding relation shows that, even in this very simple case where the modulating signal is a sinusoid of frequency $f_{m}$ , the angle-modulated signal contains all frequencies of the form $f_{c}+nf_{m}$ for $n=0,\pm1,\pm2,\ldots$ . Therefore, the actual bandwidth of the modulated signal is infinite. However, the amplitude of the sinusoidal components of frequencies $f_{c}\pm nf_{m}$ for large $n$ is very small. Hence, we can define a finite effective bandwidth for the modulated signal. For small $\beta$ , we can use the approximation

$$J_{n}(\beta)\approx\frac{\beta^{n}}{2^{n}n!}.\tag{4.2.6}$$

Thus, for a small modulation index $\beta$ , only the first sideband corresponding to $n=1$ is important. Also, we can easily verify the following symmetry properties of the Bessel function:

$$J_{-n}(\beta)=\begin{cases}J_{n}(\beta),&n\text{even}\\-J_{n}(\beta),&n\text{odd}\end{cases}.\tag{4.2.7}$$

Plots of $J_{n}(\beta)$ for various values of $n$ are given in Figure 4.4. Table 4.1 shows the number of harmonics required to include 80%, 90%, and 98% of the total power of the FM signals, respectively.

Figure 4.4 Bessel functions for various values of n.

<!-- image -->

Line chart

TABLE 4.1 REQUIRED NUMBER OF HARMONICS IN FM

|   Power (%) | β = 0.5   |   β = 1 |   β = 2 |   β = 5 |   β = 8 |   β = 10 |   β = 15 |
|-------------|-----------|---------|---------|---------|---------|----------|----------|
|          80 | —         |       1 |       2 |       4 |       7 |        9 |       14 |
|          90 | 1         |       1 |       2 |       5 |       8 |       10 |       15 |
|          98 | 1         |       2 |       3 |       6 |       9 |       11 |       16 |

## Example 4.2.1

Let the carrier be given by $c(t)=10\cos(2\pi f_{c}t)$ , and let the message signal be $\cos(20\pi t)$ . Further assume that the message is used to frequency modulate the carrier with $k_{f}=50$ . Find the expression for the modulated signal and determine how many harmonics should be selected to contain 99% of the modulated signal power.

Solution The power content of the carrier signal is given by

$$P_{c}=\frac{A_{c}^{2}}{2}=\frac{100}{2}=50.\tag{4.2.8}$$

The modulated signal is represented by

$$\begin{aligned}u(t)&=10\cos(2\pi f_{c}t+2\pi k_{f}\int_{-\infty}^{t}\cos(20\pi t)d\tau)\\&=10\cos(2\pi f_{c}t+\frac{50}{10}\sin(20\pi t))\\&=10\cos(2\pi f_{c}t+5\sin(20\pi t)).\end{aligned}\tag{4.2.9}$$

The modulation index is given by Equation (4.1.16) as

$$\beta=k_{f}\frac{\max[|m(t)|]}{f_{m}}=5;\tag{4.2.10}$$

therefore, the FM-modulated signal is

$$\begin{aligned}u(t)&=\sum_{n=-\infty}^{\infty}A_{c}J_{n}(\beta)\cos(2\pi(f_{c}+nf_{m})t)\\&=\sum_{n=-\infty}^{\infty}10J_{n}(5)\cos(2\pi(f_{c}+10n)t).\end{aligned}\tag{4.2.11}$$

The frequency content of the modulated signal is concentrated at frequencies of the form $f_{c}+10n$ for various $n$ . To make sure that at least 99% of the total power is within the effective bandwidth, we must choose a $k$ large enough such that

$$\sum_{n=-k}^{n=k}\frac{100J_{n}^{2}(5)}{2}\geq0.99\times50.\tag{4.2.12}$$

This is a nonlinear equation and its solution (for $k$ ) can be found by trial-and-error and by using tables of the Bessel functions. In finding the solution to this equation, we must employ the symmetry properties of the Bessel function given in Equation (4.2.7). Using these properties, we have

$$50[J_{0}^{2}(5)+2\sum_{n=1}^{k}J_{n}^{2}(5)]\geq49.5.\tag{4.2.13}$$

Starting with small values of $k$ and increasing it, we see that the smallest value of $k$ for which the left-hand side exceeds the right-hand side is $k=6$ . Therefore, taking frequencies $f_{c}\pm10k$ for $0\leq k\leq6$ guarantees that 99% of the power of the modulated signal has been included and only 1% has been left out. This means that if the modulated signal is passed through an ideal bandpass filter centered at $f_{c}$ with a bandwidth of at least 120 Hz, only 1% of the signal

Figure 4.5 The harmonics present inside the effective bandwidth of Example 4.2.1.

<!-- image -->

Other

power will be eliminated. This gives us a practical way to define the effective bandwidth of the angle-modulated signal as 120 Hz. Figure 4.5 shows the frequencies present in the effective bandwidth of the modulated signal. ■

In general, the effective bandwidth of an angle-modulated signal, which contains at least 98% of the signal power, is given by the relation

$$B_{c}=2(\beta+1)f_{m},\tag{4.2.14}$$

where $\beta$ is the modulation index and $f_{m}$ is the frequency of the sinusoidal message signal. It is instructive to study the effect of the amplitude and frequency of the sinusoidal message signal on the bandwidth and the number of harmonics in the modulated signal. Let the message signal be given by

$$m(t)=a\cos(2\pi f_{m}t).\tag{4.2.15}$$

Using Equations (4.2.14), (4.1.12), and (4.1.13), the bandwidth 3 of the modulated signal is given by

$$B_{c}=2(\beta+1)f_{m}=\begin{cases}2(k_{p}a+1)f_{m},&\text{PM}\\2(\frac{k_{f}a}{f_{m}}+1)f_{m},&\text{FM}\end{cases}\tag{4.2.16}$$

$$B_{c}=\begin{cases}2(k_{p}a+1)f_{m},&\text{PM}\\2(k_{f}a+f_{m}),&\text{FM}\end{cases}\tag{4.2.17}$$

The preceding relation shows that increasing $a$ , the amplitude of the modulating signal, in PM and FM has almost the same effect on increasing the bandwidth $B_{c}$ . On the other hand, increasing $f_{m}$ , the frequency of the message signal, has a more profound effect in increasing the bandwidth of a PM signal as compared to an FM signal. In both PM and FM, the bandwidth $B_{c}$ increases by increasing $f_{m}$ ; but in PM, this increase is a proportional increase, and in FM, this is only an additive increase which usually (for large $\beta$ ) is not

or

PM

FM

Figure 4.6 The effect of doubling the bandwidth (frequency) of the message in FM and PM.

<!-- image -->

Line chart

substantial. Now if we look at the number of harmonics in the bandwidth (including the carrier) and denote it by $M_{c}$ , we have

<!-- image -->

Line chart

$$M_{c}=2(\lfloor\beta\rfloor+1)+1=2\lfloor\beta\rfloor+3=\begin{cases}2\lfloor k_{p}a\rfloor+3,&\text{PM}\\2\lfloor\frac{k_{f}a}{f_{m}}\rfloor+3,&\text{FM}\end{cases}\tag{4.2.18}$$

In both cases, increasing the amplitude $a$ increases the number of harmonics in the bandwidth of the modulated signal. However, increasing $f_{m}$ has no effect on the number of harmonics in the bandwidth of the PM signal, and it almost linearly decreases the number of harmonics in the FM signal. This explains the relative insensitivity of the FM-signal bandwidth to the message frequency. First, increasing $f_{m}$ decreases the number of harmonics in the bandwidth, and at the same time, it increases the spacing between the harmonics. The net effect is a slight increase in the bandwidth. In PM, however, the number of harmonics remains constant and only the spacing between them increases. Therefore, the net effect is a linear increase in bandwidth. Figure 4.6 shows the effect of increasing the frequency of the message in both FM and PM.

## 4.2.2 Angle Modulation by an Arbitrary Message Signal

The spectral characteristics of an angle-modulated signal for a general message signal $m(t)$ is quite involved due to the nonlinear nature of the modulation process. However, there exists an approximate relation for the effective bandwidth of the modulated signal. This is known as $Carson's rule$ and is given by

$$B_{c}=2(\beta+1)W,\tag{4.2.19}$$

where $\beta$ is the modulation index defined as

$$\beta=\begin{cases}k_{p}\max[|m(t)|],&PM\\\frac{k_{f}\max[|m(t)|]}{W},&FM\end{cases},\tag{4.2.20}$$

and $W$ is the bandwidth of the message signal $m(t)$ . Since wideband FM has a $\beta$ with a value that is usually around 5 or more, the bandwidth of an angle-modulated signal is much greater than the bandwidth of various amplitude-modulation schemes. This bandwidth is either $W$ (in single sideband) or $2W$ (in double-sideband (DSB) or conventional AM).

## Example 4.2.2

Assuming that $m(t)=10\text{sinc}(10^{4}t)$ , determine the transmission bandwidth of an FM-modulated signal with $k_{f}=4000$ .

Solution For FM, we have $B_{c}=2(\beta+1)W$ . To find $W$ , we have to find the spectrum of $m(t)$ . We have $M(f)=10^{-3}\Pi(10^{-4}f)$ , which shows that $m(t)$ has a bandwidth of 5000 Hz. Since the maximum amplitude of $m(t)$ is 10, we have

$$\beta=\frac{k_{f}\max[|m(t)|]}{W}=\frac{4000\times10}{5000}=8$$

and

$$B_{c}=2(8+1)\times5000=90,000Hz=90kHZ$$

## 4.3 IMPLEMENTATION OF ANGLE MODULATORS AND DEMODULATORS

Any modulation and demodulation process involves the generation of new frequencies that were not present in the input signal. This is true for both amplitude- and angle-modulation systems. Thus, consider a modulator system with the message signal $m(t)$ as the input and with the modulated signal $u(t)$ as the output; this system has frequencies in its output that were not present in the input. Therefore, a modulator (and demodulator) cannot be modeled as a linear time-invariant (LTI) system, because an LTI system cannot produce any frequency components in the output that are not present in the input signal.

Angle Modulators. Angle modulators are generally time-varying and nonlinear systems. One method for directly generating an FM signal is to design an oscillator whose frequency changes with the input voltage. When the input voltage is zero, the oscillator generates a sinusoid with frequency $f_{c}$ ; when the input voltage changes, this frequency changes accordingly. There are two approaches to designing such an oscillator, usually called a VCO or voltage-controlled oscillator. One approach is to use a varactor diode. A varactor diode is a capacitor whose capacitance changes with the applied voltage. Therefore, if this capacitor is used in the tuned circuit of the oscillator and the message signal is applied to it, the frequency of the tuned circuit and the oscillator will change in accordance

<!-- image -->

Electrical diagram

Figure 4.7 Varactor-diode implementation of an angle modulator.

with the message signal. Let us assume that the inductance of the inductor in the tuned circuit of Figure 4.7 is $L_{0}$ and the capacitance of the varactor diode is given by

$$C(t)=C_{0}+k_{0}m(t)\tag{4.3.1}$$

When $m(t)=0$ , the frequency of the tuned circuit is given by $f_{c}=\frac{1}{2\pi\sqrt{L_{0}C_{0}}}$ . In general, for nonzero $m(t)$ , we have

$$\begin{aligned}f_{i}(t)&=\frac{1}{\pi\sqrt{L_{0}(C_{0}+k_{0}m(t))}}\\&=\frac{1}{2\pi\sqrt{L_{0}C_{0}}}\frac{1}{\sqrt{1+\frac{k_{0}}{C_{0}}m(t)}}\\&=f_{c}\frac{1}{\sqrt{1+\frac{k_{0}}{C_{0}}m(t)}}.\end{aligned}\tag{4.3.2}$$

Assuming that

$$\epsilon=\frac{k_{0}}{C_{0}}m(t)\ll1$$

and using the approximations

$$\sqrt{1+\epsilon}\approx1+\frac{\epsilon}{2}\tag{4.3.3}$$

and

$$\frac{1}{1+\epsilon}\approx1-\epsilon,\tag{4.3.4}$$

we obtain

$$\frac{1}{\sqrt{1+\epsilon}}\approx1-\frac{\epsilon}{2}.$$

Hence,

$$f_{i}(t)\approx f_{c}(1-\frac{k_{0}}{2C_{0}}m(t)),\tag{4.3.5}$$

which is the relation for a frequency-modulated signal.

A second approach for generating an FM signal is to use a reactance tube. In reactance-tube implementation, an inductor whose inductance varies with the applied voltage is employed; the analysis is very similar to the analysis presented for the varactor

Figure 4.8 Generation of a narrowband angle-modulated signal.

<!-- image -->

Electrical diagram

diode. Although we described these methods for the generation of FM signals, basically the same methods can be applied for the generation of PM signals (see Figure 4.1), due to the close relation between FM and PM signals.

Another approach for generating an angle-modulated signal is to generate a narrowband angle-modulated signal and then change it to a wideband signal. This method is usually known as the indirect method for the generation of FM and PM signals. Due to the similarity of conventional AM signals, the generation of narrowband angle-modulated signals is straightforward. In fact, any modulator for conventional AM generation can be easily modified to generate a narrowband angle-modulated signal. Figure 4.8 shows the block diagram of a narrowband angle modulator. Next, we use the narrowband angle-modulated signal to generate a wideband angle-modulated signal. Figure 4.9 shows the block diagram of such a system. The first stage of this system is to create a narrowband angle modulator, such as the one shown in Figure 4.8. The narrowband angle-modulated signal enters a frequency multiplier which multiplies the instantaneous frequency of the input by some constant n. This is usually done by applying the input signal to a nonlinear element and then passing its output through a bandpass filter tuned to the desired central frequency. If the narrowband modulated signal is represented by

$$u_{n}(t)=A_{c}\cos(2\pi f_{c}t+\phi(t)),\tag{4.3.6}$$

Figure 4.9 Indirect generation of angle-modulated signals.

<!-- image -->

Flow chart

the output of the frequency multiplier (which is the output of the bandpass filter) is given by

$$y(t)=A_{c}\cos(2\pi nf_{c}t+n\phi(t)).\tag{4.3.7}$$

In general, this is a wideband angle-modulated signal. However, there is no guarantee that the carrier frequency of this signal, $nf_{c}$ , will be the desired carrier frequency. In the last stage, the modulator performs an up/down conversion to shift the modulated signal to the desired center frequency. This stage consists of a mixer and a bandpass filter. If the frequency of the local oscillator of the mixer is $f_{LO}$ and we are using a down converter, the final wideband angle-modulated signal is given by

$$u(t)=A_{c}\cos(2\pi(nf_{c}-f_{LO})t+n\phi(t)).\tag{4.3.8}$$

Since we can freely choose $n$ and $f_{LO}$ , we can generate any modulation index at any desired carrier frequency using this method.

Angle Demodulators. FM demodulators are implemented by generating an AM signal, whose amplitude is proportional to the instantaneous frequency of the FM signal, and then using an AM demodulator to recover the message signal. To implement the first step, i.e., to transform the FM signal into an AM signal, it is enough to pass the FM signal through an LTI system, whose frequency response is approximately a straight line in the frequency band of the FM signal. If the frequency response of such a system is given by

$$|H(f)|=V_{0}+k(f-f_{c})\text{for}|f-f_{c}|<\frac{B_{c}}{2}\tag{4.3.9}$$

and if the input to the system is

$$u(t)=A_{c}\cos(2\pi f_{c}t+2\pi k_{f}\int_{-\infty}^{t}m(\tau)d\tau),\tag{4.3.10}$$

then the output will be the signal

$$v_{o}(t)=A_{c}(V_{0}+kk_{f}m(t))\cos(2\pi f_{c}t+2\pi k_{f}\int_{-\infty}^{t}m(\tau)d\tau).\tag{4.3.11}$$

The next step is to demodulate this signal to obtain $A_{c}(V_{0}+kk_{f}m(t))$ , from which the message $m(t)$ can be recovered. Figure 4.10 shows a block diagram of these two steps.

Many circuits can be used to implement the first stage of an FM demodulator, i.e. FM to AM conversion. One such candidate is a simple differentiator with

$$|H(f)|=2\pi f.\tag{4.3.12}$$

<!-- image -->

Flow chart

Figure 4.11 FM demodulator.

<!-- image -->

Line chart

Another candidate is the rising half of the frequency characteristics of a tuned circuit, as shown in Figure 4.11. Such a circuit can be easily implemented, but usually the linear region of the frequency characteristic may not be wide enough. To obtain linear characteristics over a wide range of frequencies, usually two circuits tuned at two frequencies $f_{1}$ and $f_{2}$ are connected in a configuration, which is known as a balanced discriminator. A balanced discriminator with the corresponding frequency characteristics is shown in Figure 4.12.

These FM-demodulation methods, which transform the FM signal into an AM signal, have a bandwidth equal to the channel bandwidth $B_{c}$ occupied by the FM signal. Consequently, the noise that is passed by the demodulator is the noise contained within $B_{c}$ .

A different approach to FM-signal demodulation is to use feedback in the FM demodulator to narrow the bandwidth of the FM detector and, as will be seen in Chapter 6, to reduce the noise power at the output of the demodulator. Figure 4.13 illustrates such a system. In this figure, the FM discriminator is placed in the feedback branch of a feedback system that employs a VCO path.

The bandwidth of the discriminator and the subsequent lowpass filter are designed to match the bandwidth of the message signal $m(t)$ . The output of the lowpass filter is the desired message signal. This type of FM demodulator is called an FM demodulator with feedback (FMFB). An alternative to the FMFB demodulator is the use of a phase-locked loop (PLL), as shown in Figure 4.14 (PLLs are studied in detail in Section 8.8.1).

The input to the PLL is the angle-modulated signal (we will neglect the presence of noise in this discussion)

$$u(t)=A_{c}\cos[2\pi f_{c}t+\phi(t)],\tag{4.3.13}$$

where, for FM,

$$\phi(t)=2\pi k_{f}\int_{-\infty}^{t}m(\tau)d\tau.\tag{4.3.14}$$

The VCO generates a sinusoid of a fixed frequency; in this case, it generates the carrier frequency $f_{c}$ , in the absence of an input control voltage.

Now, suppose that the control voltage to the VCO is the loop filter's output, denoted as $v(t)$ . Then, the instantaneous frequency of the VCO is

$$f_{v}(t)=f_{c}+k_{v}v(t),\tag{4.3.15}$$

<!-- image -->

Line chart

Figure 4.12 A balanced discriminator and the corresponding frequency response.

Figure 4.13 Block diagram of an FMFB demodulator.

<!-- image -->

Electrical diagram

Figure 4.14 Block diagram of a PLL-FM demodulator.

<!-- image -->

Electrical diagram

where $k_{v}$ is a deviation constant with units of $Hz/V$ . Consequently, the VCO output may be expressed as

$$y_{v}(t)=A_{v}\sin[2\pi f_{c}t+\phi_{v}(t)],\tag{4.3.16}$$

where

$$\phi_{v}(t)=2\pi k_{v}\int_{0}^{t}v(\tau)d\tau.\tag{4.3.17}$$

The phase comparator is basically a multiplier and a filter that rejects the signal component centered at $2f_{c}$ . Hence, its output may be expressed as

$$e(t)=\frac{1}{2}A_{v}A_{c}\sin[\phi(t)-\phi_{v}(t)],\tag{4.3.18}$$

where the difference $\phi(t)-\phi_{v}(t)\equiv\phi_{e}^{(t)}$ constitutes the phase error. The signal $e(t)$ is the input to the loop filter.

Let us assume that the PLL is in lock position, so the phase error is small. Then,

$$\sin[\phi(t)-\phi_{v}(t)]\approx\phi(t)-\phi_{v}(t)=\phi_{e}(t)\tag{4.3.19}$$

under this condition, so we may deal with the linearized model of the PLL, shown in Figure 4.15.

Figure 4.15 Linearized PLL.

<!-- image -->

Electrical diagram

We may express the phase error as

$$\phi_{e}(t)=\phi(t)-2\pi k_{v}\int_{0}^{t}v(\tau)d\tau,$$

or equivalently, either as

$$\frac{d}{dt}\phi_{e}(t)+2\pi k_{v}v(t)=\frac{d}{dt}\phi(t)$$

or as

$$\frac{d}{dt}\phi_{e}(t)+2\pi k_{v}\int_{0}^{\infty}\phi_{e}(\tau)g(t-\tau)d\tau=\frac{d}{dt}\phi(t).$$

The Fourier transform of the integro-differential equation in Equation (4.3.22) is

$$(j2\pi f)\Phi_{e}(f)+2\pi k_{v}\Phi_{e}(f)G(f)=(j2\pi f)\Phi(f);$$

hence,

$$\Phi_{e}(f)=\frac{1}{1+(\frac{k_{v}}{jf})G(f)\Phi(f)}$$

The corresponding equation for the control voltage to the VCO is

$$\begin{aligned}V(f)&=\Phi_{e}(f)G(f)\\&=\frac{G(f)}{1+(\frac{k_{v}}{jf})G(f)}\Phi(f).\end{aligned}$$

Now, suppose that we design $G(f)$ such that

$$|k_{v}\frac{G(f)}{jf}|\gg1$$

in the frequency band $|f|<W$ of the message signal. Then, from Equation (4.3.25), we have

$$V(f)=\frac{j2\pi f}{2\pi k_{v}}\Phi(f),$$

or equivalently,

$$\begin{aligned}v(t)&=\frac{1}{2\pi k_{v}}\frac{d}{dt}\phi(t)\\&=\frac{k_{f}}{k_{v}}m(t).\end{aligned}$$

Since the control voltage of the VCO is proportional to the message signal, $v(t)$ is the demodulated signal.

We observe that the output of the loop filter with the frequency response $G(f)$ is the desired message signal. Hence, the bandwidth of $G(f)$ should be the same as the

bandwidth W of the message signal. Consequently, the noise at the output of the loop filter is also limited to the bandwidth W. On the other hand, the output from the VCO is a wideband FM signal with an instantaneous frequency that follows the instantaneous frequency of the received FM signal.

The major benefit of using feedback in FM-signal demodulation is to reduce the threshold effect that occurs when the input signal-to-noise-ratio to the FM demodulator drops below a critical value. The threshold effect is treated in Chapter 6.

## 4.4 FM RADIO BROADCASTING

Commercial FM radio broadcasting utilizes the frequency band 88-108 MHz for the transmission of voice and music signals. The carrier frequencies are separated by 200 kHz and the peak frequency deviation is fixed at 75 kHz. Preemphasis is generally used, as described in Chapter 6, to improve the demodulator performance in the presence of noise in the received signal.

The receiver most commonly used in FM radio broadcasting is a superheterodyne type. The block diagram of such a receiver is shown in Figure 4.16.

As in AM radio reception, common tuning between the RF amplifier and the local oscillator allows the mixer to bring all FM radio signals to a common IF bandwidth of 200 kHz, centered at $f_{IF}=10.7$ MHz. Since the message signal $m(t)$ is embedded in the frequency of the carrier, any amplitude variations in the received signal are a result of

Figure 4.16 Block diagram of a superheterodyne FM radio receiver.

<!-- image -->

Flow chart

additive noise and interference. The amplitude limiter removes any amplitude variations in the received signal at the output of the IF amplifier by hardlimiting the signal amplitude. A bandpass filter, which is centered at $f_{IF}=10.7\ MHz$ with a bandwidth of 200 kHz, is included in the limiter to remove higher-order frequency components introduced by the nonlinearity inherent in the hard limiter.

A balanced frequency discriminator is used for frequency demodulation. The resulting message signal is then passed to the audio-frequency amplifier, which performs the functions of deemphasis and amplification. The output of the audio amplifier is further filtered by a lowpass filter to remove out-of-band noise, and this output is used to drive a loudspeaker.

FM Stereo Broadcasting. Many FM radio stations transmit music programs in stereo by using the outputs of two microphones placed on two different parts of the stage. Figure 4.17 shows a block diagram of an FM stereo transmitter. The signals from the left and right microphones, $m_{1}(t)$ and $m_{r}(t)$ , are added and subtracted as shown. The sum signal $m_{1}(t)+m_{r}(t)$ is left unchanged and occupies the frequency band 0–15 kHz. The difference signal $m_{1}(t)-m_{r}(t)$ is used to AM modulate (DSB-SC) a 38-kHz carrier that is generated from a 19-kHz oscillator. A pilot tone at the frequency of 19 kHz is added to the signal for the purpose of demodulating the DSB-SC AM signal. We place the pilot tone at 19 kHz instead of 38 kHz because the pilot is more easily separated from the composite signal at the receiver. The combined signal is used to frequency modulate a carrier.

By configuring the baseband signal as an FDM signal, a monophonic FM receiver can recover the sum signal $m_{1}(t)+m_{r}(t)$ by using a conventional FM demodulator. Hence,

FM stereo transmitter

<!-- image -->

Flow chart

Figure 4.17 FM stereo transmitter and signal spacing.

<!-- image -->

Line chart

Figure 4.18 FM-stereo receiver.

<!-- image -->

Flow chart

FM stereo broadcasting is compatible with conventional FM. In addition, the resulting FM signal does not exceed the allocated 200-kHz bandwidth.

The FM demodulator for FM stereo is basically the same as a conventional FM demodulator down to the limiter/discriminator. Thus, the received signal is converted to baseband. Following the discriminator, the baseband message signal is separated into the two signals, $m_{1}(t)+m_{r}(t)$ and $m_{1}(t)-m_{r}(t)$ , and passed through de-emphasis filters, as shown in Figure 4.18. The difference signal is obtained from the DBS-SC signal via a synchronous demodulator using the pilot tone. By taking the sum and difference of the two composite signals, we recover the two signals, $m_{1}(t)$ and $m_{r}(t)$ . These audio signals are amplified by audio-band amplifiers, and the two outputs drive dual loudspeakers. As indicated, an FM receiver that is not configured to receive the FM stereo sees only the baseband signal $m_{1}(t)+m_{r}(t)$ in the frequency range 0-15 kHz. Thus, it produces a monophonic output signal that consists of the sum of the signals at the two microphones.

## 4.5 SUMMARY AND FURTHER READING

This chapter covered frequency modulation (FM) and phase modulation (PM) for analog signal transmission. The spectral characteristics of FM and PM signals were described, as well as their bandwidth occupancy. The implementation of FM and PM modulators and demodulators was also covered. In the final topic of this chapter, we described the use of FM in radio broadcasting.

As in the case of amplitude modulation, angle modulation (FM and PM) is treated in numerous books on communication systems, including those that were previously cited in Section 3.6.

## PROBLEMS

4.1 The message signal $m(t)=10$ sinc(400t) frequency modulates the carrier $c(t)=100\cos2\pi f_{c}t$ . The modulation index is 6.

1. Write an expression for the modulated signal $u(t)$ .

2. What is the maximum frequency deviation of the modulated signal?

3. What is the power content of the modulated signal?

4. Find the bandwidth of the modulated signal.

4.2 Signal $m(t)$ is shown in Figure P-4.2; this signal is used once to frequency modulate a carrier and once to phase modulate the same carrier.

Figure P-4.2

<!-- image -->

Line chart

1. Find a relation between $k_{p}$ and $k_{f}$ such that the maximum phase of the modulated signals in both cases are equal.

2. If $k_{p}=f_{d}=1$ , what is the maximum instantaneous frequency in each case?

4.3 Determine the in-phase and quadrature components as well as the envelope and the phase of FM- and PM-modulated signals.

4.4 An angle-modulated signal has the form

$$u(t)=100\cos[2\pi f_{c}t+4\sin2000\pi t],$$

where $f_{c}=10$ MHz.

1. Determine the average transmitted power.

2. Determine the peak-phase deviation.

3. Determine the peak-frequency deviation.

4. Is this an FM or a PM signal? Explain.

4.5 Find the smallest value of the modulation index in an FM system that guarantees that all the modulated-signal power is contained in the sidebands and no power is transmitted at the carrier frequency when the modulating signal is a sinusoid.

- 4.6 To generate wideband FM, we can first generate a narrowband FM signal, and then use frequency multiplication to spread the signal bandwidth. Figure P-4.6 illustrates such a scheme, which is called an Armstrong-type FM modulator. The narrowband FM signal has a maximum angular deviation of 0.10 radians to keep distortion under control.

- 1. If the message signal has a bandwidth of 15 kHz and the output frequency from the oscillator is 100 kHz, determine the frequency multiplication that is necessary to generate an FM signal at a carrier frequency of $f_{c}=104$ MHz and a frequency deviation of $f=75$ kHz.

- 2. If the carrier frequency for the wideband FM signal is to be within $\pm2$ Hz, determine the maximum allowable drift of the 100 kHz oscillator.

Figure P-4.6 Armstrong-type FM modulator.

<!-- image -->

Flow chart

- 4.7 Determine the amplitude and phase of the various frequency components of a PM signal with $k_{p}=1$ and with $m(t)$ a periodic signal given by

$$m(t)=\begin{cases}1,&0\leq t<\frac{T_{m}}{2}\\-1,&\frac{T_{m}}{2}\leq t\leq T_{m}\end{cases}$$

in one period.

- 4.8 An FM signal is given as

$$u(t)=100\cos[2\pi f_{c}t+100\int_{-\infty}^{t}m(\tau)d\tau],$$

where $m(t)$ is shown in Figure P-4.8.

- 1. Sketch the instantaneous frequency as a function of time.

- 2. Determine the peak-frequency deviation.

Figure P-4.8

<!-- image -->

Other

- 4.9 The carrier $c(t)=100\cos2\pi f_{c}t$ is frequency modulated by the signal $m(t)=5\cos20,000\pi t$ , where $f_{c}=10^{8}$ Hz. The peak-frequency deviation is 20 kHz.

- 1. Determine the amplitude and frequency of all signal components that have a power level of at least 10% of the power of the unmodulated carrier component.

- 2. From Carson's rule, determine the approximate bandwidth of the FM signal.

- 4.10 The carrier $c(t)=A\cos2\pi10^{6}t$ is angle modulated (PM or FM) by the sinusoid signal $m(t)=2\cos2000\pi t$ . The deviation constants are $k_{p}=1.5$ rad/V and $k_{f}=3000$ Hz/V.

- 1. Determine $\beta_{f}$ and $\beta_{p}$ .

- 2. Determine the bandwidth in each case using Carson's rule.

- 3. Plot the spectrum of the modulated signal in each case. (Plot only those frequency components that lie within the bandwidth derived in Part 2.)

- 4. If the amplitude of $m(t)$ is decreased by a factor of 2, how would your answers to Parts 1-3 change?

- 5. If the frequency of $m(t)$ is increased by a factor of 2, how would your answers to Parts 1-3 change?

- 4.11 The carrier $c(t)=100\cos2\pi f_{c}t$ is phase modulated by the signal $m(t)=5\cos2000\pi t$ . The PM signal has a peak-phase deviation of $\pi/2$ . The carrier frequency is $f_{c}=10^{8}$ Hz.

- 1. Determine the magnitude spectrum of the sinusoidal components and sketch the results.

- 2. Using Carson's rule, determine the approximate bandwidth of the PM signal and compare the result with the analytical result in Part 1.

## 4.12 An angle-modulated signal has the form

$$u(t)=100\cos[2\pi f_{c}t+4\sin2\pi f_{m}t]$$

where $f_{c}=10$ MHz and $f_{m}=1000$ Hz.

- 1. Assuming that this is an FM signal, determine the modulation index and the transmitted-signal bandwidth.

- 2. Repeat Part 1 if $f_{m}$ is doubled.

- 3. Assuming that this is a PM signal, determine the modulation index and the transmitted-signal bandwidth.

- 4. Repeat Part 3 if $f_{m}$ is doubled.

- 4.13 It is easy to demonstrate that amplitude modulation satisfies the superposition principle, whereas angle modulation does not. To be specific, let $m_{1}(t)$ and $m_{2}(t)$ represent two message signals and let $u_{1}(t)$ and $u_{2}(t)$ represent the corresponding modulated versions.

- 1. Show that when the combined message signal $m_{1}(t)+m_{2}(t)$ DSB modulates a carrier $A_{c}$ cos $2\pi f_{c}t$ , the result is the sum of the two DSB amplitude-modulated signals $u_{1}(t)+u_{2}(t)$ .

- 2. Show that if $m_{1}(t)+m_{2}(t)$ frequency modulates a carrier, the modulated signal is not equal to $u_{1}(t)+u_{2}(t)$ .

- 4.14 An FM discriminator is shown in Figure P-4.14. The envelope detector is assumed to be ideal and has an infinite input impedance. Select the values for $L$ and $C$ if the discriminator is to be used to demodulate an FM signal with a carrier $f_{c}=80$ MHz and a peak frequency deviation of 6 MHz.

<!-- image -->

Electrical diagram

## 4.15 An angle-modulated signal is given as

$$u(t)=100\cos[2000\pi t+\phi(t)],$$

where (a) $\phi(t)=5\sin20\pi t$ and (b) $\phi(t)=5\cos20\pi t$ . Determine and sketch the amplitude and phase spectra for (a) and (b), and compare the results.

- 4.16 The message signal $m(t)$ into an FM modulator with a peak frequency deviation $f_{d}=25$ Hz/V is shown in Figure P-4.16. Plot the frequency deviation in Hz and the phase deviation in radians.

Figure P-4.16

<!-- image -->

Line chart

- 4.17 A message signal $m(t)$ has a bandwidth of 10 kHz and a peak magnitude $|m(t)|$ of 1 volt. Estimate the bandwidth of the signal $u(t)$ obtained when $m(t)$ frequency modulates a carrier with a peak-frequency deviation of (a) $f_{d}=10$ Hz/V, (b) 100 Hz/V, and (c) 1000 Hz/V.

- 4.18 The modulating signal that is the input into an FM modulator is

$$m(t)=10\cos16\pi t.$$

The output of the FM modulator is

$$u(t)=10\cos[4000\pi t+2\pi k_{f}\int_{-\infty}^{t}m(\tau)d\tau],$$

where $k_{f}=10$ . (See Figure P-4.18.) If the output of the FM modulator is passed through an ideal BPF centered at $f_{c}=2000$ with a bandwidth of 62 Hz, determine the power of the frequency components at the output of the filter. What percentage of the transmitter power appears at the output of the BPF?

Figure P-4.18

<!-- image -->

Other

- 4.19 The message signal $m_{1}(t)$ is shown in Figure P-4.19 and the message signal $m_{2}(t)=\sin(2\times10^{4}t)$ volts.

Figure P-4.19

<!-- image -->

Line chart

1. If $m_{1}(t)$ is frequency modulated on a carrier with frequency $10^{6}$ Hz and a frequency-deviation constant $(k_{f})$ equal to 5 Hz/V, what is the maximum instantaneous frequency of the modulated signal?
2. If $m_{1}(t)$ is phase modulated with a phase-deviation constant $k_{p}=3$ rad/V, what is the maximum instantaneous frequency of the modulated signal? What is the minimum instantaneous frequency of the modulated signal?
3. If $m_{2}(t)$ is frequency modulated with $k_{f}=10^{3}$ Hz/V, what is the maximum instantaneous frequency of the modulated signal? What is the bandwidth of the modulated signal?

4.20 A superheterodyne FM receiver operates in the frequency range of 88-108 MHz. The IF and local-oscillator frequencies are chosen such that $f_{\text{IF}}<f_{\text{LO}}$ . We require that the image frequency $f_{\text{c}}$ fall outside of the 88-108 MHz region. Determine the minimum required $f_{\text{IF}}$ and the range of variation in $f_{\text{LO}}$ .

## COMPUTER PROBLEMS

## 4.1 Frequency Modulation

The message signal

$$m(t)=\begin{cases}1&0\leq t<t_{0}/3\\-2&t_{0}/3\leq t<2t_{0}/3\\0&\text{otherwise}\end{cases}$$

frequency modulates the carrier $c(t)=\cos2\pi f_{c}t$ , where $f_{c}=200$ Hz and $t_{0}=0.15$ sec. The frequency-deviation constant is $k_{f}=50$ . Therefore, the frequency-modulated signal is

$$u(t)=\cos(2\pi f_{c}t+2\pi k_{f}\int_{-\infty}^{t}m(\tau)d\tau).$$

1. Plot the message signal $m(t)$ and its integral on two separate graphs. The sampling interval is $t_{s}=0.0001$ .

2. Plot the FM signal $u(t)$ .

3. Use MATLAB's Fourier-transform routine to compute and plot the spectra of $m(t)$ and $u(t)$ on separate plots.

4. Suppose we define the bandwidth $W$ of $m(t)$ as the width of the main lobe of its spectrum. Determine the modulation index $\beta$ and the modulation-signal bandwidth $B_{c}$ using Carson's rule.

## 4.2 Frequency Modulation

The message signal

$$m(t)=\begin{cases}\text{sinc}(100t)&|t|\leq t_{0}\\0&\text{otherwise}\end{cases}$$

frequency modulates the carrier $c(t)=\cos(2\pi f_{c}t)$ , when $f_{c}=250$ Hz and $t_{0}=0.1$ . The frequency-deviation constant is $k_{f}=100$ . Therefore, the frequency-modulated signal is

$$u(t)=\cos(2\pi f_{c}t+2\pi k_{f}\int_{-\infty}^{t}m(\tau)d\tau).$$

1. Plot the message signal and its integral on two separate graphs. The sampling interval is $t_{s}=0.0001$ .

2. Plot the FM signal $u(t)$ .

3. Use MATLAB's Fourier-transform routine to compute and plot the spectra of $m(t)$ and $u(t)$ on separate graphs.

4. Demonstrate the FM signal $u(t)$ to obtain the message signal and compare the result with the original message signal. The FM signal can be demodulated by first finding the phase of $u(t)$ , i.e., the integral of $m(t)$ , which can be differentiated and divided by $2\pi k_{f}$ to yield $m(t)$ . Use MATLAB function unwrap. $m$ to undo the effect of $2\pi$ -phase foldings. Comment on how well the demodulated message signal matches the original message signal $m(t)$ .

## 4.3 Frequency Modulation

The message signal

$$m(t)=\begin{cases}t&0\leq t<1\\-t+2&1\leq t<2\\0&\text{otherwise}\end{cases}$$

frequency modulates the carrier $c(t)=\cos(2\pi f_{c}t)$ , when $f_{c}=1000$ Hz. The frequency-deviation constant is $k_{f}=25$ .

1. Plot the message signal and its integral on two separate graphs.

2. Plot the FM signal

$$u(t)=\cos(2\pi f_{c}t+2\pi k_{f}\int_{-\infty}^{t}m(\tau)d\tau).$$

3. Use MATLAB's Fourier-transform routine to compute and plot the spectra of $m(t)$ and $u(t)$ on separate graphs.
4. Determine the modulation index, the bandwidth, and the range of the instantaneous frequency of $u(t)$ .
5. Demodulate the FM signal $u(t)$ to obtain the message signal and compare the result with the original message signal. The FM signal can be demodulated by first finding the phase of $u(t)$ , i.e., the integral of $m(t)$ , which can be differentiated and divided by $2\pi k_{f}$ to yield $m(t)$ . Use the MATLAB function unwrap.m to undo the effect of $2\pi$ -phase foldings. Comment on how well the demodulated message signal matches the original message signal $m(t)$ .

<!-- image -->

Other

## Probability and Random Processes

This chapter is devoted to a review of the basics of probability and the study of random processes and their properties. Random processes provide good models for both information sources and noise. When a signal is transmitted through a communication channel, there are two types of imperfections that cause the received signal to be different from the transmitted signal. One class of imperfections is deterministic in nature, such as linear and nonlinear distortion, intersymbol interference, and so on. The second class is nondeterministic, such as the addition of noise, multipath fading, and so on. For a quantitative study of these phenomena, we model them as random processes.

The information that is to be transmitted is best modeled as a random process. This is because any signal that conveys information must have some uncertainty in it, otherwise its transmission is of no interest. We will explore this aspect in greater detail in Chapter 12. In this chapter, we will briefly review the basics of probability theory and random variables, then we will introduce the concept of a random process and the basic tools used in analysis of random processes.

## 5.1 REVIEW OF PROBABILITY AND RANDOM VARIABLES

In this section, we will briefly review some basics of probability theory that are needed for our treatment of random processes. Throughout the text, we assume that the reader has already been exposed to probability theory elsewhere; therefore, our treatment in this section will be brief.

## 5.1.1 Sample Space, Events, and Probability

The fundamental concept in any probabilistic model is the concept of a random experiment, which is any experiment whose outcome cannot be predicted with certainty. Flipping a coin, throwing a die, and drawing a card from a deck of cards are examples of random experiments. What is common in all these cases is that the result (or outcome) of the experiment is uncertain. A random experiment has certain outcomes, which are the elementary