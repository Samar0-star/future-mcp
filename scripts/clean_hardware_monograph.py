import re

with open('docs/reports/HARDWARE_PHYSICAL_SCALING_MONOGRAPH_2026_2041.md', 'r') as f:
    text = f.read()

# Remove all block math $$ ... $$
text = re.sub(
    r'\$\$P_{\\text{rad}} = [^\$]+\$\$\s*Where \$\\sigma = [^\$]+\$\.',
    'Radiation Law: Waste heat radiated in vacuum equals Emissivity * Stefan-Boltzmann Constant * Area * (T^4 - T_space^4), where the Stefan-Boltzmann constant is 5.67 x 10^-8 W/m²-K⁴.',
    text
)

text = re.sub(
    r'\$\$A_{\\text{radiator}} = [^\$]+\$\$',
    'Required Radiator Area: Area = (10^12 Watts) / (0.9 * 5.67 x 10^-8 * 300^4) = 2.42 x 10^6 m² (2.42 square kilometers).',
    text
)

text = re.sub(
    r'\$\$\\text{Tip}-\\text{C}[^\$]+\$\$',
    'Reaction sequence: Tip-C#C* (radical) + H-C(diamond surface) ---> Tip-C#C-H (passivated tip) + *C(diamond surface radical).',
    text
)

