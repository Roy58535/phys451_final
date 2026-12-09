from .circuit import *
from .plots import *
from .drive import *
from scipy.constants import e, h

EC = 0.30 # Charge Energy [GHz]
EJ = 15.0 # Josephson Junction Energy [GHz]
N = 10 # Cutoff charge number
ng = 0 # Offset charge [2e]
Csum = e ** 2 / (2 * EC * 1e9 * h) # Total effective capacitance to ground [F]
Cd = Csum * 0.01 # Effective drive capacitance to ground [F]
V0 = 1.901e-6 # Drive amplitude [V]

evals, evecs = solve_circuit(EC, EJ, ng, N)
print(f"First three eigenenergies: {evals[:3]} [GHz]")
print(f"First transition energy: {evals[1] - evals[0]} [GHz]")
print(f"Second transition energy: {evals[2] - evals[1]} [GHz]")

# Plot first three eigenenergies with respect to ng
# ng_arr = np.linspace(-2, 2, 101)
# e_ng_arr = np.zeros((3, 101))
# for i in range(101):
#     evals_ng_arr, evecs_ng_arr = solve_circuit(EC, EJ, ng_arr[i], N)
#     e_ng_arr[:, i] = evals_ng_arr[:3]
# plot_stationary_circuit_energies(e_ng_arr, ng_arr, "./figures/energy_ng.png")

omega_ref = 2 * np.pi * (evals[1] - evals[0]) * 1e9

# # Build the phase space wavefunction
# phi = np.linspace(-np.pi, np.pi, 1001)
# re, im = build_wavefunction(evecs[:, 0], phi)
# print(re)
# print(im)

# plot_wavefunction(phi, re, im, r"$\phi$","./figures/psi_0.png")

# Square envelope
def s_square(t):
    if (t > 10e-9) and (t < 60e-9):
        return 1
    return 0

# X gate drive
def g_x(t):
    Vd = V0 * s_square(t) * np.cos(t * omega_ref)
    return (2 * e * Cd) / Csum * Vd


t_arr = np.linspace(0, 100e-9, 1001)
sol = drive((evals[:2] - evals[0]) * 1e9 * h, evecs, g_x, t_arr)
c0, c1 = sol.y

p0 = abs(c0) ** 2
p1 = abs(c1) ** 2
x_gate = np.zeros(1001)
for i in range(1001):
    x_gate[i] = g_x(t_arr[i])

plot_drive(t_arr, x_gate, r"$\mathrm{X gate}$", "./figures/x_gate.png")
plot_state_prob(t_arr, p0, p1, "./figures/drive.png")


c0_draw_bloch = c0[0:800:10]
c1_draw_bloch = c1[0:800:10]
# plot_bloch(t_arr[000:800:10], c0_draw_bloch, c1_draw_bloch, omega_d, "./figures/x_gate_bloch.gif")
