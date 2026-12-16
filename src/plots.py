import matplotlib.pyplot as plt
import numpy as np
import cmath
from numpy import ndarray
from matplotlib import animation

plt.rcParams["text.usetex"] = True
plt.rcParams["text.latex.preamble"] = r"\usepackage{amsmath}"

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
    plt.ylabel(r"$E\,[\mathrm{GHz}]$")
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
    """Plots the drive pulse
        Args:
            t_arr (ndarray): timestamps [s]
            drive (ndarray): drive pulse
            label (str): label
            save_path (str): desired save path of the figure. Must end in ".png"
    """
    plt.figure()
    t_arr = t_arr * 1e9
    plt.plot(t_arr[100:500], drive[100:500], color="mediumturquoise", label=label, linewidth=1)
    plt.xlabel(r"$t\,[\mathrm{ns}]$")
    plt.ylabel(r"$V\,[\mathrm{V}]$")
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
    t_arr = t_arr * 1e9
    plt.plot(t_arr, p0, color="mediumturquoise", label=r"$P(|0\rangle)$")
    plt.plot(t_arr, p1, color="hotpink", label=r"$P(|1\rangle)$")
    plt.xlabel(r"$t\,[\mathrm{ns}]$")
    plt.ylabel(r"$P$")
    plt.legend(loc="upper right")
    plt.savefig(save_path, dpi=300)
    plt.close()

def get_bloch_vector(c0:complex, c1:complex, t:float, omega:float) -> tuple[float, float, float]:
    """Returns the cartesian Bloch vector of a state
        Args:
            c0 (complex): complex amplitude of the 0 state
            c1 (complex): complex amplitude of the 1 state
            t (float): timestamp
            omega (float): global rotation frequency
        Returns:
            tuple[float, float, float]: the (x, y, z) coordinates of the Bloch vector in Cartesian coordinates, with global rotation removed
    """
    xy_rot = 2 * np.conj(c0) * c1 * np.exp(1j * omega * t)
    return (xy_rot.real, xy_rot.imag, abs(c0) ** 2 - abs(c1) ** 2)

def plot_bloch_vector(t_arr:ndarray, c0:ndarray, c1:ndarray, omega:float, save_path:str) -> None:
    """Plots the static Bloch vector on the Bloch sphere
        Args:
            t_arr (ndarray): timestamps [s]
            c0 (ndarray): complex amplitude of the 0 state
            c1 (ndarray): complex amplitude of the 1 state
            omega (float): global rotation frequency
            save_path (str): desired save path of the figure. Must end in ".png"
    """
    fig = plt.figure()
    ax = fig.add_subplot(projection="3d")

    origin = (0, 0, 0)
    theta = np.linspace(0, 2 * np.pi, 50)
    phi = np.linspace(0, np.pi, 50)
    theta, phi = np.meshgrid(theta, phi)

    x = np.cos(theta) * np.sin(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(phi)

    ax.plot_surface(x, y, z, color='black', alpha=0.2, edgecolor='none')
    ax.set_box_aspect([1, 1, 1])

    for i in range(len(t_arr)):
        b = get_bloch_vector(c0[i], c1[i], t_arr[i], omega)
        ax.quiver(*origin, *b, color='crimson', linewidth=2, arrow_length_ratio=0.15)
    fig.savefig(save_path, dpi=300)

def plot_bloch(t_arr:ndarray, c0:ndarray, c1:ndarray, omega:float, save_path:str) -> None:
    """Plots the Bloch sphere representation animation of a 2-state qubit
        Args:
            t_arr (ndarray): timestamps [s]
            c0 (ndarray): complex amplitude of |0>
            c1 (ndarray): complex amplitude of |1>
            omega (float): the global rotation frequency
            save_path (str): desired save path of the figure. Must end in ".gif"
    """

    fig = plt.figure()
    ax = fig.add_subplot(projection="3d")

    origin = (0, 0, 0)
    theta = np.linspace(0, 2 * np.pi, 65)
    phi = np.linspace(0, np.pi, 65)
    theta, phi = np.meshgrid(theta, phi)

    x = np.cos(theta) * np.sin(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(phi)

    ax.plot_surface(x, y, z, color='black', alpha=0.2, edgecolor='none')

    ax.set_box_aspect([1, 1, 1])
    ax.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3), zlim=(-1.3, 1.3))
    ax.set_axis_off()
    off = 1.5
    for x, y, z, ket in (
        (0, 0, off, r"$|0\rangle$"),
        (0, 0, -off, r"$|1\rangle$"),
        (off, 0, 0, r"$|+\rangle$"),
        (-off, 0, 0, r"$|-\rangle$"),
        (0, off + 0.5, 0, r"$|+i\rangle$"),
        (0, -off - 0.5, 0, r"$|-i\rangle$"),
    ):
        ax.text(x, y, z, ket, ha="center", va="center")

    ax.plot([-1, 1], [0, 0], [0, 0], color="black", linewidth=0.6)
    ax.plot([0, 0], [-1, 1], [0, 0], color="black", linewidth=0.6)
    ax.plot([0, 0], [0, 0], [-1, 1], color="black", linewidth=0.6)
    ax.scatter(
        [1, -1, 0, 0, 0, 0],
        [0, 0, 1, -1, 0, 0],
        [0, 0, 0, 0, 1, -1],
        color="black",
        s=10,
        depthshade=False,
    )

    b = get_bloch_vector(c0[0], c1[0], t_arr[0], omega)
    quiver = ax.quiver(*origin, *b, color='crimson', linewidth=2, arrow_length_ratio=0.15)

    def update(frame):
        nonlocal quiver
        # Remove the previous vector arrow
        quiver.remove()

        b = get_bloch_vector(c0[frame], c1[frame], t_arr[frame], omega)
        
        # Draw the updated vector
        quiver = ax.quiver(*origin, *b, color='crimson', linewidth=2, arrow_length_ratio=0.15)
        return quiver,


    ani = animation.FuncAnimation(fig, update, frames=len(c0), interval=10, blit=True) 
    ani.save(save_path, writer="pillow", fps=30, dpi=300)

def plot_infidelity(x_arr:ndarray, infi:ndarray, x_label:str, save_path:str) -> None:
    """Plots the average gate infidelity
        Args:
            t_arr (ndarray): timestamps [s]
            infi (ndarray): average gate infidelity
            x_label (str): x-axis label
            save_path (str): desired save path of the figure. Must end in ".png"
    """
    plt.figure()
    plt.plot(x_arr, infi * 100, color="mediumturquoise")
    plt.xlabel(x_label)
    plt.ylabel(r"$1-F_{avg}\,[\mathrm{\%}]$")
    plt.savefig(save_path, dpi=300)
    plt.close()
