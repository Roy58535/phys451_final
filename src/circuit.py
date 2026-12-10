import numpy as np
from numpy import ndarray

def solve_circuit(EC:float, EJ:float, ng:float, N:int) -> tuple[ndarray, ndarray]:
    """Calculate and return the eigenstates of a given transmon circuit.
        Args:
            EC (float): the charging energy of a single electron e^2 / 2C [GHz]
            EJ (float): the Josephson energy [GHz]
            ng (float): the effective offset charge [2e]
            N (int): cutoff charge of numerical approximations in the charge basis [2e]
        Returns:
            tuple[ndarray, ndarray]: (energies, states) where `energies` is the energy eigenvalues and `states` is the eigenvectors in the charge basis, both found by diagonalization.
    """
    n = np.linspace(-N, N, 2 * N + 1)
    diag = 4 * EC * (n - ng) ** 2
    H0 = np.zeros((2 * N + 1, 2 * N + 1))
    np.fill_diagonal(H0, diag)
    np.fill_diagonal(H0[:, 1:], -EJ / 2)
    np.fill_diagonal(H0[1:, :], -EJ / 2)
    
    energies, states = np.linalg.eigh(H0)
    return energies, states

def build_wavefunction(evec:ndarray, phi:ndarray) -> tuple[ndarray, ndarray]:
    """Builds the phase space wavefunction from energy eigenvectors
        Args:
            evec (ndarray): the eigenvector in charge space
            phi (ndarray): phi coordinates [rad]
        Returns:
            tuple[ndarray, ndarray]: (re, im) where `re` is the real part of the wavefunction and `im` is the imaginary part of the wavefunction
    """
    N = evec.size // 2
    n = np.linspace(-N, N, 2 * N + 1)
    re = np.zeros(phi.size)
    im = np.zeros(phi.size)
    for i in range(n.size):
        re += evec[i] / np.sqrt(2 * np.pi) * np.cos(n[i] * phi)
        im += evec[i] / np.sqrt(2 * np.pi) * np.sin(n[i] * phi)
    return (re, im)

def get_coupling(i:int, j:int, evecs:ndarray) -> complex:
    """Calculates the coupling coefficient from j to i state.
        Args:
            i (int): target state
            j (int): origin state
            evecs (ndarray): eigenvectors in the charge basis
        Returns:
            (complex): the coupling coefficient <i|n|j>
    """
    cutoff = evecs.shape[0] // 2
    charges = np.arange(-cutoff, cutoff + 1)
    return np.vdot(evecs[:, i], charges * evecs[:, j])