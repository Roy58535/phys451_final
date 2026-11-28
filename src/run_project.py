from .circuit import *
from .plots import *

EC = 0.30 # Charge Energy [GHz]
EJ = 15.0 # Josephson Junction Energy [GHz]
N = 10 # Cutoff charge number
ng = 0 # Offset charge [2e]

evals, evecs = solve_circuit(EC, EJ, ng, N)
print(f"First three eigenenergies: {evals[:3]} [GHz]")
print(f"First transition energy: {evals[1] - evals[0]} [GHz]")
print(f"Second transition energy: {evals[2] - evals[1]} [GHz]")

# phi = np.linspace(-np.pi, np.pi, 1001)
# re, im = build_wavefunction(s[0], phi, N)
# # print(re)
# # print(im)

# plot_wavefunction(phi, re, im, "./figures/psi_0.png")


