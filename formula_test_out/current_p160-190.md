## 3.5 Demodulation of the SSB-AM Signal

The message signal m(t), which is given in Problem CP-3. 1 , modulates the carrier c(t) = cos 2nlet and produces the lower SSB signal u(t). The carrier frequency is le = 250Hz.

1. By selecting the sampling interval ts = 0.0001, generate 1000 samples of the message signal m(t) , its Hilbert transform m(t), and the modulated LSSB signal u(t) . Plot these three signals.
2. Demodulate the sampled LSSB signal u(t) generated in Part 1 by using the demodulator shown in Figure CP-3.4. Perform the demodulation for &lt;/&gt; = 0, n/8, n/4, and n/2, and plot the demodulated received message signal m, (t) . The characteristics of the lowpass filter to be designed are given in Part 2 of Problem CP-3.4.
3. Comment on the results obtained in Part 2.
4. Instead of using the time-domain filter in Part 2, suppose the filtering of the frequency components centered at 2 le is performed in the frequency domain by using the DFT as described in Part 4 of Problem CP-3.4. Perform the filtering in the frequency domain and compare the demodulated signal with that obtained by time-domain filtering.

## 3.6 Demodulation of Conventional AM

The message signal m(t), which is given in Problem CP-3. 1 , modulates the carrier c(t) = cos 2nlet to produce a conventional AM signal. The carrier frequency is le = 250 Hz and the modulation index is a = 0.80.

1. By selecting the sampling interval ts = 0.0001, generate 1000 samples of the message signal m(t) and the modulated conventional AM signal u(t). Plot these two signals.
2. Demodulate the sampled conventional AM signal u(t) generated in Part 1 by computing the envelope of u(t), i.e., by computing

$$e ( t ) = \sqrt { [ 1 + a m ( t ) ] ^ { 2 } } = | 1 + a m ( t ) |$$

and subtracting the DC value term to obtain the demodulated signal m, (t). Plot the demodulated received-message signal m, (t).

3. Comment on the results obtained in Part 2.

## Angle Modulation

<!-- image -->

In Chapter 3, we considered amplitude modulation (AM) of the carrier as a means for transmitting the message signal. Amplitude-modulation methods are also called linear­ modulation methods, although conventional AM is not linear in the strict sense.

Another class of modulation methods includes frequency modulation (FM) and phase modulation (PM), which are described in this chapter. In FM systems, the frequency of the carrier fc is changed by the message signal; in PM systems, the phase of the carrier is changed according to the variations in the message signal. Both FM and PM are nonlin­ ear, and often they are jointly called angle-modulation methods. In the following sections, we will show that, angle modulation, due to its inherent nonlinearity, is more complex to implement and much more difficult to analyze. In mariy cases, only an approximate analysis can be done. Another property of angle modulation is its bandwidth-expansion property. The FM and PM systems generally expand the bandwidth such that the effective bandwidth of the modulated signal is 1,1sually many times the bandwidth of the message signal. 1 With a higher implementation complexity and a higher bandwidth occupancy, we would naturally question the usefulness of these systems. As our analysis in Chapter 6 will show, the major benefit of these systems is their high degree of noise immunity. In fact, these systems sacrifice bandwidth for high-noise immunity. That is the reason that FM systems are widely used in high-fidelity music broadcasting and point-to-point com­ munication systems, where the transmitter power is quite limited. Another advantage of angle-modulated signals is their constant envelope, which is beneficial when the signal is amplified by nonlinear amplifiers.

## 4.1 REPRESENTATION OF FM AND PM SIGNALS

An angle-modulated signal generally can be written as

$$u ( t ) = A _ { c } \cos ( 2 \pi f _ { c } t + \phi ( t ) ) ,$$

1 Strictly speaking, the bandwidth of the modulated signal is infinite. That is why we talk about the effective bandwidth.

where le denotes the carrier frequency and ¢(t) denotes a time-varying phase. The instan­ taneous frequency of this signal is given by

$$f _ { i } ( t ) = f _ { c } + \frac { 1 } { 2 \pi } \frac { d } { d t } \phi ( t ) . & & ( 4 . 1 . 2 )$$

If m(t) is the message signal, then in a PM system, the phase is proportional to the mes­ sage, i.e.,

$$\phi ( t ) & = k _ { p } m ( t ) , & ( 4 . 1 . 3 )$$

and in an FM system, the instantaneous frequency deviation from the carr ier frequency is proportional to the message signal, i.e.,

$$f _ { i } ( t ) - f _ { c } = k _ { f } m ( t ) = \frac { 1 } { 2 \i } \frac { d } { d t } \phi ( t ) ,$$

where kp and kt are phase and frequency deviation constants. From the preceding rela­ tionships, we have

The foregoing expression shows a close and interesting relationship between FM and PM systems. This close relationship allows us to analyze these systems in parallel and only emphasize their main differences. First, note that if we phase modulate the carrier with the integral of a message, it is equivalent to the frequency modulation of the carrier with the original message. On the other hand, this relation can be expressed as

$$\phi ( t ) = \begin{cases} k _ { p } m ( t ) , & \text {$PM$} \\ 2 \pi k _ { f } \int _ { - \infty } ^ { t } m ( \tau ) d \tau , & \text {$FM$} \end{cases} .$$

$$\frac { d } { d t } \phi ( t ) = \begin{cases} k _ { p } \, \frac { d } { d t } m ( t ) , & \text {PM} \, , \\ 2 \i k _ { f } m ( t ) , & \text {FM} \, \end{cases} ,$$

which shows that if we frequency modulate the carrier with the derivative of a message, the result is equivalent to the phase modulation of the carrier with the message itself. Figure 4. 1 shows the above relation between FM and PM. Figure 4.2 illustrates a square-wave signal and its integral, a sawtooth signal, and their corresponding FM and PM signals.

The demodulation of an FM signal involves finding the instantaneous frequency of the modulated signal and then subtracting the carrier frequency from it. In the demodula­ tion of PM, the demodulation process is done by finding the phase of the signal and then recovering m(t) . The maximum phase deviation in a PM system is given by

$$\Delta \phi _ { \max } = k _ { p } \max [ | m ( t ) | ] ,$$

and the maximum frequency deviation in an FM system is given by

$$\Delta f _ { \max } = k _ { f } \max [ | m ( t ) | ] .$$

--.

\_.\_

-

Figure 4.2 Frequency and phase modulations of square and sawtooth waves.

<!-- image -->

## Example 4.1.1

The message signal

is used to either frequency modulate or phase modulate the carrier Ac cos(2nfct). Find the modulated signal in each case.

Solution In PM, we have

$$\phi ( t ) = k _ { p } m ( t ) = k _ { p } a \cos ( 2 \pi f _ { m } t ) ,$$

and in FM, we have

$$\phi ( t ) = 2 \i k _ { f } \int _ { - \infty } ^ { t } m ( \tau ) \, d \tau = \frac { k _ { f } a } { f _ { m } } \sin ( 2 \i f _ { m } t ) .$$

