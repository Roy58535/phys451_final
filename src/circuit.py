import numpy as np
from numpy import ndarray

def solve_circuit(EC:float, EJ:float, ng:int, N:int) -> tuple[ndarray, ndarray]:
    """Returns the energy eigenstates"""
    n = np.linspace(-N, N, 2 * N + 1)
    diag = 4 * EC * (n - ng) ** 2
    H0 = np.zeros((2 * N + 1, 2 * N + 1))
    np.fill_diagonal(H0, diag)
    np.fill_diagonal(H0[:, 1:], -EJ / 2)
    np.fill_diagonal(H0[1:, :], -EJ / 2)
    
    energies, states = np.linalg.eigh(H0)
    return energies, states

def build_wavefunction(s:ndarray, phi:ndarray, N:int) -> tuple[ndarray, ndarray]:
    n = np.linspace(-N, N, 2 * N + 1)
    re = np.zeros(phi.size)
    im = np.zeros(phi.size)
    for i in range(n.size):
        re += s[i] / np.sqrt(2 * np.pi) * np.cos(n[i] * phi)
        im += s[i] / np.sqrt(2 * np.pi) * np.sin(n[i] * phi)
    return (re, im)
