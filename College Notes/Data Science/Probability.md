---
type: sidecar-pdf
summary: This document covers fundamental probability concepts, including sample spaces, σ-fields, Kolmogorov's axioms, conditional probability, total probability, and Bayes' rule.
tags:
  - probability
  - kolmogorov-axioms
  - sample-space
  - conditional-probability
  - bayes-rule
  - sigma-field
  - random-variables
concepts:
  - "[Sample Space]"
  - "[Event]"
  - "[Power Set]"
  - "[Field of Interest]"
  - "[Kolmogorov Axioms]"
  - "[Probability Space]"
  - "[Conditional Probability]"
  - "[Bayes Rule]"
---

## Summary & Detailed Breakdown
The notes begin by categorizing phenomena into deterministic, random, and haphazard types. Fundamental concepts such as the sample space $S$, events $E$, and power sets $\mathcal{P}(S)$ are introduced alongside cardinality distinctions between countable and uncountable sets. The axiomatic approach to probability is defined using Kolmogorov's axioms: non-negativity ($P(A) \ge 0$), normalization ($P(S) = 1$), and countable additivity for mutually exclusive events. Key probability theorems, including monotonicity, inclusion-exclusion, and complement rules, are derived. Finally, advanced topics such as conditional probability ($P(A|B)$), statistical independence ($P(A \cap B) = P(A)P(B)$), the law of total probability, and Bayes' rule are systematically detailed.

### Key Takeaways & Formulas
- A sample space $S$ can be countable or uncountable, where the power set size for a countable set of size $n$ is given by $|\mathcal{P}(S)| = 2^n$.
- Kolmogorov's axioms state: (1) Non-negativity $P(A) \ge 0$, (2) Normalization $P(S) = 1$, and (3) Countable additivity $P(\bigcup_{i} A_i) = \sum_{i} P(A_i)$ for mutually exclusive events.
- A probability space is formally defined as the triplet $(S, \mathcal{F}, P)$, where $S$ is the experiment, $\mathcal{F}$ is the field of interest ($\sigma$-algebra), and $P$ is the probability function.
- The complement rule states that $P(A') = 1 - P(A)$.
- The inclusion-exclusion principle for two events is $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
- Conditional probability is defined as $P(A|B) = \frac{P(A \cap B)}{P(B)}$ given that $P(B) \neq 0$.
- Two events $A$ and $B$ are independent if and only if $P(A \cap B) = P(A)P(B)$.
- Bayes' rule allows updating the probability of an event based on prior knowledge: $P(B|A) = \frac{P(A|B)P(B)}{P(A)}$.

## Related Concepts
- [[Data Science]]
- [[Vector Space]]
- [[Probability Distribution]]

## References & Cited Resources
- *No explicit external references or textbooks cited in notes.*

## Source Document
![[Probability.pdf]]
