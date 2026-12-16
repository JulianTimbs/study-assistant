## Lecture 4: Measure of Information

Dhammika Jayalath

EGB342

Dhammika Jayalath

Lecture 4: Measure of Information

EGB342

1 / 31

## At the end of this week's lecture you should be able to

- Describe an information-carrying alphabet.
- Describe a discrete memoryless source.
- Define the information measure of an event.
- Define and estimate the entropy of a source.
- Use entropy to estimate the data rate of a source.
- Find the joint, conditional, and mutual information between two random variables.

## Measure of Information

Listed below are some properties of information.

- any new knowledge about an event;
- unpredictable (if an event is predictable, its occurrence brings no information);
- linked to the probability of an event.
- We need a mathematical model to represent information sources and to measure their information.
- Hartley, Nyquist and Shannon were the pioneers in defining quantitative measure of information.

Dhammika Jayalath

Lecture 4: Measure of Information

EGB342

3 / 31

## Measure of Information

In general, the higher the probability of occurrence of an event, the lower the amount of information relayed in an event's happening. It follows that a small change in an event's probability of occurrence should lead to only a small change in the information about that event.

## Measure of Information

## Example (Information When Event Probability Changes)

Take the case of weather conditions. Let's say that the temperature starts at 15°C. Tomorrow being 17°C is a likely (high-probability) event, so learning it carries little information. In contrast, tomorrow being 35°C is an unlikely (low-probability) event, so learning it carries much more information.

Key idea: information is driven by probability, not by the size of the change. The 35°C reading is informative because it is improbable not because it is a larger number.

Information is of interest to communications because if a measure of information about an event was to be designed, a decreasing and continuous function of the probability of the event could be found. This was the work of Hartley, Shannon and Nyquist.

<!-- image -->

Icon

## Introducing Claude Shannon

<!-- image -->

Natural image

- Claude Shannon was an American mathematician, electronic engineer, and cryptographer known as "The father of information theory". Shannon is famous for having founded information theory with a landmark paper that he published in 1948.
- Born: April 30, 1916 - Died: February 24, 2001.
- Awards: Kyoto Prize, Claude E. Shannon Award, John Fritz Medal, IEEE Medal of Honour, National Medal of Science for Engineering.
- Education: Massachusetts Institute of Technology, U of Michigan.

Dhammika Jayalath

Lecture 4: Measure of Information

EGB342

6 / 31

## Measure of Information

## Definition (Alphabet)

Consider a source output $\{X_{n}\}_{n=-\infty}^{+\infty}$ where $X_{n}$ is discrete in time and in amplitude (digital). Also let $X_{n}$ contain independent, identically distributed values - a memoryless source. Now consider a set $\mathcal{A}=\{a_{1},a_{2},\ldots,a_{M}\}$ where the random variable $X$ takes its values from the set.

A is known as the alphabet.

<!-- image -->

Icon

## Measure of Information

## Example (Alphabet of a Discrete Source)

In the system shown in the following figure, $X_{n}$ can only take the values -3V, -1V, 1V, or 3V. The alphabet can be defined as $\mathcal{A}=\{-3,-1,1,3\}$ , and this leads to $M=4$ (because there are four unique values in the alphabet).

It is possible that $X_{n}$ could be the sequence ..., -1, -3, 3, -1, -1, 1, -1, ... because all of the values in this particular sequence can be found in the alphabet, $\mathcal{A}$ .

<!-- image -->

Flow chart

## Measure of Information

## Example (Alphabet of a Binary Sequence)

Suppose X is a binary sequence, perhaps out of a computer or a PCM system. The alphabet in this case would be:

$$\mathcal{A}=\{0,1\}$$

An example of what the sequence X n might look like is ..., 0, 0, 1, 1, 1, 0, ...

## Measure of Information

We denote $p_{i}=Pr(X=a_{i})$ where $i=1,\ldots,M$ . If all events occur with equal probability then

$$p_{i}=Pr(X=a_{i})=\frac{1}{M}$$

To illustrate this, take the case of a random binary source ( $M=2$ ):

$$p_{0}=Pr(X=0)=\frac{1}{2}$$

and

$$p_{1}=Pr(X=1)=\frac{1}{2}$$

## Properties of the Measure of Information

We denote the measure of information by $l(\bullet)$ ,

- 1 It depends only on the probability of the event, More formally, the measure of information depends only on $p_{i}=Pr(X=a_{i})$ .
- 2 It is a continuous function of the probability of an event. $l(p_{i})$ is a continuous function of $p_{i}$ .
- 3 It is a decreasing function of $p_{i}$ .
- 4 $I(0)=\infty$ and $I(1)=0$
- 5 If $p_{i}=p_{j}\times p_{k}$ then $I(p_{i})=I(p_{j})+I(p_{k})$ . (Additivity: the information from two independent events should add. This is the key property that forces the logarithm.)
- 6 A function that satisfies these properties is the log function.

$$I(p_{i})=-\log_{2}p_{i}$$

