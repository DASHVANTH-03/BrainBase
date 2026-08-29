---
type: sidecar-pdf
summary: "A comprehensive note detailing resistive and capacitive voltage dividers, equation derivations using KVL and impedances, and practical circuit applications."
tags:
  - voltage-divider
  - circuit-analysis
  - resistive-divider
  - capacitive-divider
  - impedance
  - sensor-design
concepts:
  - "[Voltage Divider]"
  - "[Resistive Voltage Divider]"
  - "[Capacitive Voltage Divider]"
  - "[Kirchhoff's Voltage Law]"
  - "[Impedance]"
  - "[Logic Level Shifter]"
---

## Summary & Detailed Breakdown
The notes examine both resistive and capacitive voltage divider configurations, outlining how an input voltage is distributed across series components. Using Kirchhoff's Voltage Law (KVL), a general impedance-based voltage divider formula is derived, showing that the output voltage equals the input voltage multiplied by the ratio of the target impedance to the total series impedance. Additionally, the text covers common practical applications including sensor designs with LDRs and thermistors, high-voltage measurement, and crude logic-level shifting from 5V to 3.3V, while noting that the output voltage can never exceed the input voltage.

### Key Takeaways & Formulas
- Resistive voltage divider output formula: V_out = V_DC * (R_2 / (R_1 + R_2)).
- Capacitive voltage divider output formula: V_out = V_AC * (C_2 / (C_1 + C_2)).
- General impedance voltage divider formula derived via KVL: V_out = V_in * (Z_2 / (Z_1 + Z_2)).
- V_out represents the voltage drop across the impedance connected with respect to ground.
- Voltage dividers are passive attenuation circuits where V_out is always less than or equal to V_in.
- Common practical uses include sensor interfaces (LDRs, thermistors), high-voltage measurement, and simple 5V-to-3.3V logic level shifting.

## Related Concepts
- [[Voltage Divider]]
- [[Resistive Voltage Divider]]
- [[Capacitive Voltage Divider]]
- [[Kirchhoff's Voltage Law]]
- [[Impedance]]
- [[Logic Level Shifter]]

## References & Cited Resources
- *No explicit external references or textbooks cited in notes.*

## Source Document
![[Voltage Divider.pdf]]
