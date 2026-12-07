#!/usr/bin/python

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

MeV = 1.
keV = 1e-3 * MeV
alpha2me = 1/137.**2 * 0.511 * MeV

# Atomic units: hbar = me = e = 4*pi*epsilon0 = 1

# Radial coordinate in Bohr radii
r = np.linspace(0.03, 20, 2000)

# Coulomb potential
V_coulomb = -alpha2me / r

# Angular momentum quantum numbers
l_values = [0, 1, 2, 3]

fig, ax = plt.subplots(figsize=(9, 6))

# Coulomb potential
ax.plot(r, V_coulomb, 'k--', linewidth=1.8,
        label='Coulomb potential')

# Effective potentials for different l
for l in l_values:
    # L^2 = l(l+1) hbar^2
    V_centrifugal = alpha2me * l * (l + 1) / (2 * r**2)

    V_eff = V_coulomb + V_centrifugal

    line, = ax.plot(r, V_eff, linewidth=2,
                    label=fr'Effective potential, $l={l}$')
    ax.axvline(l * (l + 1), color=line.get_color(), linestyle='--')

ax.set_xlabel(r'$r/a_0$', fontsize=14)
ax.set_ylabel(r'$V_{\mathrm{eff}}$ [MeV]', fontsize=14)

ax.set_title('Effective radial potential in hydrogen',
             fontsize=15)

ax.set_xlim(0, 20)
ax.set_ylim(-0.05*keV, 0.1*keV)

ax.axhline(0, color='gray', linewidth=0.8)
ax.grid(True, alpha=0.3)
ax.legend(fontsize=10)

plt.tight_layout()
for extension in ('png', 'pdf'):
    fig.savefig(f'{Path(__file__).stem}.{extension}')
plt.show()