Using $\log_{2}$ gives units of bits ; base $e$ gives nats and base 10 gives hartleys (after Hartley, slide 3).

## Properties of the Measure of Information, I(.)

<!-- image -->

Line chart

## Entropy

- The entropy of a discrete random variable X is defined as:

$$H(X)=-\sum_{i=1}^{M}p_{i}\log_{2}p_{i}$$

where $p_{i}\equiv p(x_{i})=Pr(X=x_{i})$ is the probability of state $x_{i}$ . E.g. $X$ is the number that comes up on a fair six-sided die, and $x_{1}$ is the number being 1.

- Entropy is the expected value of the information measure:

$$H(X)=E\{I(X)\}=E\{-\log_{2}p(X)\}.$$

- Convention: 0 $\log_{2}0$ (by continuity, since $\lim_{p\rightarrow0}p\log_{2}p=0$ ).

## Definition (Entropy)

Entropy is a measure of average information per source symbol. Entropy depends only on the probabilities of the symbols in the alphabet of the source.

<!-- image -->

Icon

## Entropy

## Example: Binary Memoryless Source

## Example (Binary Memoryless Source)

Consider a binary memoryless source $\{X_{n}\}_{n=-\infty}^{+\infty}$ , $\mathcal{A}=\{0,1\}$ .

$$p=Pr(X=0)$$

$$1-p=Pr(X=1)$$

$$H(X)=-\sum_{i=1}^{2}p_{i}\log_{2}p_{i}$$

$$H(X)=-p\log_{2}p-(1-p)\log_{2}(1-p)$$

## Entropy of a Binary Source

Figure: The binary entropy function, $H(X)$ .

<!-- image -->

Line chart

## Interpretation

The entropy of a source reflects the average amount of uncertainty that is resolved by using the alphabet.

Note the maximum of binary entropy function is at $p=\frac{1}{2}$ .

<!-- image -->

Icon

## Exercise 4.1

## Example (Rate of the Source)

A source with the bandwidth 4000 Hz is sampled at the Nyquist rate. Assuming that the resulting sequence can be approximately modelled as discrete memory less source with alphabet $\mathcal{A}=\{-2,-1,0,1,2\}$ and with corresponding probabilities $\{\frac{1}{2},\frac{1}{4},\frac{1}{8},\frac{1}{16},\frac{1}{16}\}$ , determine the entropy of the source in bits per second.

## Example 4.1 - Solution

Dhammika Jayalath

Lecture 4: Measure of Information

EGB342

17 / 31

## Exercise 4.2

## Example (Equiprobable source outputs)

A discrete memoryless source has an alphabet of size N, and the source outputs are equiprobable (each having the probability of 1 N). Find the entropy of the source.

## Exercise 4.2 - Solution

<!-- image -->

Icon

## Joint and Conditional Entropy

- Joint entropy measures the uncertainty in a pair of variables.
- The joint entropy of two discrete random variables (X, Y) is defined by

$$H(X,Y)=-\sum_{x\in\mathcal{X}}\sum_{y\in\mathcal{Y}}p(x,y)\log_{2}p(x,y)$$

- X - set of values of variable X
- Y - set of values of variable Y
- p(x,y)-joint probability of x and y occurring together. Chain rule:p(x,y)=p(x)p(y|x)=p(y)p(x|y). Only if X, Y are independent does p(x,y)=p(x)p(y).
- From the chain rule we can show

$$H(X,Y)=H(Y)+H(X|Y)=H(X)+H(Y|X).$$

## Conditional Entropy

- Conditional entropy measures the amount of information needed to describe the uncertainty of the random variable X given the value of another random variable Y
- The conditional entropy of two discrete random variable X, given the random variable Y, is defined by

$$H(X|Y)=-\sum_{x\in\mathcal{X}}\sum_{y\in\mathcal{Y}}p(x,y)\log_{2}p(x|y)$$

- X - set of values of variable X
- Y - set of values of variable Y
- p(x|y) - conditional probability of x given y.
- Recall: p(x|y)=p(x,y)/p(y)
- Both joint and conditional entropy are useful when dealing with sources with memory.

<!-- image -->

Icon

## Mutual information, I(X;Y)

- Mutual information measures the amount of information obtained about one random variable $X$ through observing the other random variable $Y$
- The mutual information between two discrete random variables $X$ and $Y$ is denoted by $I(X;Y)$ and is defined by

$$I(X;Y)=H(X)-H(X|Y)$$

Here

$$I(X;Y)=\sum_{x\in\mathcal{X}}\sum_{y\in\mathcal{Y}}p(x,y)\log_{2}\frac{p(x,y)}{p(x)p(y)}$$

- This is the amount of information provided by the random variable $Y$ about random variable $X$ .
- This plays an important role in both source coding and channel coding design.
- We can also show that

$I(X;Y)=I(Y;X)=H(X)-H(X|Y)=H(Y)-H(Y|X)=H(X)+H(Y)-H(X,Y)$

## Putting it together: the information diagram

