from .circuit import *
from scipy.integrate import solve_ivp
from scipy.constants import hbar
from collections.abc import Callable

def tdse(t, s, e0, e1, n00, n01, n11, g, v0, w):
    """Time independent schrodinger equation with 2 lowest states, input to solve_ivp"""
    c0, c1 = s
    gt = g(t, v0, w)
    dc0dt = -1j / hbar * ((e0 + gt * n00) * c0 + gt * n01 * c1)
    dc1dt = -1j / hbar * (gt * n01.conjugate() * c0 + (e1 + gt * n11) * c1)
    return [dc0dt, dc1dt]

def drive(evals:ndarray, evecs:ndarray, g:Callable[[float, float, float], float], t_arr:ndarray, v0:float, w:float, y0:tuple):
    """Take a 2-state transmon system and solve for drive wave g
        Args:
            evals (ndarray): the 2 lowest eigenenergies [J]
            evecs (ndarray): eigenvectors in the charge basis
            g (function): the drive, as a function of t
            t_arr (ndarray): timestamps [s]
            v0 (float): drive amplitude [V]
            w (float): drive angular frequency [rad/s]
            y0 (tuple): initial condition (c0, c1)
        Returns:
            (ndarray): solution to the time dependent schrodinger equation by solve_ivp
    """
    n00 = get_coupling(0, 0, evecs)
    n01 = get_coupling(0, 1, evecs)
    n11 = get_coupling(1, 1, evecs)

    s_i = y0
    sol = solve_ivp(tdse, (t_arr[0], t_arr[-1]), s_i, t_eval=t_arr, 
                    args=(evals[0], evals[1], n00, n01, n11, g, v0, w), 
                    method="DOP853", max_step=1e-11)
    return sol