Therefore, the modulated signals will be

By defining

and

we have

The parameters {3p and f31 are called the modulation indices of the PM and FM systems, respectively. ·

$$\begin{array} { r l } & { \, \text {the modulated signals will be} } \\ & { \quad u ( t ) = \begin{cases} A _ { c } \cos \left ( 2 \pi f _ { c } t + k _ { p } a \cos ( 2 \pi f _ { m } t ) \right ) , & \text {PM} } \\ A _ { c } \cos \left ( 2 \pi f _ { c } t + \frac { k _ { f } a } { f _ { m } } \sin ( 2 \pi f _ { n } t ) \right ) , & \text {FM} \end{cases} . } \end{array}$$

$$( 4 . 1 . 1 2 )$$

$$( 4 . 1 . 1 3 )$$

$$u ( t ) = \begin{cases} A _ { c } \cos \left ( 2 \pi f _ { c } t + \beta _ { p } \cos ( 2 \pi f _ { m } t ) \right ) , & \text {PM} \\ A _ { c } \cos \left ( 2 \pi f _ { c } t + \beta _ { f } \sin ( 2 \pi f _ { m } t ) \right ) , & \text {FM} \end{cases} .$$

We can extend the definition of the modulation index for a general nonsinusoidal signal m(t) as

$$\beta _ { p } = k _ { p } \max [ | m ( t ) | ] ;$$

$$\beta _ { f } = \frac { k _ { f } \max [ | m ( t ) | ] } { W } ,$$

where W denotes the bandwidth of the message signal m(t). In terms of the maximum phase and frequency deviation !l&lt;/Jmax and D.fmax ' we have

$$( 4 . 1 . 1 7 )$$

$$( 4 . 1 . 1 8 )$$

$$m ( t ) = a \cos ( 2 \pi f _ { m } t )$$

Narrowband Angle Modulation 2 · Consider an angle-modulation system in which the deviation constants kp and kt and the message signal m(t) are such that for all t, we have &lt;/&gt;(t) « 1 . Then we can use a simple approximation to expand u(t) in Equation (4. 1 . 1 ) as

$$\begin{array} { r l } { 4 . 1 . 1 ) a s } \\ { u ( t ) = A _ { c } \cos 2 \i f _ { c } t \cos \phi ( t ) - A _ { c } \sin 2 \i f _ { c } t \sin \phi ( t ) } \\ { \approx A _ { c } \cos 2 \i f _ { c } t - A _ { c } \phi ( t ) \sin 2 \i f _ { c } t , } \end{array}$$

where we have used the approximations cos &lt;/&gt; ( t) � 1 and sin &lt;/&gt; ( t) � &lt;/&gt; ( t) for &lt;/&gt; ( t) « 1 . Equation (4. 1 . 19) shows that in this case, the modulated signal is very similar to a con­ ventional AM signal given in Equation (3.2.5). The only difference is that the message signal m(t) is modulated on a sine carrier rather than a cosine carrier. The bandwidth of this signal is similar to the bandwidth of a conventional AM signal, which is twice the bandwidth of the message signal. Of course, this bandwidth is only an approximation of the real bandwidth of the FM signal. Phasor diagrams for this signal and the compara­ ble conventional AM signal are given in Figure 4.3. Compared to conventional AM, the narrowband angle-modulation scheme has far less amplitude variations. Of course, the angle-modulation system has constant amplitude and, hence, there should be no amplitude variations in the phasor-diagram representation of the system. These slight variations are due to the first-order approximation that we have used for the expansions of sin(&lt;/&gt;(t)) and cos(&lt;/&gt;(t)). As we will see later, the narrowband angle-modulation method does not pro­ vide better noise immunity than a conventional AM system. Therefore, narrowband angle modulation is seldom used in practice for communication purposes. However, these sys­ tems can be used as an intermediate stage for the generation of wideband angle-modulated signals, as we will discuss in Section 4.3.

)

<!-- image -->

2 Also known as low-index angle modulation.

Figure 4.3 Phasor diagrams for the conventional AM and narrowband angle modulation.

## 4.2 SPECTRAL CHARACTERISTICS OF ANGLE-MODULATED SIGNALS

Due to the inherent nonlinearity of angle-modulation systems, the precise characterization of their spectral properties, even for simple message signals, is mathematically intractable. Therefore, the derivation of the spectral characteristics of these signals usually involves the study of simple modulating signals and certain approximations. Then the results are generalized to the more complicated messages. We will study the spectral characteristics of an angle-modulated signal when the modulating signal is a sinusoidal signal.

## 4.2.1 Angle Modulation by a Sinusoidal Signal

