"""Can general two-copy preparations beat mean field on the qutrit isotropic state?
From the repository root: bin/light -- .venv/bin/python -B src/mc-ladder/frames.py
Every complex isometry is allowed. All search values are floating-point bits per block.
"""
import json
import subprocess
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import xlogy

import ladder

ROOT = Path(__file__).resolve().parents[2]
SEEDS = (13, 37, 71, 103)
GRAD_TOL = 1e-8
COMPARE_TOL = 1e-9


def qutrit_atoms():
    """Nine subnormalised one-copy matrices, with a distinguished direction each."""
    omega = np.exp(2j * np.pi / 3)
    atoms = []
    for shift in range(3):
        for k in range(3):
            v = np.roll([0, 1, -(omega ** k)], shift) / np.sqrt(2)
            atoms.append((np.eye(3) + np.outer(v, v.conj())) / np.sqrt(54))
    return np.array(atoms)


def bell_atoms():
    matrix = np.einsum("i,ijk->jk", np.sqrt(ladder.BELL_WEIGHTS), ladder.PAULIS) / np.sqrt(2)
    return np.array([p @ matrix @ p / 2 for p in ladder.PAULIS])


def pair_factors(atoms):
    return np.array([np.kron(a, b).ravel() for a in atoms for b in atoms])


def entropy_gradient(frame, factors, side):
    """Row k is an unnormalised amplitude matrix across the two legs."""
    rows = (frame @ factors).reshape((-1, side, side))
    u, s, vh = np.linalg.svd(rows, full_matrices=False)
    mass = (s ** 2).sum(axis=1, keepdims=True)
    s_norm = np.divide(s, np.sqrt(mass), out=np.zeros_like(s), where=mass > 0)
    # s * log(s/sqrt(mass)) also has value zero at a zero singular value.
    weighted_log = xlogy(s, s_norm)
    value = -2 * np.sum(s * weighted_log) / np.log(2)
    derivative = ((u * weighted_log[:, None, :]) @ vh).reshape(len(frame), -1)
    return float(value), (-4 / np.log(2)) * (derivative @ factors.conj().T)


def orthonormalize(trial):
    q, r = np.linalg.qr(trial, mode="reduced")
    diagonal = np.diag(r)
    phases = np.divide(diagonal, abs(diagonal), out=np.ones_like(diagonal), where=diagonal != 0)
    return q * phases


def tangent(frame, direction):
    gram = frame.conj().T @ direction
    return direction - frame @ ((gram + gram.conj().T) / 2)


def split_product(rank, count):
    if count < rank:
        raise ValueError("the number of atoms must reach the rank of the target")
    labels = np.arange(count) % rank
    return np.eye(rank, dtype=complex)[labels] / np.sqrt(np.bincount(labels)[labels, None])


def descend(factors, side, count, seed, start, max_steps):
    rank = factors.shape[0]
    if start not in ("product", "perturbed", "random") or max_steps < 1:
        raise ValueError("choose a supported start and positive step budget")
    reference = split_product(rank, count)
    if start == "product":
        frame = reference
    else:
        rng = np.random.default_rng(seed)
        noise = (rng.normal(size=reference.shape) + 1j*rng.normal(size=reference.shape)) / np.sqrt(2*count)
        frame = orthonormalize(noise if start == "random" else reference + .35*noise)
    value, ambient = entropy_gradient(frame, factors, side)
    initial = value
    step = 1.0
    status = "budget"
    for iteration in range(max_steps + 1):
        gradient = tangent(frame, ambient)
        norm = np.linalg.norm(gradient)
        if norm <= GRAD_TOL:
            status = "gradient"
            break
        if iteration == max_steps:
            break
        direction = -gradient
        if iteration:
            # Transport the previous search direction by tangent projection.
            diff = gradient - tangent(frame, old_grad)
            beta = max(0.0, np.vdot(gradient, diff).real / old_norm**2)
            direction += beta * tangent(frame, old_direction)
        slope = np.vdot(gradient, direction).real
        if slope > -.1 * norm**2:
            direction, slope = -gradient, -norm**2
        while step > 1e-10:
            candidate = orthonormalize(frame + step * direction)
            trial, trial_grad = entropy_gradient(candidate, factors, side)
            if trial <= value + 1e-4 * step * slope:
                break
            step *= .5
        else:
            status = "line search"
            break
        old_grad, old_norm, old_direction = gradient, norm, direction
        frame, value, ambient = candidate, trial, trial_grad
        step = min(1.6*step, 1000)
    rows = frame @ factors
    bary_error = np.max(abs(rows.T @ rows.conj() - factors.T @ factors.conj()))
    frame_error = np.max(abs(frame.conj().T @ frame - np.eye(rank)))
    return {"start": start, "seed": seed, "atoms": count, "max_steps": max_steps,
            "steps": iteration, "stop": status, "initial": initial, "final": value,
            "gradient_norm": float(norm), "max_barycentre_error": float(bary_error),
            "max_isometry_error": float(frame_error)}


