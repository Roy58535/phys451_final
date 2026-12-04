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

def plot_drive(t_arr:ndarray, drive:ndarray, label:str, save_path:str) -> None:
    plt.figure()
    t_arr *= 1e9
    plt.plot(t_arr[100:500], drive[100:500], color="mediumturquoise", label=label, linewidth=1)
    plt.xlabel(r"$t\,[\mathrm{ns}]$")
    plt.ylabel(r"$V\,[\mathrm{V}]$")
    # plt.legend(loc="upper right")
    plt.savefig(save_path, dpi=300)
    plt.close()

def plot_state_prob(t_arr:ndarray, p0:ndarray, p1:ndarray, save_path:str) -> None:
    """Plots the probability of measuring 2 states of the system
        Args:
            t_arr (ndarray): timestamps [s]
            p0 (ndarray): probability of measuring |0>
            p1 (ndarray): probability of measuring |1>
            save_path (str): desired save path of the figure. Must end in ".png"
    """
    plt.figure()
    t_arr *= 1e9
    plt.plot(t_arr, p0, color="mediumturquoise", label=r"$P(|0\rangle)$")
    plt.plot(t_arr, p1, color="hotpink", label=r"$P(|1\rangle)$")
    plt.xlabel(r"$t\,[\mathrm{ns}]$")
    plt.ylabel(r"$P$")
    plt.legend(loc="upper right")
    plt.savefig(save_path, dpi=300)
    plt.close()
