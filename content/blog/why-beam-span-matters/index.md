---
title: "Why Does Beam Span Matter So Much?"
date: 2026-12-17
draft: false
math: true
tags: ["Structural Mechanics", "Beam Deflection"]
description: "Why doubling a simply supported beam's span increases its deflection eightfold under the same concentrated load."
---

Two beams can have the same material, cross-section and applied load, yet behave very differently simply because their spans are different.

Imagine a simply supported beam carrying a point load at midspan. What happens if we double the span without changing anything else?

![Two simply supported beams with equal center point loads and different spans. The longer beam has eight times the midspan deflection.](span-comparison.png)

*Figure 1. Comparison of deflected shapes under the same concentrated load. Deflections are exaggerated for clarity.*

## The relationship between span and deflection

For an ideal, prismatic, simply supported beam subjected to a point load at midspan, the maximum elastic bending deflection is:

$$
\delta_{\max} = \frac{PL^3}{48EI}
$$

where:

- \(P\) is the concentrated load;
- \(L\) is the beam span;
- \(E\) is the modulus of elasticity;
- \(I\) is the second moment of area.

If we keep the load and flexural rigidity constant, the deflection is proportional to the **cube of the span**.

$$
\frac{\delta(2L)}{\delta(L)} = 2^3 = 8
$$

![A chart of normalized midspan deflection versus normalized beam span, showing the cubic relationship.](cubic-relationship.png)

*Figure 2. Normalized deflection increases cubically with span when P, E and I remain constant.*

## A quick numerical example

Consider a steel beam with a central point load of 10 kip, an elastic modulus of 29,000 ksi and a moment of inertia of 400 in⁴. Convert the span to inches before substituting into the equation.

| Beam span | Maximum deflection |
|:---|---:|
| 10 ft (120 in) | 0.031 in |
| 15 ft (180 in) | 0.105 in |
| 20 ft (240 in) | 0.248 in |

Doubling the span increases the calculated deflection from about 0.031 in to 0.248 in.

## The engineering takeaway

Strength alone does not guarantee acceptable performance. As spans increase, stiffness and deflection control become increasingly important.

The eightfold increase applies to the idealized central point-load case with unchanged flexural rigidity and load magnitude. Other loading patterns have different relationships; for example, a fixed-intensity uniform load produces an elastic bending deflection proportional to the fourth power of the span.

These comparisons assume linear-elastic, small-deflection bending behavior and neglect shear deformation. They are illustrative, not a substitute for a full serviceability check.
