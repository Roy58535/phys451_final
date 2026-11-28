import matplotlib.pyplot as plt
import numpy as np
from numpy import ndarray

plt.rcParams["text.usetex"] = True

def plot_stationary_circuit_energies(energies:ndarray, ng:ndarray, save_path:str) -> None:
    plt.figure()
    for i in range(len(energies)):
        plt.plot(ng, energies[i], label=rf"$E_{i}$")
    plt.xlabel(r"$n_g\,[\mathrm{2e}]$")
    plt.ylabel(r"$E$")
    plt.legend(loc="upper right")
    plt.savefig(save_path, dpi=300)
    plt.close()

def plot_wavefunction(phi:ndarray, re:ndarray, im:ndarray, save_path:str) -> None:
    plt.figure()
    plt.plot(phi, re ** 2 + im ** 2, label=r"$P(\phi)$")
    plt.plot(phi, re, label=r"$Re(\phi)$")
    plt.plot(phi, im, label=r"$Im(\phi)$")
    plt.xlabel(r"$n_g\,[\mathrm{2e}]$")
    plt.ylabel(r"$E$")
    plt.legend(loc="upper right")
    plt.savefig(save_path, dpi=300)
    plt.close()
