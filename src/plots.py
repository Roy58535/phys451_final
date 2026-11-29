import matplotlib.pyplot as plt
import numpy as np
from numpy import ndarray

plt.rcParams["text.usetex"] = True

def plot_stationary_circuit_energies(energies:ndarray, ng:ndarray, save_path:str) -> None:
    """Plots the stationary eigenenergies of a circuit
        Args:
            energies (ndarray): the energy eigenvalues [GHz]
            ng (ndarray): the effective offset charge array [2e]
            save_path (str): desired save path of the figure. Must end in ".png"
    """
    plt.figure()
    for i in range(len(energies)):
        plt.plot(ng, energies[i], label=rf"$E_{i}$")
    plt.xlabel(r"$n_g\,[\mathrm{2e}]$")
    plt.ylabel(r"$E$")
    plt.legend(loc="upper right")
    plt.savefig(save_path, dpi=300)
    plt.close()

def plot_wavefunction(phi:ndarray, re:ndarray, im:ndarray, xlabel:str, save_path:str) -> None:
    """Plots the real part, imaginary part and the probability density of a complex wavefunction.
        Args:
            phi (ndarray): the phase angle array [rad]
            re (ndarray): the real part
            im (ndarray): the imaginary part
            xlabel (str): x label, rf tex expression
            save_path (str): desired save path of the figure. Must end in ".png"
    """

    plt.figure()
    plt.plot(phi, re ** 2 + im ** 2, label=r"$P(\phi)$")
    plt.plot(phi, re, label=r"$Re(\phi)$")
    plt.plot(phi, im, label=r"$Im(\phi)$")
    plt.xlabel(xlabel)
    plt.ylabel(r"$\psi$")
    plt.legend(loc="upper right")
    plt.savefig(save_path, dpi=300)
    plt.close()