Consider the case where the message signal is a sinusoidal signal (to be more precise, sine in PM and cosine in FM). As we have seen in Example 4. 1 . 1 , in this case for both FM and PM we have u(t) = Ac cos(2nfct + f3 sin21tfmt) , (4.2.1) where f3 is the modulation index that can be either /3p or [31, and in PM sin2nfmt is substituted by cos 2nfmt. Using Euler's relation, the modulated signal can be written as

(4.2.2) Since sin2nfmt is periodic with period Tm = the same is true for the complex expo­ Jm , nential signal

Therefore, it can be expanded in a Fourier-series representation. The Fourier-series coeffi­ cients are obtained from the integral

$$c _ { n } \quad & = \quad f _ { m } \int _ { 0 } ^ { \frac { 1 } { f _ { m } } } e ^ { j \beta \sin 2 \pi f _ { m } t } e ^ { - j n 2 \pi f _ { m } t } \, d t \\ & \stackrel { u = 2 \pi f _ { m } t } { = } \frac { 1 } { 2 \pi } \int _ { 0 } ^ { 2 \pi } e ^ { j ( \beta \sin u - n u ) } \, d u .$$

This latter expression is a well-known integral called the Bessel function of the first kind of order n and is denoted by ln (/3) . Therefore, we have the Fourier series for the complex exponential as

$$e ^ { j \beta \sin 2 \pi f _ { m } t } = \sum _ { n = - \infty } ^ { \infty } J _ { n } ( \beta ) e ^ { j 2 \pi n f _ { m } t } .$$

By substituting Equation (4.2.4) into Equation (4.2.2), we obtain

$$\begin{array} { r l r } & { \text {Equation (4.2.4) into Equation (4.2.2), we obtain } } \\ & { \quad u ( t ) = \text {Re} \left ( A _ { c } \sum _ { n = - \infty } ^ { \infty } J _ { n } ( \beta ) e ^ { j 2 \pi n f _ { m } t } e ^ { j 2 \pi f _ { c } t } \right ) } \\ & { = \sum _ { n = - \infty } ^ { \infty } A _ { c } J _ { n } ( \beta ) \cos \left ( 2 \pi ( f _ { c } + n f _ { m } ) t \right ) . } \end{array}$$

The preceding relation shows that, even in this very simple case where the modulating sig­ nal is a sinusoid of frequency fm, the angle-modulated signal contains all frequencies of the form fc + nfm for n = 0, ±1 , ±2, . . . . Therefore, the actual bandwidth of the modu­ lated signal is infinite. However, the amplitude of the sinusoidal components of frequencies fc ± nfm for large n is very small. Hence, we can define a finite effective bandwidth for the modulated signal. For small f3, we can use the approximation

$$( 4 . 2 . 6 )$$

Thus, for a small modulation index {3, only the first sideband corresponding to n = 1 is important. Also, we can easily verify the following symmetry properties of the Bessel function:

$$, \quad n \text { even} \quad , \quad n \text { even} \quad .$$

Plots of In ({3) for various values of n are given in Figure 4.4. Table 4. 1 shows the number of harmonics required to include 80%, 90%, and 98% of the total power of the FM signals, respectively.

Figure 4.4 Bessel functions for various values of n.

<!-- image -->

TABLE 4.1 REQUIRED NUMBER OF HARMONICS IN FM

|   Power (%) | fJ = 0.5   |   fJ = I |   fJ = 2 |   fJ = 5 |   fJ = 8 | fJ = 10   |   fJ = 15 |
|-------------|------------|----------|----------|----------|----------|-----------|-----------|
|          80 |            |          |        2 |        4 |        7 | 9         |        14 |
|          90 |            |          |        2 |        5 |        8 | 10        |        15 |
|          98 |            |        2 |        3 |        6 |        9 | 1 1       |        16 |

## Example 4.2.1

Let the carrier be given by c(t) = 10cos(2rcfct), and let the message signal be cos(20rct). Further assume that the message is used to frequency modulate the carrier with k 1 = 50. Find the expression for the modulated signal and determine how many harmonics should be selected to contain 99% of the modulated signal power.

Solution The power content of the carrier signal is given by

$$P _ { c } = \frac { A _ { c } ^ { 2 } } { 2 } = \frac { 1 0 0 } { 2 } = 5 0 . \tag* { ( 4 . 2 . 8 ) }$$

The modulated signal is represented by

$$u ( t ) & = 1 0 \cos \left ( 2 \pi f _ { c } t + 2 \pi k _ { f } \int _ { - \infty } ^ { t } \cos ( 2 0 \pi \tau ) \, d \tau \right ) \\ & = 1 0 \cos \left ( 2 \pi f _ { c } t + \frac { 5 0 } { 1 0 } \sin ( 2 0 \pi t ) \right ) \\ & = 1 0 \cos ( 2 \pi f _ { c } t + 5 \sin ( 2 0 \pi t ) ) .$$

The modulation index is given by Equation (4. 1 . 16) as

$$\beta = k _ { f } \frac { \max [ | m ( t ) | ] } { f _ { m } } = 5 ; \quad ( 4 . 2 . 1 0 )$$

therefore, the FM-modulated signal is

The frequency content of the modulated signal is concentrated at frequencies of the form fc + lOn for various n. To make sure that at least 99% of the total power is within the effective bandwidth, we must choose a k large enough such that

$$\text {FM-modulated signal is} \\ \quad \mu ( t ) = \sum _ { n = - \infty } ^ { \infty } A _ { c } J _ { n } ( \beta ) \cos \left ( 2 \pi ( f _ { c } + n f _ { m } ) t \right ) \\ \quad = \sum _ { n = - \infty } ^ { \infty } 1 0 J _ { n } ( 5 ) \cos \left ( 2 \pi ( f _ { c } + 1 0 n ) t \right ) .$$

$$\text {choose a } k \text { large enough such that} \\ \sum _ { n = - k } ^ { n = k } \frac { 1 0 0 J _ { n } ^ { 2 } ( 5 ) } { 2 } \geq 0 . 9 9 \times 5 0 .$$

This is a nonlinear equation and its solution (fork) can be found by trial-and-error and by using tables of the Bessel functions. In finding the solution to this equation, we must employ the symmetry properties of the Bessel function given in Equation (4.2.7). Using these properties, we have

$$( 4 . 2 . 1 3 )$$

Starting with small values of k and increasing it, we see that the smallest value of k for which the left-hand side exceeds the right-hand side is k = 6. Therefore, taking frequencies fc ± lOk for 0 ::S k ::S 6 guarantees that 99% of the power of the modulated signal has been included and only 1 % has been left out. This means that if the modulated signal is passed through au ideal bandpass filter centered at fc with a bandwidth of at least 120 Hz, only 1 % of the signal power will be eliminated. This gives us a practical way to define the effective bandwidth of the angle-modulated signal as 120 Hz. Figure 4.5 shows the frequencies present in the effective bandwidth of the modulated signal. ·

Figure 4.5 The harmonics present inside the effective bandwidth of Example 4.2. 1 .

<!-- image -->

In general, the effective bandwidth of an angle-modulated signal, which contains at least 98% of the signal power, is given by the relation

$$B _ { c } & = 2 ( \beta + 1 ) f _ { m } , & ( 4 . 2 . 1 4 )$$

where fJ is the modulation index and f m is the frequency of the sinusoidal message signal. It is instructive to study the effect of the amplitude and frequency of the sinusoidal message signal on the bandwidth and the number of harmonics in the modulated signal. Let the message signal be given by

$$m ( t ) = a \cos ( 2 \i f _ { m } t ) . & & ( 4 . 2 . 1 5 )$$

Using Equations (4.2.14), (4. 1 . 12), and (4. 1 . 13), the bandwidth 3 of the modulated signal is given by

$$( 4 . 2 . 1 6 )$$

$$, \begin{array} { l } { P M } \\ { F M } \end{array} . \quad \begin{array} { l } { ( 4 . 2 . 1 7 ) } \end{array}$$

The preceding relation shows that increasing a, the amplitude of the modulating signal, in PM and FM has almost the same effect on increasing the bandwidth Be. On the other hand, increasing fm, the frequency of the message signal, has a more profound effect in increasing the bandwidth of a PM signal as compared to an FM signal. In both PM and FM, the bandwidth Be increases by increasing fm; but in PM, this increase is a proportional increase, and in FM, this is only an additive increase which usually (for large {J) is not

or

Figure 4.6 The effect of doubling the bandwidth (frequency) of the message in FM and PM.

<!-- image -->

$$M _ { c } = 2 \left ( \lfloor \beta \rfloor + 1 \right ) + 1 = 2 \lfloor \beta \rfloor + 3 = \begin{cases} 2 \left \lfloor k _ { p } a \right \rfloor + 3 , & \text {PM} \\ 2 \left \lfloor \frac { k _ { f } a } { f _ { m } } \right \rfloor + 3 , & \text {FM} \end{cases} .$$

In both cases, increasing the amplitude a increases the number of harmonics in the band­ width of the modulated signal. However, increasing fm has no effect on the number of har­ monics in the bandwidth of the PM signal, and it almost linearly decreases the number of harmonics in the FM signal. This explains the relative insensitivity of the FM-signal band­ width to the message frequency. First, increasing fm decreases the number of harmonics in the bandwidth, and at the same time, it increases the spacing between the harmonics. The net effect is a slight increase in the bandwidth. In PM, however, the number of harmonics remains constant and only the spacing between them increases. Therefore, the net effect is a linear increase in bandwidth. Figure 4.6 shows the effect of increasing the frequency of the message in both FM and PM.

## 4.2.2 Angle Modulation by an Arbitrary Message Signal

The spectral characteristics of an angle-modulated signal for a general message signal m(t) is quite involved due to the nonlinear nature of the modulation process. However, there exists an approximate relation for the effective bandwidth of the modulated signal. This is known as Carson's rule and is given by

$$B _ { c } = 2 ( \beta + 1 ) W , & & ( 4 . 2 . 1 9 )$$

where f3 is the modulation index defined as

and W is the bandwidth of the message signal m(t) . Since wideband FM has a f3 with a value that is usually around 5 or more, the bandwidth of an angle-modulated signal is much greater than the bandwidth of various amplitude-modulation schemes. This bandwidth is either W (in single sideband) or 2W (in double-sideband (DSB) or conventional AM).

## Example 4.2.2

$$\beta = \begin{cases} k _ { p } \max [ | m ( t ) | ] , & \text {PM} \\ \frac { k _ { f } \max [ | m ( t ) | ] } { W } , & \text {FM} \end{cases} , \quad ( 4 . 2 . 2 0 )$$

Assuming that m(t) = 10 sinc(l04t), determine the transmission bandwidth of an FM­ modulated signal with k 1 = 4000.

Solution For FM, we have Be = 2(f3 + l )W. To find W, we have to find the spectrum of m(t). We have M(f) = 10-3rrc10-4 f), which shows that m(t) has a bandwidth of 5000 Hz. Since the maximum amplitude of m(t) is 10, we have

$$\beta = \frac { k _ { f } \max [ | m ( t ) | ] } { W } = \frac { 4 0 0 0 \times 1 0 } { 5 0 0 0 } = 8$$

$$B _ { c } = 2 ( 8 + 1 ) \times 5 0 0 0 = 9 0 , 0 0 0 \, \text {Hz} = 9 0 \, \text {kHz} .$$

## 4.3 IMPLEMENTATION OF ANGLE MODULATORS AND DEMODULATORS

Any modulation and demodulation process involves the generation of new frequencies that were not present in the input signal. This is true for both amplitude- and angle-modulation systems. Thus, consider a modulator system with the message signal m(t) as the input and with the modulated signal u(t) as the output; this system has frequencies in its output that were not present in the input. Therefore, a modulator (and demodulator) cannot be modeled as a linear time-invariant (LTI) system, because an LTI system cannot produce any frequency components in the output that are not present in the input signal.

Angle Modulators. Angle modulators are generally time-varying and nonlinear systems. One method for directly generating an FM signal is to design an oscillator whose frequency changes with the input voltage. When the input voltage is zero, the oscillator generates a sinusoid with frequency fc ; when the input voltage changes, this frequency changes accordingly. There are two approaches to designing such an oscillator, usually called a VCO or voltage-controlled oscillator. One approach is to use a varactor diode. A varactor diode is a capacitor whose capacitance changes with the applied voltage. There­ fore, if this capacitor is used in the tuned circuit of the oscillator and the message signal is applied to it, the frequency of the tuned circuit and the oscillator will change in accordance

and with the message signal. Let us assume that the inductance of the inductor in the tuned circuit of Figure 4. 7 is Lo and the capacitance of the varactor diode is given by

Figure 4.7 Varactor-diode implementation of an angle modulator.

<!-- image -->

When m (t) = 0, the frequency of the tuned circuit is given by fc = In general, �. 2TC LoCo for nonzero m(t) , we have

Assuming that

$$C ( t ) = C _ { 0 } + k _ { 0 } m ( t ) . & & ( 4 . 3 . 1 ) \\ \intertext { C ( t ) = C _ { 0 } + k _ { 0 } m ( t ) . } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d c o u t i s g i v e b y f = 1 } \intertext { c o f t h e t u n e d$$

::;

$$f _ { i } ( t ) & = \frac { 1 } { \pi \sqrt { L _ { 0 } ( C _ { 0 } + k _ { 0 } m ( t ) ) } } \\ & = \frac { 1 } { 2 \pi \sqrt { L _ { 0 } C _ { 0 } } } \frac { 1 } { \sqrt { 1 + \frac { k _ { 0 } } { C _ { 0 } } m ( t ) } } \\ & = f _ { c } \frac { 1 } { \sqrt { 1 + \frac { k _ { 0 } } { C _ { 0 } } m ( t ) } } .$$

and using the approximations

and

we obtain

Hence,

$$( 4 . 3 . 3 )$$

$$\frac { 1 } { 1 + \epsilon } \approx 1 - \epsilon , & & ( 4 . 3 . 4 )$$

$$\frac { 1 } { \sqrt { 1 + \epsilon } } \approx 1 - \frac { \epsilon } { 2 } .$$

which is the relation for a frequency-modulated signal.

$$f _ { i } ( t ) \approx f _ { c } \left ( 1 - \frac { k _ { 0 } } { 2 C _ { 0 } } m ( t ) \right ) ,$$

A second approach for generating an FM signal is to use a reactance tube. In reactance-tube implementation, an inductor whose inductance varies with the applied volt­ age is employed; the analysis is very similar to the analysis presented for the varactor

$$\epsilon = \frac { k _ { 0 } } { C _ { 0 } } m ( t ) \ll 1$$

Figure 4.8 Generation of a narrowband angle-modulated signal.

<!-- image -->

diode. Although we described these methods for the generation of FM signals, basically the same methods can be applied for the generation of PM signals (see Figure 4.1), due to the close relation between FM and PM signals.

Another approach for generating an angle-modulated signal is to generate a nar­ rowband angle-modulated signal and then change it to a wideband signal. This method is usually known as the indirect method for the generation of FM and PM signals. Due to the similarity of conventional AM signals, the generation of narrowband angle-modulated sig­ nals is straightforward. In fact, any modulator for conventional AM generation can be eas­ ily modified to generate a narrowband angle-modulated signal. Figure 4.8 shows the block diagram of a narrowband angle modulator. Next, we use the narrowband angle-modulated signal to generate a wideband angle-modulated signal. Figure 4.9 shows the block diagram of such a system. The first stage of this system is to create a narrowband angle modula­ tor, such as the one shown in Figure 4.8. The narrowband angle-modulated signal enters a frequency multiplier which multiplies the instantaneous frequency of the input by some constant n. This is usually done by applying the input signal to a nonlinear element and then passing its output through a bandpass filter tuned to the desired central frequency. If the narrowband modulated signal is represented by

$$u _ { n } ( t ) = A _ { c } \cos ( 2 \i f _ { c } t + \phi ( t ) ) ,$$

--�

Figure 4.9 Indirect generation of angle-modulated signals.

<!-- image -->

sh \_ ift

�-

\_�

Ac cos 2n f ct

f w the output of the frequency multiplier (which is the output of the bandpass filter) is given by

$$y ( t ) = A _ { c } \cos ( 2 \i n f _ { c } t + n \phi ( t ) ) .$$

In general, this is a wideband angle-modulated signal. However, there is no guarantee that the carrier frequency of this signal, nfc. will be the desired carrier frequency. In the last stage, the modulator performs an up/down conversion to shift the modulated signal to the desired center frequency. This stage consists of a mixer and a bandpass filter. If the fre­ quency of the local oscillator of the mixer is Ao and we are using a down converter, the final wideband angle-modulated signal is given by

$$u ( t ) = A _ { c } \cos \left ( 2 \pi ( n f _ { c } - f _ { \text {LO} } ) t + n \phi ( t ) \right ) .$$

Since we can freely choose n and Ao. we can generate any modulation index at any desired carrier frequency using this method.

Angle Demodulators. FM demodulators are implemented by generating an AM signal, whose amplitude is proportional to the instantaneous frequency of the FM signal, and then using an AM demodulator to recover the message signal. To implement the first step, i.e., to transform the FM signal into an AM signal, it is enough to pass the FM signal through an LTI system, whose frequency response is approximately a straight line in the frequency band of the FM signal. If the frequency response of such a system is given by

$$| H ( f ) | = V _ { 0 } + k ( f - f _ { c } ) \quad \text { for } | f - f _ { c } | < \frac { B _ { c } } { 2 }$$

and if the input to the system is

then the output will be the signal

$$\int t o t o t h e s y s t e m i s \\ u ( t ) = A _ { c } \cos \left ( 2 \pi f _ { c } t + 2 \pi k _ { f } \int _ { - \infty } ^ { t } m ( \tau ) \, d \tau \right ) , \\ \int t o t h e s y s t e m i s \\ \int t o t h e s y s t e m i s$$

The next step is to demodulate this signal to obtain AcCVo + kk1m(t)), from which th1 message m (t) can be recovered. Figure 4. 10 shows a block diagram of these two steps.

$$\text {then the output will be the signal} \\ v _ { o } ( t ) = A _ { c } ( V _ { 0 } + k k _ { f } m ( t ) ) \cos \left ( 2 \pi f _ { c } t + 2 \pi k _ { f } \int _ { - \infty } ^ { t } m ( \tau ) \, d \tau \right ) .$$

Many circuits can be used to implement the first stage of an FM demodulator, i.e. FM to AM conversion. One such candidate is a simple differentiator with

$$| H ( f ) | = 2 \i f . & & ( 4 . 3 . 1 2$$

-, Another candidate is the rising half of the frequency characteristics of a tuned circuit, as shown in Figure 4. 1 1 . Such a circuit can be easily implemented, but usually the linear region of the frequency characteristic may not be wide enough. To obtain linear charac­ teristics over a wide range of frequencies, usually two circuits tuned at two frequencies Ji and h are connected in a configuration, which is known as a balanced discrimina­ tor. A balanced discriminator with the corresponding frequency characteristics is shown in Figure 4. 12.

<!-- image -->

f Figure 4.11 A tuned circuit used in an FM demodulator.

<!-- image -->

These FM-demodulation methods, which transform the FM signal into an AM sig­ nal, have a bandwidth equal to the channel bandwidth Be occupied by the FM signal. Consequently, the noise that is passed by the demodulator is the noise contained within Be.

A different approach to FM-signal demodulation is to use feedback in the FM demod­ ulator to narrow the bandwidth of the FM detector and, as will be seen in Chapter 6, to reduce the noise power at the output of the demodulator. Figure 4. 13 illustrates such a sys­ tem. In this figure, the FM discriminator is placed in the feedback branch of a feedback system that employs a VCO path.

The bandwidth of the discriminator and the subsequent lowpass filter are designed to match the bandwidth of the message signal m(t) . The output of the lowpass filter is the desired message signal. This type of FM demodulator is called an FM demodulator with feedback (FMFB). An alternative to the FMFB demodulator is the use of a phase-locked loop (PLL), as shown in Figure 4.14 (PLLs are studied in detail in Section 8.8.1).

The input to the PLL is the angle-modulated signal (we will neglect the presence of noise in this discussion)

$$u ( t ) & = A _ { c } \cos [ 2 \i f _ { c } t + \phi ( t ) ] , & ( 4 . 3 . 1 3 )$$

$$\phi ( t ) = 2 \i k _ { f } \int _ { - \infty } ^ { t } m ( \tau ) \, d \tau .$$

The VCO generates a sinusoid of a fixed frequency; in this case, it generates the carrier frequency fe, in the absence of an input control voltage.

Now, suppose that the control voltage to the VCO is the loop filter's output, denoted as v(t) . Then, the instantaneous frequency of the VCO is

$$f _ { v } ( t ) = f _ { c } + k _ { v } v ( t ) , & & ( 4 . 3 . 1 5 )$$

where, for FM,

<!-- image -->

--l�

Figure 4.14 Block diagram of a PLL-FM demodulator.

<!-- image -->

Figure 4.13 Block diagram of an FMFB demodulator.

<!-- image -->

where kv is a deviation constant with units of Hz/Y. Consequently, the VCO output may be expressed as

where

$$y _ { v } ( t ) = A _ { v } \sin [ 2 \i f _ { c } t + \phi _ { v } ( t ) ] , & & ( 4 . 3 . 1 6 )$$

$$\phi _ { v } ( t ) = 2 \i k _ { v } \, \int _ { 0 } ^ { t } v ( \tau ) \, d \tau .$$

The phase comparator is basically a multiplier and a filter that rejects the signal component centered at 2fc · Hence, its output may be expressed as

$$e ( t ) = \frac { 1 } { 2 } A _ { v } A _ { c } \sin [ \phi ( t ) - \phi _ { v } ( t ) ] ,$$

where the difference &lt;/&gt;(t) - &lt;f&gt;v(t) = ¢;(t) constitutes the phase error. The signal e(t) is the input to the loop filter.

Let us assume that the PLL is in lock position, so the phase error is small. Then,

$$\sin [ \phi ( t ) - \phi _ { v } ( t ) ] \approx \phi ( t ) - \phi _ { v } ( t ) = \phi _ { e } ( t )$$

under this condition, so we may deal with the linearized model of the PLL, shown in Figure 4. 15.

..\_

\_

Figure 4.15 Linearized PLL.

<!-- image -->

We may express the phase error as

$$\phi _ { e } ( t ) = \phi ( t ) - 2 \i k _ { v } \, \int _ { 0 } ^ { t } \upsilon ( \tau ) \, d \tau ,$$

or equivalently, either as

$$\frac { d } { d t } \phi _ { e } ( t ) + 2 \i k _ { v } \upsilon ( t ) = \frac { d } { d t } \phi ( t ) & & ( 4 . 3 . 2 1 )$$

$$\frac { d } { d t } \phi _ { e } ( t ) + 2 \pi k _ { v } \int _ { 0 } ^ { \infty } \phi _ { e } ( \tau ) g ( t - \tau ) \, d \tau = \frac { d } { d t } \phi ( t ) .$$

or as

The Fourier transform of the integro-differential equation in Equation ( 4.3.22) is

$$( j 2 \i f ) \Phi _ { e } ( f ) + 2 \i k _ { v } \Phi _ { e } ( f ) G ( f ) = ( j 2 \i f ) \Phi ( f ) ;$$

$$\Phi _ { e } ( f ) = \frac { 1 } { 1 + \left ( \frac { k _ { v } } { j f } \right ) G ( f ) } \Phi ( f ) .$$

hence,

The corresponding equation for the control voltage to the VCO is

$$V ( f ) & = \Phi _ { e } ( f ) G ( f ) \\ & = \frac { G ( f ) } { 1 + \left ( \frac { k _ { n } } { j f } \right ) } \frac { } { G ( f ) } \Phi ( f ) .$$

$$\left | k _ { v } \frac { G ( f ) } { j f } \right | \gg 1$$

Now, suppose that we design G(f) such that

in the frequency band \fl &lt; W of the message signal. Then, from Equation (4.3.25), we have

or equivalently,

$$V ( f ) = \frac { j 2 \i f } { 2 \i k _ { v } } \Phi ( f ) , \quad \ \ ( 4 . 3 . 2 7 )$$

$$\upsilon ( t ) & = \frac { 1 } { 2 \i k _ { v } } \frac { d } { d t } \phi ( t ) \\ & = \frac { k _ { f } } { k _ { v } } m ( t ) .$$

Since the control voltage of the VCO is proportional to the message signal, v(t) is the demodulated signal.

We observe that the output of the loop filter with the frequency response G(f) i� the desired message signal. Hence, the bandwidth of G (f) should be the same as the bandwidth W of the message signal. Consequently, the noise at the output of the loop filter is also limited to the bandwidth W. On the other hand, the output from the VCO is a wideband FM signal with an instantaneous frequency that follows the instantaneous frequency of the received FM signal.

The major benefit of using feedback in FM-signal demodulation is to reduce the threshold effect that occurs when the input signal-to-noise-ratio to the FM demodulator drops below a critical value. The threshold effect is treated in Chapter 6.

## 4.4 FM RADIO BROADCASTING

Commercial FM radio broadcasting utilizes the frequency band 88-108 MHz for the trans­ mission of voice and music signals. The carrier frequencies are separated by 200 kHz and the peak frequency deviation is fixed at 75 kHz. Preemphasis is generally used, as described in Chapter 6, to improve the demodulator performance in the presence of noise in the received signal.

The receiver most commonly used in FM radio broadcasting is a superheterodyne type. The block diagram of such a receiver is shown in Figure 4. 16.

As in AM radio reception, common tuning between the RF amplifier and the local oscillator allows the mixer to bring all FM radio signals to a common IF bandwidth of 200 kHz, centered at fw = 10.7 MHz. Since the message signal m(t) is embedded in the frequency of the carrier, any amplitude variations in the received signal are a result of

Figure 4.16 Block diagram of a superheterodyne FM radio receiver.

<!-- image -->

i

additive noise and interference. The amplitude limiter removes any amplitude variations in the received signal at the output of the IF amplifier by hardlimiting the signal amplitude. A bandpass filter, which is centered at /IF = 10.7 MHz with a bandwidth of 200 kHz, is included in the limiter to remove higher-order frequency components introduced by the nonlinearity inherent in the hard limiter.

A balanced frequency discriminator is used for frequency demodulation. The result­ ing message signal is then passed to the audio-frequency amplifier, which performs the functions of deemphasis and amplification. The output of the audio amplifier is further fil­ tered by a lowpass filter to remove out-of-band noise, and this output is used to drive a loudspeaker.

FM Stereo Broadcasting. Many FM radio stations transmit music programs in stereo by using the outputs of two microphones placed on two different parts of the stage. Figure 4.17 shows a block diagram of an FM stereo transmitter. The signals from the left and right microphones, m1 (t) and mr(t) , are added and subtracted as shown. The sum signal m1(t) + mr(t) is left unchanged and occupies the frequency band 0-15 kHz. The difference signal m1 (t) -mr(t) is used to AM modulate (DSB-SC) a 38-kHz carrier that is generated from a 19-kHz oscillator. A pilot tone at the frequency of 19 kHz is added to the signal for the purpose of demodulating the DSB-SC AM signal. We place the pilot tone at 19 kHz instead of 38 kHz because the pilot is more easily separated from the composite signal at the receiver. The combined signal is used to frequency modulate a carr ier.

By configuring the baseband signal as an FDM signal, a monophonic FM receiver can recover the sum signal m1 (t) + mr(t) by using a conventional FM demodulator. Hence,

-.i FM stereo broadcasting is compatible with conventional FM. In addition, the resulting FM signal does not exceed the allocated 200-kHz bandwidth.

Figure 4.17 FM stereo transmitter and signal spacing.

<!-- image -->

Fignre 4.18 FM-stereo receiver.

<!-- image -->

The FM demodulator for FM stereo is basically the same as a conventional FM demodulator down to the limiter/discriminator. Thus, the received signal is converted to baseband. Following the discriminator, the baseband message signal is separated into the two signals, m1(t) + mr(t) and m1(t) - mr(t), and passed through de-emphasis filters, as shown in Figure 4.18. The difference signal is obtained from the DSB-SC signal via a syn­ chronous demodulator using the pilot tone. By taking the sum and difference of the two composite signals, we recover the two signals, m1(t) and mr(t) . These audio signals are amplified by audio-band amplifiers, and the two outputs drive dual loudspeakers. As indi­ cated, an FM receiver that is not configured to receive the FM stereo sees only the baseband signal m1(t) + mr(t) in the frequency range 0-15 kHz. Thus, it produces a monophonic output signal that consists of the sum of the signals at the two microphones.

## 4.5 SUMMARY AND FURTHER READING

This chapter covered frequency modulation (FM) and phase modulation (PM) for analog signal transmission. The spectral characteristics of FM and PM signals were described, as well as their bandwidth occupancy. The implementation of FM and PM modulators and demodulators was also covered. In the final topic of this chapter, we described the use of FM in radio broadcasting.

As in the case of amplitude modulation, angle modulation (FM and PM) is treated in numerous books on communication systems, including those that were previously cited in Section 3.6.

I

'

I

## PROBLEMS

- 4.1 The message signal m(t) = 10 sinc(400t) frequency modulates the carrier c(t) = 100 cos 2nfct. The modulation index is 6.
1. Write an expression for the modulated signal u(t).
2. What is the maximum frequency deviation of the modulated signal?
3. What is the power content of the modulated signal?
4. Find the bandwidth of the modulated signal.
6. Q ; signal m(t) is shown in Figure P-4.2; this signal is used once to frequency modulate a carrier and once to phase modulate the same carrier.

<!-- image -->

-1 ------------

....

.

���

Figure P-4.2

1. Find a relation between kp and k f such that the maximum phase of the modu­ lated signals in both cases are equal.
2. If kp = fd = 1 , what is the maximum instantaneous frequency in each case? " iLt-
- 4.3 Determine the in-phase and quadrature components as well as the envelope and the phase of FM- and PM-modulated signals.
- 4.4 An angle-modulated signal has the form

$$u ( t ) = 1 0 0 \cos \left [ 2 \pi f _ { c } t + 4 \sin 2 0 0 0 \pi t \right ] ,$$

where fc = 10 MHz.

1. Determine the average transmitted power.
2. Determine the peak-phase deviation.
3. Determine the peak-frequency deviation.
4. Is this an FM or a PM signal? Explain.
- 4.5 Find the smallest value of the modulation index in an FM system that guarantees that all the modulated-signal power is contained in the sidebands and no power is transmitted at the carrier frequency when the modulating signal is a sinusoid.

- 4.6 To generate wideband FM, we can first generate a narrowband FM signal, and then use frequency multiplication to spread the signal bandwidth. Figure P-4.6 illustrates such a scheme, which is called an Armstrong-type FM modulator. The narrowband FM signal has a maximum angular deviation of 0.10 radians to keep distortion under control.
1. If the message signal has a bandwidth of 15 kHz and the output frequency from the oscillator is 100 kHz, determine the frequency multiplication that is neces­ sary to generate an FM signal at a carrier frequency of fc = 104 MHz and a frequency deviation of f = 75 kHz.
2. If the carrier frequency for the wideband FM signal is to be within ±2 Hz, deter­ mine the maximum allowable drift of the I 00 kHz oscillator.

<!-- image -->

J o = lOO kHz

Figure P·4.6 Armstrong-type FM modulator.

- 4.7 Determine the amplitude and phase of the various frequency components of a PM signal with kp = 1 and with m(t) a periodic signal given by

in one period.

- 4.8 An FM signal is given as

$$u ( t ) = 1 0 0 \cos \left [ 2 \i f _ { c } t + 1 0 0 \int _ { - \infty } ^ { t } m \left ( \tau \right ) d \tau \right ] ,$$

where m(t) is shown in Figure P-4.8.

1. Sketch the instantaneous frequency as a function of time.
2. Determine the peak-frequency deviation.

$$m ( t ) = \begin{cases} & 1 , \quad 0 \leq t < \frac { T _ { m } } { 2 } \\ & - 1 , \quad \frac { T _ { m } } { 2 } \leq t \leq T _ { m } \end{cases}$$

f l

,

<!-- image -->

-5

Figure P-4.8

- 4.9 The carrier c(t) = 100 cos 2nlet is frequency modulated by the signal m(t) = 5 cos 20,000nt, where le = 10 8 Hz. The peak-frequency deviation is 20 kHz.
1. Determine the amplitude and frequency of all signal components that have a power level of at least 10% of the power of the unmodulated carrier component.
2. From Carson's rule, determine the approximate bandwidth of the FM signal.
- 4.10 The carrier c(t) = A cos 2nl0 6 t is angle modulated (PM or FM) by the sinu­ soid signal m(t) = 2 cos 2000nt. The deviation constants are kp = 1 .5 rad/V and k f = 3000 HzN.
1. Determine f3t and f3p·
2. Determine the bandwidth in each case using Carson's rule.
3. Plot the spectrum of the modulated signal in each case. (Plot only those fre­ quency components that lie within the bandwidth derived in Part 2.)
4. If the amplitude of m(t) is decreased by a factor of 2, how would your answers to Parts 1-3 change?
5. If the frequency of m ( t) is increased by a factor of 2, how would your answers to Parts 1-3 change?
- 4.11 The carrier c(t) = 100cos 2nlet is phase modulated by the signal m(t) = 5 cos 2000nt. The PM signal has a peak-phase deviation of n/2. The carrier fre­ quency is le = 10 8 Hz.
1. Determine the magnitude spectrum of the sinusoidal components and sketch the results.
2. Using Carson's rule, determine the approximate bandwidth of the PM signal and compare the result with the analytical result in Part 1 .

- 4.12 An angle-modulated signal has the form

$$u ( t ) = 1 0 0 \cos \left [ 2 \pi f _ { c } t + 4 \sin 2 \pi f _ { m } t \right ] ,$$

where fc = 10 MHz and f m = 1000 Hz.

1. Assuming that this is an FM signal, determine the modulation index and the transmitted-signal bandwidth.
2. Repeat Part I if f m is doubled.
3. Assuming that this is a PM signal, determine the modulation index and the transmitted-signal bandwidth.
4. Repeat Part 3 if fm is doubled.
- 4.13 It is easy to demonstrate that amplitude modulation satisfies the superposition princi­ ple, whereas angle modulation does not. To be specific, let m1 (t) and m2(t) represent two message signals and let u1 (t) and u2 (t) represent the corresponding modulated versions.
1. Show that when the combined message signal m 1 (t) + m2(t) DSB modulates a carrier Ac cos 2n Jct, the result is the sum of the two DSB amplitude-modulated signals u1 (t) + u2 (t) .
2. Show that if m1 (t) + m2(t) frequency modulates a carrier, the modulated signal is not equal to u1 (t) + u2 (t) .
- 4.14 An FM discriminator is shown in Figure P-4. 14. The envelope detector is assumed to be ideal and has an infinite input impedance. Select the values for L and C if the discriminator is to be used to demodulate an FM signal with a carrier fc = 80 MHz and a peak frequency deviation of 6 MHz.
- 4.15 An angle-modulated signal is given as

<!-- image -->

$$u ( t ) = 1 0 0 \cos \left [ 2 0 0 0 \i t + \phi ( t ) \right ] ,$$

where (a) &lt;f&gt;(t) = 5 sin 20nt and (b) &lt;/&gt;(t) = 5 cos 20nt. Determine and sketch the amplitude and phase spectra for (a) and (b), and compare the results.

- 4.16 The message signal m(t) into an FM modulator with a peak frequency deviation fd = 25 HzN is shown in Figure P-4. 16. Plot the frequency deviation in Hz and the phase deviation in radians.
- 4.17 A message signal m(t) has a bandwidth of 10 kHz and a peak magnitude jm(t) J of 1 volt. Estimate the bandwidth of the signal u(t) obtained when m(t) frequency modulates a carrier with a peak-frequency deviation of (a) fd = 10 HzN, (b) 100 HzN, and ( c) 1000 HzN.
- 4.18 The modulating signal that is the input into an FM modulator is

<!-- image -->

$$m ( t ) = 1 0 \cos 1 6 \i t .$$

The output of the FM modulator is

$$u ( t ) = 1 0 \cos \left [ 4 0 0 0 \pi t + 2 \i k _ { f } \int _ { - \infty } ^ { t } m \left ( \tau \right ) d \tau \right ] ,$$

where k f = 10. (See Figure P-4. 18.) If the output of the FM modulator is passed through an ideal BPF centered at Jc = 2000 with a bandwidth of 62 Hz, determine the power of the frequency components at the output of the filter. What percentage of the transmitter power appears at the output of the BPF?

Figure P-4.18

<!-- image -->

- 4.19 The message signal m1 (t) is shown in Figure P-4.19 and the message signal m2(t) = sinc(2 x 104t) volts.

<!-- image -->

t(sec ) Figure P-4.19

1. If m1 (t) is frequency modulated on a carrier with frequency 106 Hz and a frequency-deviation constant (k 1) equal to 5 HzN, what is the maximum instan­ taneous frequency of the modulated signal?
2. If m1 (t) is phase modulated with a phase-deviation constant kp = 3 radN, what is the maximum instantaneous frequency of the modulated signal? What is the minimum instantaneous frequency of the modulated signal?
3. If m2 (t) is frequency modulated with k1 = 103 HzN, what is the maximum instantaneous frequency of the modulated signal? What is the bandwidth of the modulated signal?
- 4.20 A superheterodyne FM receiver operates in the frequency range of 88-108 MHz. The IF and local-oscillator frequencies are chosen such that /IF &lt; Ao. We require that the image frequency f; fall outside of the 88-108 MHz region. Determine the minimum required fw and the range of variation in Ao.

## COMPUTER PROBLEMS

## 4.1 Frequency Modulation

The message signal

:

:

$$m ( t ) = \begin{cases} 1 & 0 \leq t < t _ { 0 } / 3 \\ - 2 & t _ { 0 } / 3 \leq t < 2 t _ { 0 } / 3 \\ 0 & \text {otherwise} \end{cases}$$

frequency modulates the carrier c(t) = cos 2nfct, where fc = 200 Hz and to = 0. 15 sec. The frequency-deviation constant is k I = 50. Therefore, the frequency­ modulated signal is

$$u ( t ) = \cos \left ( 2 \pi f _ { c } t + 2 \pi k _ { f } \int _ { - \infty } ^ { t } m ( \tau ) \, d \tau \right ) .$$

1. Plot the message signal m(t) and its integral on two separate graphs. The sam­ pling interval is ts = 0.0001 .

2. Plot the FM signal u(t).
3. Use MATLAB's Fourier-transform routine to compute and plot the spectra of m(t) and u(t) on separate plots.
4. Suppose we define the bandwidth W of m(t) as the width of the main lobe of its spectrum. Determine the modulation index fJ and the modulation-signal bandwidth Be using Carson's rule.

## 4.2 Frequency Modulation

The message signal

frequency modulates the carrier c(t) = cos(2rclet), when le = 250 Hz and to = 0. 1 . The frequency-deviation constant is k 1 = 100. Therefore, the frequency-modulated signal is

$$m ( t ) = \begin{cases} \sin c ( 1 0 0 t ) & | t | \leq t _ { 0 } \\ 0 & \text {otherwise} \end{cases}$$

$$u ( t ) = \cos \left ( 2 \pi f _ { c } t + 2 \pi k _ { f } \int _ { - \infty } ^ { t } m ( \tau ) \, d \tau \right ) .$$

1. Plot the message signal and its integral on two separate graphs. The sampling interval is ts = 0.0001.
2. Plot the FM signal u(t).
3. Use MATLAB's Fourier-transform routine to compute and plot the spectra of m(t) and u(t) on separate graphs.
4. Demodulate the FM signal u(t) to obtain the message signal and compare the result with the original message signal. The FM signal can be demodulated by first finding the phase of u (t), i.e., the integral of m(t), which can be differenti­ ated and divided by 2rck1 to yield m(t). Use MATLAB function unwrap . m to undo the effect of 2rc-phase foldings. Comment on how well the demodulated message signal matches the original message signal m(t) .

## 4.3 Frequency Modulation

The message signal

$$m ( t ) = \begin{cases} \ t & 0 \leq t < 1 \\ - t + 2 & 1 \leq t < 2 \\ 0 & \text {otherwise} \end{cases}$$

frequency modulates the carrier c(t) = cos(2rclet), when le frequency-deviation constant is k f = 25. 1000 Hz. The

1. Plot the message signal and its integral on two separate graphs.
2. Plot the FM signal

$$u ( t ) = \cos \left ( 2 \pi f _ { c } t + 2 \pi k _ { f } \int _ { - \infty } ^ { t } m ( \tau ) \, d \tau \right ) .$$

3. Use MATLAB's Fourier-transform routine to compute and plot the spectra of m(t) and u(t) on separate graphs.
4. Determine the modulation index, the bandwidth, and the range of the instanta­ neous frequency of u(t) .
5. Demodulate the FM signal u(t) to obtain the message signal and compare the result with the original message signal. The FM signal can be demodulated by first finding the phase of u(t), i.e., the integral of m(t), which can be differenti­ ated and divided by 2rtk / to yield m(t) . Use the MATLAB function unwrap . m to undo the effect of 2rc-phase foldings. Comment on how well the demodulated message signal matches the original message signal m(t) .

## Probability and Random Processes

<!-- image -->

This chapter is devoted to a review of the basics of probability arid the study of random processes and their properties. Random processes provide good models for both informa­ tion sources and noise. When a signal is transmitted through a communication channel, there are two types of imperfections that cause the received signal to be different from the transmitted signal. One class of imperfections is deterministic in nature, such as linear and nonlinear distortion, intersymbol interference, and so on. The second class is nondetermin­ istic, such as the addition of noise, multipath fading, and so on. For a quantitative study of these phenomena, we model them as random processes.

The information that is to be transmitted is best modeled as a random process. This is because any signal that conveys information must have some uncertainty in it, otherwise its transmission is of no interest. We will explore this aspect in greater detail in Chapter 12. In this chapter, we will briefly review the basics of probability theory and random variables, then we will introduce the concept of a random process and the basic tools used in analysis of random processes.

## 5.1 REVIEW OF PROBABILITY AND RANDOM VARIABLES

In this section, we will briefly review some basics of probability theory that are needed for our treatment of random processes. Throughout the text, we assume that the reader has already been exposed to probability theory elsewhere; therefore, our treatment in this section will be brief.

## 5.1 . 1 Sample Space, Events, and Probability

The fundamental concept in any probabilistic model is the concept of a random experi­ ment, which is any experiment whose outcome cannot be predicted with certainty. Flipping a coin, throwing a die, and drawing a card from a deck of cards are examples of random experiments. What is common in all these cases is that the result (or outcome) of the exper­ iment is uncertain. A random experiment has certain outcomes, which are the elementary