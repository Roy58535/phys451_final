from .circuit import *
from .plots import *
from .drive import *
from scipy.constants import e, h

EC = 0.30 # Charge Energy [GHz]
EJ = 15.0 # Josephson Energy [GHz]
N = 10 # Cutoff charge number
ng = 0 # Offset charge [2e]
Csum = e ** 2 / (2 * EC * 1e9 * h) # Total effective capacitance to ground [F]
Cd = Csum * 0.01 # Effective drive capacitance to ground [F]
V0 = 1.901e-6 # Drive amplitude [V]
X = np.array([[0, 1], [1, 0]])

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
def g_x(t, v0, w):
    Vd = v0 * s_square(t) * np.cos(t * w)
    return (2 * e * Cd) / Csum * Vd

energies_j = (evals[:2] - evals[0]) * 1e9 * h
t_arr = np.linspace(0, 100e-9, 1001)
sol = drive((evals[:2] - evals[0]) * 1e9 * h, evecs, g_x, t_arr, V0, omega_ref, (1 + 0j, 0 + 0j))
c0, c1 = sol.y

p0 = abs(c0) ** 2
p1 = abs(c1) ** 2
x_gate = np.zeros(1001)
for i in range(1001):
    x_gate[i] = g_x(t_arr[i], V0, omega_ref)

plot_drive(t_arr, x_gate, r"$\mathrm{X gate}$", "./figures/x_gate.png")
plot_state_prob(t_arr, p0, p1, "./figures/drive.png")


c0_draw_bloch = c0[0:800:10]
c1_draw_bloch = c1[0:800:10]
# plot_bloch(t_arr[000:800:10], c0_draw_bloch, c1_draw_bloch, omega_d, "./figures/x_gate_bloch.gif")

V0_err = np.linspace(-V0 * 0.5, V0 * 0.5, 100) + V0
F_avg = np.zeros(100)
t_gate = t_arr[t_arr <= 60e-9]
for i in range(100):
    sol0 = drive(energies_j, evecs, g_x, t_gate, V0_err[i], omega_ref, (1 + 0j, 0 + 0j))
    sol1 = drive(energies_j, evecs, g_x, t_gate, V0_err[i], omega_ref, (0 + 0j, 1 + 0j))
    U_lab = np.column_stack((sol0.y[:, -1], sol1.y[:, -1]))
    U_rot = np.diag([1, np.exp(1j * omega_ref * sol0.t[-1])]) @ U_lab
    F_avg[i] = (abs(np.trace(X.conj().T @ U_rot))**2 + 2) / 6

x_infidelity = 1 - F_avg
plot_infidelity(V0_err - V0, x_infidelity, r"$V_{0, \text{err}}\,[\mathrm{V}]$", "./figures/gate_infidelity_V0.png")

wd_err = np.linspace(-omega_ref * 0.05, omega_ref * 0.05, 1000) + omega_ref
F_avg = np.zeros(1000)
for i in range(1000):
    print(f"Progress: {i}")
    sol0 = drive(energies_j, evecs, g_x, t_gate, V0, wd_err[i], (1 + 0j, 0 + 0j))
    sol1 = drive(energies_j, evecs, g_x, t_gate, V0, wd_err[i], (0 + 0j, 1 + 0j))
    U_lab = np.column_stack((sol0.y[:, -1], sol1.y[:, -1]))
    U_rot = np.diag([1, np.exp(1j * omega_ref * sol0.t[-1])]) @ U_lab
    F_avg[i] = (abs(np.trace(X.conj().T @ U_rot))**2 + 2) / 6

x_infidelity = 1 - F_avg
plot_infidelity(wd_err - omega_ref, x_infidelity, r"$\omega_{d, \text{err}}\,[\mathrm{rad/s}]$", "./figures/gate_infidelity_wd.png")