<!-- image -->

Other

The two circles are $H(X)$ and $H(Y)$ .

- Overlap = I(X; Y) (shared information).
- Left-only = H(X|Y), right-only = H(Y|X).
- Total area = H(X, Y).

This makes the identities visual:

$$H(X,Y)=H(X)+H(Y)-I(X;Y)$$

$$I(X;Y)=H(X)-H(X|Y)$$

If $X,Y$ are independent, the circles do not overlap, so $I(X;Y)=0$ .

<!-- image -->

Icon

## Exercise 4.3

## Example (Mutual Information)

Let X and Y be binary random variables with $P(X=0,Y=0)=\frac{1}{3}$ , $P(X=1,Y=0)=\frac{1}{3}$ , $P(X=0,Y=1)=\frac{1}{3}$ and $P(X=1,Y=1)=0$ . Find the mutual information, $I(X;Y)$ , in this case.

## Exercise 4.3 - Solution

<!-- image -->

Icon

## Worked Example: Entropy and Entropy Rate

## Example (Entropy rate of a text-like source)

A discrete memoryless source emits one of four symbols $\mathcal{A}=\{A,B,C,D\}$ with probabilities $\{\frac{1}{2},\frac{1}{4},\frac{1}{8},\frac{1}{8}\}$ . The source emits 1000 symbols per second.

- 1 Find the entropy $H(X)$ in bits/symbol.
- 2 Find the entropy rate (information rate) in bits/second.
- 3 Compare with a naive fixed-length binary code.

## Solution

- (1) Entropy per symbol:

$$\begin{aligned}H(X)&=\frac{1}{2}\log_{2}2+\frac{1}{4}\log_{2}4+\frac{1}{8}\log_{2}8+\frac{1}{8}\log_{2}8\\&=\frac{1}{2}(1)+\frac{1}{4}(2)+\frac{1}{8}(3)+\frac{1}{8}(3)=\frac{14}{8}=1.75\text{bits/symbol.}\end{aligned}$$

- (2) Entropy (information) rate, with $r=1000$ symbols/s:

$$R=H(X)\times r=1.75\times1000=1750\text{bits/second.}$$

- (3) A naive fixed-length code needs $\lceil\log_{2}4\rceil=2$ bits/symbol, i.e. 2000 bits/s.

## Interpretation

Entropy sets the lower limit: the source can (in principle, e.g. with Huffman coding) be represented at 1.75 bits/symbol instead of 2 a 12.5% saving with no loss of information.

## Worked Example: Mutual Information

## Example (Binary symmetric channel)

A binary symmetric channel (BSC) has input $X\in\{0,1\}$ with $P(X=0)=P(X=1)=\frac{1}{2}$ . The channel flips the bit with crossover probability $p=0.1$ , giving output $Y$ :

$P(Y=1|X=0)=P(Y=0|X=1)=0.1$ , $P(Y=y|X=x)=0.9$ if $y=x$ .

Find the mutual information $I(X;Y)$ that gets through the channel.

<!-- image -->

Other

## Solution

Use $I(X;Y)=H(Y)-H(Y|X)$ .

$H(Y)$ : By symmetry the output is uniform, $P(Y=0)=P(Y=1)=\frac{1}{2}$ , so

$$H(Y)=-\frac{1}{2}\log_{2}\frac{1}{2}-\frac{1}{2}\log_{2}\frac{1}{2}=1$$

$H(Y|X)$ : Given any input, $Y$ is 1 with prob. 0.1 and 0 with prob. 0.9, so

$$H(Y|X)=H_{b}(0.1)=-0.1\log_{2}0.1-0.9\log_{2}0.9=0.469$$

## Mutual information:

$$I(X;Y)=H(Y)-H(Y|X)=1-0.469=0.531$$

## Interpretation

A noiseless channel would pass 1 bit/use. The 10% error reduces the information that actually gets through to 0.531 bits/use this maximum over input distributions is the channel capacity.

## Where is this useful in practice?

## Entropy &amp; source coding (compression)

- Lossless compression: ZIP, PNG, FLAC, Huffman/arithmetic coding, Lempel-Ziv entropy is the limit on file size.
- Media codecs: JPEG, MP3, H.264/H.265 use entropy coding as their final stage.

## Mutual information &amp; channel capacity

- Channel capacity / data-rate limits for Wi-Fi, 4G/5G, DSL, optical and satellite links (Shannon limit).
- Error-control coding (LDPC, turbo, polar codes) approaches capacity.

## Beyond communications

- Machine learning: cross-entropy loss, decision-tree information gain, feature selection.
- Cryptography (key/password strength), bioinformatics (DNA sequence analysis), medical imaging registration, and data-science feature dependence.

<!-- image -->

Icon

## What did we learn today

- Information-carrying alphabet.
- Discrete memoryless source.
- Information measure of an event.
- The entropy of a source.
- Using entropy to estimate the data rate of a source.
- Joint and conditional entropy.
- Mutual information.
- Practical applications of information theory.