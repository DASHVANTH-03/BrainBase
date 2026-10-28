---
type: sidecar-pdf
summary: Comprehensive overview of thermal, optical, and mechanical sensors covering theory, material properties, and measurement circuits like voltage dividers and Wheatstone bridges.
tags:
  - thermal-sensors
  - resistive-sensors
  - thermistors
  - rtd
  - ldr
  - wheatstone-bridge
  - sensors
  - electronics
  - voltage-divider
concepts:
  - "[Thermistors]"
  - "[Resistance Temperature Detector]"
  - "[Light Dependent Resistor]"
  - "[Wheatstone Bridge]"
  - "[Voltage Divider]"
  - "[Steinhart-Hart Equation]"
  - "[Electrical Conductivity]"
---

## Summary & Detailed Breakdown
These notes provide a thorough analysis of various physical sensors, starting with thermal sensors such as thermistors and Resistance Temperature Detectors (RTDs). In metals and semiconductors, electrical conductivity $\sigma = \frac{n e^2 \tau}{m}$ forms the underlying principle relating temperature changes $\Delta T$ to resistance variations $\Delta R$. Thermistors use semiconductor metal oxides exhibiting non-linear characteristics and high sensitivity, governed by empirical relations such as $R_T = R_0 \exp \left[ \beta \left(\frac{1}{T} - \frac{1}{T_0}\right) \right]$ and the Steinhart-Hart equation $\frac{1}{T} = A + B \ln(R) + C \ln(R^3)$. RTDs utilize metals like platinum, nickel, and copper, characterized by a more linear response and modeled by $R_T = R_0(1 + \alpha(T - T_0))$. For measurement circuits, thermistors typically use simple voltage dividers since their operational resistance is in the $\text{k}\Omega$ range, yielding $V_{out} = V_{cc} \frac{R_{th}}{R + R_{th}}$, whereas RTDs require Wheatstone bridge configurations to detect very small resistance changes in the $\Omega$ range due to lead wire errors and low resistance variations. The notes also cover optical sensors, specifically Light Dependent Resistors (LDRs) like cadmium sulfide (CdS) where incident photons excite electrons from the valence band to the conduction band across the band gap. Finally, mechanical sensors are introduced, where a force-induced strain changes the dimensions of a material, altering its resistance according to the formula $R = \rho \frac{l}{A}$.

### Key Takeaways & Formulas
- Electrical conductivity in metals is given by $\sigma = \frac{n e^2 \tau}{m}$, where $\tau$ is the relaxation time, $n$ is the electron density, and $m$ is the mass.
- Semiconductor carrier concentration follows $\sigma = 2 \left(\frac{2\pi k T}{h^2}\right)^{3/2} (m_c m_p)^{3/4} (M_e + M_p) \exp\left(-\frac{E_g}{kT}\right)$.
- Thermistors exhibit a non-linear resistance-temperature response modeled by the empirical equation $R_T = R_0 \exp \left[ \beta \left(\frac{1}{T} - \frac{1}{T_0}\right) \right]$.
- The accurate Steinhart-Hart equation for thermistors is $\frac{1}{T} = A + B \ln(R) + C \ln(R^3)$.
- RTD resistance varies linearly with temperature according to $R_T = R_0 (1 + \alpha (T - T_0))$.
- Thermistors use simple voltage divider circuits ($V_{out} = V_{cc} \frac{R_{th}}{R + R_{th}}$) because their operational resistance is in the kilo-ohm ($\text{k}\Omega$) range.
- RTDs require Wheatstone bridge configurations to accurately measure tiny resistance changes in the ohm ($\Omega$) range while canceling out lead wire resistance errors.
- Light Dependent Resistors (LDRs) operate on photo-conductivity where incident photon energy excites electrons from the valence band to the conduction band.
- Mechanical sensor resistance changes due to applied force and strain are modeled by $R = \rho \frac{l}{A}$, where $\rho$ is resistivity, $l$ is length, and $A$ is cross-sectional area.

## Related Concepts
- [[Passive Sensors]]
- [[Resistance]]
- [[Wheatstone Bridge]]
- [[Voltage Divider]]
- [[Photoconductivity]]

## References & Cited Resources
- *No explicit external references or textbooks cited in notes.*

## Source Document
![[Resistive Sensors.pdf]]