def certificate():
    # 2^k <= 3^N < 2^(k+1), exactly, then subtract 1/3 bit.
    denominator = 1_000_000
    floor = (3 ** denominator).bit_length() - 1
    bounds = [Fraction(k, denominator) - Fraction(1, 3) for k in (floor, floor+1)]
    return {"overlap": "8/9", "other_eigenvalue": "1/72", "one_copy_exact": "log2(3)-1/3",
            "N": denominator, "k": floor, "one_copy_interval": list(map(str, bounds)),
            "mean_field_interval": [str(2*x) for x in bounds]}


def experiment(name, atoms):
    rank = len(atoms)**2
    factors = pair_factors(atoms)
    side = atoms.shape[1]**2
    schedules = ([(rank, 240), (108, 200), (rank**2, 24)] if name == "qutrit"
                 else [(rank, 500), (32, 500)])
    runs = []
    for count, budget in schedules:
        starts = [("product", None)]
        for seed in SEEDS if count < 1000 else SEEDS[:1]:
            starts.extend([("random", seed), ("perturbed", seed)])
        for start, seed in starts:
            row = descend(factors, side, count, seed, start, budget)
            runs.append(row)
            print(name, count, start, seed, f"{row['final']:.10f}", flush=True)
    independent = [row for row in runs if row["start"] != "product"]
    return {"runs": runs, "best_all": min(row["final"] for row in runs),
            "best_nonproduct_start": min(row["final"] for row in independent),
            "best_random_start": min(row["final"] for row in runs if row["start"] == "random"),
            "max_barycentre_error": max(row["max_barycentre_error"] for row in runs)}


def main():
    qutrit = experiment("qutrit", qutrit_atoms())
    price = np.log2(3) - 1/3
    qutrit.update(certificate=certificate(), one_copy=price, mean_field=2*price,
                  conditional_entropy_lower=2*(np.log2(3)-ladder.entropy([8/9] + [1/72]*8)))
    # Fang v1, Prop. 12, Eqs. (65)-(67), conditional preprint bound at f=8/9.
    overlap_parameter = 7/9
    u = 2**(1/3) + 2**(-1/3)
    assert 2/3 - 1 < overlap_parameter < 2/(u-1)**2 - 1
    r = brentq(lambda x: 2*x**3 + 15*x*x - 8, 1/np.sqrt(u), 1, xtol=1e-14)
    base = 1 + overlap_parameter + (1-overlap_parameter)*r*r
    per_copy = np.log2(6*(1+overlap_parameter)/base**2) + 3*(1-overlap_parameter)*np.log2(r)
    qutrit.update(fang_conditional_lower=2*per_copy, fang_cubic_root=r)
    bell = experiment("bell", bell_atoms())
    c = 2*max(ladder.BELL_WEIGHTS)-1
    p = (1+np.sqrt(1-c*c))/2
    bell["mean_field"] = 2*ladder.entropy([p, 1-p])
    record = {"command": "bin/light -- .venv/bin/python -B src/mc-ladder/frames.py",
              "commit": subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                                                text=True).strip(),
              "gradient_tolerance": GRAD_TOL, "comparison_tolerance": COMPARE_TOL,
              "qutrit": qutrit, "bell": bell}
    (ROOT / "runs/mc-ladder/frames.json").write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
