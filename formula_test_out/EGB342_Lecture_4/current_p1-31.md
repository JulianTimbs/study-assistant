## Lecture 4: Measure of Information

Dhammika Jayalath

EGB342

<!-- image -->

## At the end of this week's lecture you should be able to

- Describe an information-carrying alphabet.
- Describe a discrete memoryless source.
- Define the information measure of an event.
- Define and estimate the entropy of a source.
- Use entropy to estimate the data rate of a source.
- Find the joint, conditional, and mutual information between two random variables.

<!-- image -->

## Measure of Information

## Listed below are some properties of information.

- any new knowledge about an event;
- unpredictable (if an event is predictable, its occurrence brings no information);
- linked to the probability of an event.
- We need a mathematical model to represent information sources and to measure their information.
- Hartley, Nyquist and Shannon were the pioneers in defining quantitative measure of information.

<!-- image -->

## Measure of Information

In general, the higher the probability of occurrence of an event, the lower the amount of information relayed in an event's happening. It follows that a small change in an event's probability of occurrence should lead to only a small change in the information about that event.

<!-- image -->

<!-- image -->

## Measure of Information

## Example (Information When Event Probability Changes)

Take the case of weather conditions. Let's say that the temperature starts at 15◦C. Tomorrow being 17◦C is a likely (high-probability) event, so learning it carries little information. In contrast, tomorrow being 35◦C is an unlikely (low-probability) event, so learning it carries much more information.

Key idea: information is driven by probability, not by the size of the change. The 35◦C reading is informative because it is improbable not because it is a larger number.

Information is of interest to communications because if a measure of information about an event was to be designed, a decreasing and continuous function of the probability of the event could be found. This was the work of Hartley, Shannon and Nyquist.

<!-- image -->

## Introducing Claude Shannon

<!-- image -->

- Claude Shannon was an American mathematician, electronic engineer, and cryptographer known as "The father of information theory". Shannon is famous for having founded information theory with a landmark paper that he published in 1948.
- Born: April 30, 1916 - Died: February 24, 2001.
- Awards: Kyoto Prize, Claude E. Shannon Award, John Fritz Medal, IEEE Medal of Honour, National Medal of Science for Engineering.
- Education: Massachusetts Institute of Technology, U of Michigan.

<!-- image -->

## Measure of Information

## Definition (Alphabet)

Consider a source output {Xn}+∞ n=-∞ where Xn is discrete in time and in amplitude (digital). Also let Xn contain independent, identically distributed values - a memoryless source. Now consider a set A = {a1, a2, ..., aM} where the random variable X takes its values from the set.

A is known as the alphabet.

<!-- image -->

## Measure of Information

## Example (Alphabet of a Discrete Source)

In the system shown in the following figure, Xn can only take the values -3V, -1V, 1V, or 3V. The alphabet can be defined as A = {-3, -1, 1, 3}, and this leads to M = 4 (because there are four unique values in the alphabet).

It is possible that Xn could be the sequence ..., -1, -3, 3, -1, -1, 1, -1, ... because all of the values in this particular sequence can be found in the alphabet, A.

<!-- image -->

<!-- image -->

## Measure of Information

## Example (Alphabet of a Binary Sequence)

Suppose X is a binary sequence, perhaps out of a computer or a PCM system. The alphabet in this case would be:

$$\mathcal { A } = \{ 0 , 1 \}$$

An example of what the sequence Xn might look like is ..., 0, 0, 1, 1, 1, 0, ...

<!-- image -->

## Measure of Information

We denote pi = Pr (X = ai ) where i = 1, ..., M. If all events occur with equal probability then

$$p _ { i } = P r \left ( X = a _ { i } \right ) = \frac { 1 } { M }$$

To illustrate this, take the case of a random binary source (M = 2):

$$p _ { 0 } = P r \left ( X = 0 \right ) = \frac { 1 } { 2 }$$

$$p _ { 1 } = P r \left ( X = 1 \right ) = \frac { 1 } { 2 }$$

and

<!-- image -->

## Properties of the Measure of Information

We denote the measure of information by I (·),

- 1 It depends only on the probability of the event, More formally, the measure of information depends only on pi = Pr (X = ai ).
- 2 It is a continuous function of the probability of an event. I (pi ) is a continuous function of pi .
- 3 It is a decreasing function of pi .
- 4 I (0) = ∞ and I (1) = 0
- 5 If pi = pj × pk then I (pi ) = I (pj ) + I (pk). (Additivity: the information from two independent events should add. This is the key property that forces the logarithm.)
- 6 A function that satisfies these properties is the log function.

$$I \left ( p _ { i } \right ) = - \log _ { 2 } p _ { i } \text { bits}$$

