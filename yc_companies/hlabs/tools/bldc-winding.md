# BLDC Winding Calculator — 3-phase motor coil routing | HLaboratories

**URL:** https://www.hlaboratories.com/tools/bldc-winding
**Description:** Visualise 3-phase BLDC / PMSM stator windings for any slot and pole combination. Generates coil-per-tooth assignments, phase sequence, and a linear unroll diagram. Free, in-browser.

---

## BLDC Winding Calculator

Visualize how copper routes around a 3-phase brushless DC motor stator for a given slot and pole count. Algorithm ported from Felix Niessen's Bewicklungsrechner XL.

### WINDING SEQUENCE

1
A+
2
A-
3
B-
4
B+
5
C+
6
C-
7
A-
8
A+
9
B+
10
B-
11
C-
12
C+

Uppercase = forward (+), lowercase = reverse (−).

### SLOT-BY-SLOT ASSIGNMENT

SLOT	ELEC. ANGLE	PHASE	DIRECTION
1	0.0°	A	Forward (+)
2	210.0°	A	Reverse (−)
3	60.0°	B	Reverse (−)
4	270.0°	B	Forward (+)
5	120.0°	C	Forward (+)
6	330.0°	C	Reverse (−)
7	180.0°	A	Reverse (−)
8	30.0°	A	Forward (+)
9	240.0°	B	Forward (+)
10	90.0°	B	Reverse (−)
11	300.0°	C	Reverse (−)
12	150.0°	C	Forward (+)

### About 3-phase BLDC / PMSM winding patterns

A brushless DC motor's performance is shaped as much by its slot/pole combination as by its magnet grade or lamination material. The number of stator slots (teeth carrying copper) and rotor poles (magnets) determines the winding factor, cogging torque, harmonic content of the back-EMF, and whether the coils can even balance across three phases at all. Good combinations land close to a winding factor of 0.9–0.97 and exhibit low cogging; bad combinations produce lumpy torque or can't be wound at all.

This tool implements Felix Niessen's slot/pole balance algorithm to enumerate the coil-per-tooth phase assignments for any valid combination — including the fractional-slot concentrated windings that dominate modern servo and drone motors (12N14P, 9N12P, 24N20P, etc.). For each configuration you get the coil assignments, the winding sequence as a compact schema string, and a linear unroll diagram that shows how the copper routes tooth by tooth.

Once you've settled on a slot/pole combo, pair the geometry with theBLDC Motor Torque & Kv Calculatorto estimate the torque constant, velocity constant, phase resistance, and copper losses of the finished motor. Together the two tools take you from a target Kv to a wound stator you can actually hand to a fab house.
