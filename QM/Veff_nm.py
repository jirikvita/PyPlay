#!/usr/bin/python

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

nm = 1.
MeV  = 1.
keV = 1e-3*MeV
fm = 1e-6*nm
me = 0.511 * MeV

alpha = 1/137.
hc = 197. * MeV * fm

r0 = 0.
r1 = 0.001*nm
r2 = 0.8*nm

# Radial coordinate in Bohr radii
r = np.linspace(r1, r2, 2000)


# Coulomb potential
V_coulomb = -alpha*hc / r

# Angular momentum quantum numbers
l_values = [0, 1, 2, 3]

fig, ax = plt.subplots(figsize=(9, 6))

# Coulomb potential
ax.plot(r, V_coulomb, 'k--', linewidth=1.8,
        label='Coulomb potential')

# Effective potentials for different l
for l in l_values:
    # L^2 = l(l+1) hbar^2
    V_centrifugal = hc**2 / me * l * (l + 1) / (2 * r**2)

    V_eff = V_coulomb + V_centrifugal

    line, = ax.plot(r, V_eff, linewidth=2,
                    label=fr'Effective potential, $l={l}$')
    ax.axvline(hc / (alpha * me) * l * (l + 1),
               color=line.get_color(), linestyle='--')

ax.set_xlabel(r'$r [\mathrm{nm}]$', fontsize=14)
ax.set_ylabel(r'$V_{\mathrm{eff}}$ [MeV]', fontsize=14)

ax.set_title('Effective radial potential in hydrogen',
             fontsize=15)

ax.set_xlim(r1, r2)
ax.set_ylim(-0.05*keV, 0.1*keV)

ax.axhline(0, color='gray', linewidth=0.8)
ax.grid(True, alpha=0.3)
ax.legend(fontsize=10)

plt.tight_layout()
for extension in ('png', 'pdf'):
    fig.savefig(f'{Path(__file__).stem}.{extension}')
plt.show()