# Replace common LaTeX fragments
subs = [
    (r'\$P_{\\text{loss}} = I\^2 R\$', 'power loss scales with conductor resistance and current squared (P_loss = I^2 * R)'),
    (r'\\text{HE}_{11}', 'HE_11'),
    (r'\$P_{\\text{fusion}} \\propto B\^4\$', 'volumetric fusion power density scales with the fourth power of magnetic field strength (B^4)'),
    (r'\$2\^4 = 16\$', '2^4 = 16'),
    (r'\\text{YBa}_2\\text{Cu}_3\\text{O}_{7-\\delta}', 'YBCO'),
    (r'\$1,000\\text{ A/mm}\^2\$', '1,000 A/mm²'),
    (r'\$E_{\\text{min}} = k_B T \\ln 2\$', 'minimum theoretical energy per erased bit = k_B * T * ln(2)'),
    (r'\$1,000\\text{ to }1,200\\text{ W/cm}\^2\$', '1,000 to 1,200 W/cm²'),
    (r'\$k \\approx 0.6\\text{ W/m}\\cdot\\text{K}\$', 'roughly 0.6 W/m-K'),
    (r'\$300\\text{ W/cm}\^2\$', '300 W/cm²'),
    (r'\$1,000\\text{ W/cm}\^2\$', '1,000 W/cm²'),
    (r'\$k \\approx 16.5\\text{ to }30\\text{ W/m}\\cdot\\text{K}\$', '16.5 to 30 W/m-K'),
    (r'\$\\text{Pr} \\approx 0.015\$', 'Prandtl number roughly 0.015'),
    (r'\$\\sigma \\approx 3.46 \\times 10\^6\\text{ S/m}\$', 'electrical conductivity of 3.46 x 10^6 Siemens per meter'),
    (r'\$\\mathbf{F} = \\mathbf{J} \\times \\mathbf{B}\$', 'Lorentz body force: F = J x B'),
    (r'\$4.10 \\times 10\^6\\text{ J/m}\^3\\cdot\\text{K}\$', '4.10 x 10^6 Joules per cubic meter per Kelvin'),
    (r'\$CD = k_1 \\lambda / NA\$', 'Rayleigh resolution: critical dimension CD = k_1 * wavelength / NA'),
    (r'\$CD \\approx 0.32 \\times 13.5 / 0.55 \\approx 7.85\\text{ nm}\$', 'yielding roughly 7.85 nm critical half-pitch at 0.55 NA'),
    (r'\$\\sim 858\\text{ mm}\^2\$', 'roughly 858 square millimeters'),
    (r'\$429\\text{ mm}\^2\$', '429 square millimeters'),
    (r'\\text{MoS}_2', 'MoS2'),
    (r'\\text{WSe}_2', 'WSe2'),
    (r'\$\\delta = \\sqrt{\\rho / \(\\pi f \\mu\)}\$', 'skin depth formula: delta = sqrt(resistivity / (pi * frequency * magnetic permeability))'),
    (r'\$pJ/\\text{bit}\$', 'picojoules per bit'),
    (r'\$I = G \\cdot V\$', 'Ohm\'s law: Current = Conductance * Voltage'),
    (r'\$\\sum I = I_{\\text{tot}}\$', 'Kirchhoff\'s current law summation'),
    (r'\$\\tau = k_t I\$', 'Torque = torque constant * Current'),
    (r'\$P_{\\text{loss}} = I\^2 R\$', 'Resistive heating = Current^2 * Resistance'),
    (r'\$J_{\\text{reflected}} = N\^2 J_{\\text{motor}}\$', 'reflected joint inertia scales with gear ratio squared: J_ref = N^2 * J_motor'),
    (r'\$100\\text{ to }140\\text{ N}\\cdot\\text{m/kg}\$', '100 to 140 Newton-meters per kilogram'),
    (r'\$\\pi_0\$', 'pi_0'),
    (r'\$<10\^{-10}\\text{ torr}\$', 'below 10^-10 torr'),
    (r'\$\\Delta x < 0.05\\text{ nm}\$', 'positional error below 0.05 nanometers'),
    (r'\$E > 1,000\\text{ GPa}\$', 'greater than 1,000 GPa'),
    (r'\$\\sigma_{\\text{tensile}} \\approx 50\\text{ to }100\\text{ GPa}\$', 'roughly 50 to 100 GPa'),
    (r'\$k > 2,000\\text{ W/m}\\cdot\\text{K}\$', 'exceeding 2,000 W/m-K'),
    (r'\$10\^9\\text{ W/kg}\$', '10^9 Watts per kilogram'),
    (r'\$10\^6\$', 'one million'),
    (r'-\(\\text{C}\\equiv\\text{C}\^\\bullet\)', '-C#C* ethynyl radical'),
    (r'\$\\sim 550\\text{ kJ/mol}\$', 'roughly 550 kilojoules per mole'),
    (r'\$\\sim 410\\text{ kJ/mol}\$', 'roughly 410 kilojoules per mole'),
    (r'\\text{C}_2', 'C2'),
    (r'\$\\sim 350\\text{ kJ/mol}\$', 'roughly 350 kilojoules per mole'),
    (r'\$\\sim 250\\text{ kJ/mol}\$', 'roughly 250 kilojoules per mole'),
    (r'\$10\^3\\text{ atoms/sec}\$', '1,000 atoms per second'),
    (r'\$\\sim 5 \\times 10\^{22}\$', 'roughly 5 x 10^22'),
    (r'\$<\\\$2.00/\\text{kg}\$', 'below $2.00 per kilogram'),
    (r'\$10\^{12}\\text{ W}\$', 'one trillion watts'),
    (r'\$300\\text{ K}\$', '300 Kelvin'),
    (r'\$27\^\\circ\\text{C}\$', '27 degrees Celsius'),
    (r'\$\\epsilon = 0.9\$', 'emissivity of 0.9'),
    (r'\$11.2\\text{ km/s}\$', '11.2 km/s'),
    (r'\$1,361\\text{ W/m}\^2\$', '1,361 Watts per square meter'),
    (r'\$F \\propto 1/r\^2\$', 'inverse-square law flux scaling'),
    (r'\$15,100\\text{ W/m}\^2\$', '15,100 Watts per square meter'),
    (r'\\text{--}', '–'),
    (r'\\text{ to }', ' to '),
]

for pat, repl in subs:
    text = re.sub(pat, repl, text)

# Catch any remaining lone \text{...}
text = re.sub(r'\\text\{([^}]+)\}', r'\1', text)

with open('docs/reports/HARDWARE_PHYSICAL_SCALING_MONOGRAPH_2026_2041.md', 'w') as f:
    f.write(text)

with open('docs/MONOGRAPH_SECTION_HARDWARE.md', 'w') as f:
    f.write(text)

print('Cleaned files successfully written.')