Using log2 gives units of bits; base e gives nats and base 10 gives hartleys (after Hartley, slide 3).

<!-- image -->

## Properties of the Measure of Information, I (.)

<!-- image -->

<!-- image -->

<!-- image -->

## Entropy

- The entropy of a discrete random variable X is defined as:

$$H \left ( X \right ) = - \sum _ { i = 1 } ^ { M } p _ { i } \log _ { 2 } p _ { i }$$

where pi ≡ p(xi ) = Pr(X = xi ) is the probability of state xi . E.g. X is the number that comes up on a fair six-sided die, and x1 is the number being 1.

- Entropy is the expected value of the information measure:

$$H ( X ) = E \left \{ I ( X ) \right \} = E \left \{ - \log _ { 2 } p ( X ) \right \} .$$

- Convention: 0 log2 0 ≜ 0 (by continuity, since limp→0 p log2 p = 0).

## Definition (Entropy)

Entropy is a measure of average information per source symbol. Entropy depends only on the probabilities of the symbols in the alphabet of the source.

<!-- image -->

## Entropy

## Example: Binary Memoryless Source

## Example (Binary Memoryless Source)

Consider a binary memoryless source {Xn}+∞ n=-∞, A = {0, 1}.

$$p = P r \left ( X = 0 \right ) \\ 1 - p = P r \left ( X = 1 \right ) \\ H \left ( X \right ) = - \sum _ { i = 1 } ^ { 2 } p _ { i } \log _ { 2 } p _ { i } \\ H \left ( X \right ) = - p \log _ { 2 } p - \left ( 1 - p \right ) \log _ { 2 } \left ( 1 - p \right )$$

<!-- image -->

## Entropy of a Binary Source

Figure: The binary entropy function, H (X ).

<!-- image -->

## Interpretation

The entropy of a source reflects the average amount of uncertainty that is resolved by using the alphabet.

Note the maximum of binary entropy function is at p = 1 2 .

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Exercise 4.1

<!-- image -->

## Example 4.1 - Solution

<!-- image -->

## Exercise 4.2

<!-- image -->

## Exercise 4.2 - Solution

<!-- image -->

## Joint and Conditional Entropy

- Joint entropy measures the uncertainty in a pair of variables.
- The joint entropy of two discrete random variables (X , Y ) is defined by

$$H ( X , Y ) = - \sum _ { x \in \mathcal { X } } \sum _ { y \in \mathcal { Y } } p ( x , y ) \log _ { 2 } p ( x , y )$$

- X - set of values of variable X
- Y - set of values of variable Y
- p(x, y) - joint probability of x and y occurring together.
- Chain rule: p(x, y) = p(x) p(y|x) = p(y) p(x|y). Only if X , Y are independent does p(x, y) = p(x) p(y).
- From the chain rule we can show

$$H ( X , Y ) = H ( Y ) + H ( X | Y ) = H ( X ) + H ( Y | X ) .$$

<!-- image -->

## Conditional Entropy

- Conditional entropy measures the amount of information needed to describe the uncertainty of the random variable X given the value of another random variable Y
- The conditional entropy of two discrete random variable X , given the random variable Y , is defined by

$$H ( X | Y ) = - \sum _ { x \in \mathcal { X } } \sum _ { y \in \mathcal { Y } } p ( x , y ) \log _ { 2 } p ( x | y )$$

- X - set of values of variable X
- Y - set of values of variable Y
- p(x|y) - conditional probability of x given y.
- Recall: p(x|y) = p(x, y)/p(y)
- Both joint and conditional entropy are useful when dealing with sources with memory.

<!-- image -->

## Mutual information, I (X ; Y )

- Mutual information measures the amount of information obtained about one random variable X through observing the other random variable Y
- The mutual information between two discrete random variables X and Y is denoted by I (X ; Y ) and is defined by

$$I ( X ; Y ) = H ( X ) - H ( X | Y )$$

$$I ( X ; Y ) = \sum _ { x \in \mathcal { X } } \sum _ { y \in \mathcal { Y } } p ( x , y ) \log _ { 2 } \frac { p ( x , y ) } { p ( x ) p ( y ) }$$

Here

- This is the amount of information provided by the random variable Y about random variable X .
- This plays an important role in both source coding and channel coding design.
- We can also show that

$$I ( X ; Y ) = I ( Y ; X ) = H ( X ) - H ( X | Y ) = H ( Y ) - H ( Y | X ) = H ( X ) + H ( Y ) - H ( X , Y )$$

<!-- image -->

## Putting it together: the information diagram

The two circles are H(X ) and H(Y ).

- Overlap = I (X ; Y ) (shared information).
- Left-only = H(X |Y ), right-only = H(Y |X ).
- Total area = H(X , Y ).

