---
type: sidecar-pdf
summary: "This document covers the principles, derivations, and applications of both resistive and capacitive voltage divider circuits."
tags:
  - voltage-divider
  - circuit-analysis
  - resistive-divider
  - capacitive-divider
  - kvl
  - impedance
  - electronics
concepts:
  - "[Voltage Divider]"
  - "[Resistive Voltage Divider]"
  - "[Capacitive Voltage Divider]"
  - "[Kirchhoff's Voltage Law]"
  - "[Impedance]"
  - "[Logic Level Shifter]"
  - "[Sensor Design]"
---

## Summary & Detailed Breakdown
The notes provide a comprehensive overview of voltage dividers, comparing resistive and capacitive implementations. The resistive voltage divider yields an output voltage of $V_{out} = V_{DC} \frac{R_2}{R_1 + R_2}$, while the capacitive divider yields $V_{out} = V_{AC} \frac{C_2}{C_1 + C_2}$. Applying Kirchhoff's Voltage Law (KVL) across general impedances yields the universal divider equation $V_{out} = V_{in} \frac{Z_2}{Z_1 + Z_2}$. Key applications include sensor design (using LDRs and thermistors), high-voltage measurement, and functioning as a crude logic level shifter (e.g., dropping $5\text{V}$ logic down to $3.3\text{V}$). Note that the output voltage is always less than or equal to the input voltage ($V_{out} \le V_{in}$).

### Key Takeaways & Formulas
- Resistive voltage divider equation: $V_{out} = V_{DC} \frac{R_2}{R_1 + R_2}$
- Capacitive voltage divider equation: $V_{out} = V_{AC} \frac{C_2}{C_1 + C_2}$
- General impedance derivation using KVL: $I = \frac{V}{Z_1 + Z_2}$ leading to $V_{out} = V_{in} \frac{Z_2}{Z_1 + Z_2}$
- Magnitude constraint: $V_{out} \le V_{in}$, meaning voltage is reduced and cannot be gained in passive divider circuits.
- Commonly used in sensor design for LDRs and thermistors, high-voltage measurement, and crude logic level shifting from $5\text{V}$ to $3.3\text{V}$.

## Related Concepts
- [[Voltage Divider]]
- [[Resistor]]
- [[Capacitor]]
- [[Kirchhoff's Voltage Law]]
- [[Impedance]]
- [[Logic Level Shifter]]
- [[Sensor]]
- [[Light Dependent Resistor]]
- [[Thermistor]]

## References & Cited Resources
- https://en.wikipedia.org/wiki/Voltage_divider

## Source Document
![[Voltage Divider.pdf]]