This makes the identities visual:

$$H ( X , Y ) & = H ( X ) + H ( Y ) - I ( X ; Y ) \\ I ( X ; Y ) & = H ( X ) - H ( X | Y )$$

If X , Y are independent, the circles do not overlap, so I (X ; Y ) = 0.

<!-- image -->

H(X , Y ) = total area

<!-- image -->

## Exercise 4.3

## Example (Mutual Information)

Let X and Y be binary random variables with P(X = 0, Y = 0) = 1 3 , P(X = 1, Y = 0) = 1 3 , P(X = 0, Y = 1) = 1 3 and P(X = 1, Y = 1) = 0. Find the mutual information, I (X ; Y ), in this case.

## Exercise 4.3 - Solution

<!-- image -->

25 / 31

## Worked Example: Entropy and Entropy Rate

## Example (Entropy rate of a text-like source)

A discrete memoryless source emits one of four symbols A = {A, B, C, D} with probabilities { 1 2 , 1 4 , 1 8 , 1 8 }. The source emits 1000 symbols per second.

- 1 Find the entropy H(X ) in bits/symbol.
- 2 Find the entropy rate (information rate) in bits/second.
- 3 Compare with a naive fixed-length binary code.

<!-- image -->

## Solution

- (1) Entropy per symbol:

$$\begin{array} { r l } & { H ( X ) = \frac { 1 } { 2 } \log _ { 2 } 2 + \frac { 1 } { 4 } \log _ { 2 } 4 + \frac { 1 } { 8 } \log _ { 2 } 8 + \frac { 1 } { 8 } \log _ { 2 } 8 } \\ & { = \frac { 1 } { 2 } ( 1 ) + \frac { 1 } { 4 } ( 2 ) + \frac { 1 } { 8 } ( 3 ) + \frac { 1 } { 8 } ( 3 ) = \frac { 1 4 } { 8 } = 1 . 7 5 \, b i t s / s y m b o l . } \end{array}$$

- (2) Entropy (information) rate, with r = 1000 symbols/s:

$$R = H ( X ) \times r = 1 . 7 5 \times 1 0 0 0 = 1 7 5 0 \, b i t s / s e c o n d .$$

- (3) A naive fixed-length code needs ⌈log 2 4⌉ = 2 bits/symbol, i.e. 2000 bits/s.

## Interpretation

Entropy sets the lower limit: the source can (in principle, e.g. with Huffman coding) be represented at 1.75 bits/symbol instead of 2 a 12.5% saving with no loss of information.

<!-- image -->

## Worked Example: Mutual Information

## Example (Binary symmetric channel)

A binary symmetric channel (BSC) has input X ∈ {0, 1} with P(X = 0) = P(X = 1) = 1 2 . The channel flips the bit with crossover probability p = 0.1, giving output Y :

$$P ( Y = 1 | X = 0 ) = P ( Y = 0 | X = 1 ) = 0 . 1 , \quad P ( Y = y | X = x ) = 0 . 9 i f y = x .$$

Find the mutual information I (X ; Y ) that gets through the channel.

<!-- image -->

<!-- image -->

<!-- image -->

## Solution

$${ U s e } \, I ( X ; Y ) = H ( Y ) - H ( Y | X ) .$$

H(Y ): By symmetry the output is uniform, P(Y =0) = P(Y =1) = 1 2 , so

$$\begin{array} { r } { H ( Y ) = - \frac { 1 } { 2 } \log _ { 2 } \frac { 1 } { 2 } - \frac { 1 } { 2 } \log _ { 2 } \frac { 1 } { 2 } = 1 \, b i t . } \end{array}$$

H(Y |X ): Given any input, Y is 1 with prob. 0.1 and 0 with prob. 0.9, so

$$H ( Y | X ) = H _ { b } ( 0 . 1 ) = - 0 . 1 \log _ { 2 } 0 . 1 - 0 . 9 \log _ { 2 } 0 . 9 = 0 . 4 6 9 \, b i t s .$$

## Mutual information:

$$I ( X ; Y ) = H ( Y ) - H ( Y | X ) = 1 - 0 . 4 6 9 = 0 . 5 3 1 \, b i t s / u s e .$$

## Interpretation

A noiseless channel would pass 1 bit/use. The 10% error reduces the information that actually gets through to 0.531 bits/use this maximum over input distributions is the channel capacity.

<!-- image -->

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

## What did we learn today

- Information-carrying alphabet.
- Discrete memoryless source.
- Information measure of an event.
- The entropy of a source.
- Using entropy to estimate the data rate of a source.
- Joint and conditional entropy.
- Mutual information.
- Practical applications of information theory.

<!-- image -->