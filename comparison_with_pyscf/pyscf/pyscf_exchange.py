"""Independent reference with PySCF (range-separated Gaussian density fitting, all-electron, no real-space grid for orbital products):
PBE bands, <n k|Sigma_x|n k>, <n k|v_xc|n k> with the PBE orbitals and the exact-exchange energy, for the same CP2K basis
file, cell and Gamma-centred k mesh as CP2K. q -> 0 term: exxdiv="ewald" (Madelung constant of the Born-von-Karman
supercell times the occupied density matrix), the same term as "q -> 0 head" of CP2K.
Usage: pyscf_exchange.py <material> <family> <ratio of the even-tempered auxiliary basis> <output .npz>"""
import sys
import time
import numpy as np
from pyscf import df
from pyscf.pbc import gto, dft
from pyscf.pbc import df as pbc_df
from pyscf.pbc.dft import gen_grid
from pyscf.scf import hf
from make_inputs import MATERIALS, FAMILIES, MESH, D

eV = 27.211386245988


def read_cp2k_basis(file, element, name):
    """PySCF basis list [[l, [exponent, c_1, c_2, ...], ...], ...] of the CP2K set <name> of <element>"""
    lines = [x for x in open(file).read().splitlines() if x.strip() and not x.lstrip().startswith(("#", "!"))]
    i = next(i for i, x in enumerate(lines) if x.split()[0].lower() == element.lower() and name in x.split()[1:])
    n_set, i, shells = int(lines[i + 1].split()[0]), i + 2, []
    for _ in range(n_set):
        head = [int(x) for x in lines[i].split()]
        l_min, l_max, n_prim, n_shell = head[1], head[2], head[3], head[4:]
        rows = np.array([[float(x.upper().replace("D", "E")) for x in line.split()] for line in lines[i + 1:i + 1 + n_prim]])
        column = 1
        for l, n in zip(range(l_min, l_max + 1), n_shell):
            keep = np.any(rows[:, column:column + n] != 0.0, axis=1)
            shells.append([l] + [[r[0], *r[column:column + n]] for r in rows[keep]])
            column += n
        i += 1 + n_prim
    return shells


if __name__ == "__main__":
    material, family, beta, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
    t0 = time.time()
    hf.overlap_zero_eigenvalue_threshold = 1e-7    # EPS_EIGVAL of CP2K when the SCF fails with 1e-11 (PySCF default: 1e-6)
    a, atoms, _ = MATERIALS[material]
    file, name = FAMILIES[family]
    cell = gto.Cell()
    cell.a = 0.5 * a * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    cell.atom = [[e, (x * a,) * 3] for e, x in atoms]
    cell.basis = {e: read_cp2k_basis(D + file, e, name) for e, _ in atoms}
    cell.verbose, cell.precision = 4, 1e-10
    cell.build()
    # fractional k = n/3 in the same reciprocal vectors as CP2K
    n = np.arange(MESH) / MESH
    scaled = np.array([[x, y, z] for x in n for y in n for z in n])
    kpts = cell.get_abs_kpts(scaled)
    s_min = min(np.linalg.eigvalsh(s)[0] for s in cell.pbc_intor("int1e_ovlp", kpts=kpts))
    print("smallest eigenvalue of S(k): %.2e" % s_min, flush=True)
    mf = dft.KRKS(cell, kpts).rs_density_fit(auxbasis=df.aug_etb(cell, beta=beta))
    mf.xc, mf.conv_tol, mf.max_cycle = "pbe", 1e-10, 100
    mf.grids = gen_grid.BeckeGrids(cell)
    mf.grids.level = 5
    e_pbe = mf.kernel()
    dm = mf.make_rdm1()
    vxc = mf._numint.nr_rks(cell, mf.grids, "pbe", dm, kpts=kpts)[2]
    n_ao, n_occ = cell.nao, cell.nelectron // 2
    # the SCF stores the integrals only for equal k points; the exchange needs all pairs
    fitting = pbc_df.RSDF(cell, kpts)
    fitting.auxbasis = mf.with_df.auxbasis
    fitting.build(j_only=False)
    vk = fitting.get_jk(dm, kpts=kpts, with_j=False, exxdiv="ewald")[1]
    e_exx = -0.25 * np.einsum("kij,kji->", vk, dm).real / len(kpts)
    sigma_x = [np.einsum("mi,mn,ni->i", c.conj(), -0.5 * v, c).real * eV for c, v in zip(mf.mo_coeff, vk)]
    v_xc = [np.einsum("mi,mn,ni->i", c.conj(), v, c).real * eV for c, v in zip(mf.mo_coeff, vxc)]
    e = [np.asarray(x) * eV for x in mf.mo_energy]
    m = min(len(x) for x in e)
    np.savez(out, k=scaled, e=np.array([x[:m] for x in e]), sigma_x=np.array([x[:m] for x in sigma_x]),
             v_xc=np.array([x[:m] for x in v_xc]), e_pbe=e_pbe, e_exx=e_exx, n_occ=n_occ, converged=mf.converged, s_min=s_min,
             mo_coeff=np.array([c[:, :m] for c in mf.mo_coeff]))
    print("RESULT %s %s beta %.2f AO %d orbitals %d aux %d converged %s E_PBE %.8f E_EXX %.8f time %.0f s" %
          (material, family, beta, n_ao, m, mf.with_df.auxcell.nao, mf.converged, e_pbe, e_exx, time.time() - t0))
    e_hf = np.array([x[:m] + s[:m] - v[:m] for x, s, v in zip(e, sigma_x, v_xc)])
    print("PBE gap %.4f HF gap %.4f eV; at Gamma: PBE %.4f HF %.4f eV" % (
        min(x[n_occ] for x in e) - max(x[n_occ - 1] for x in e), e_hf[:, n_occ:].min() - e_hf[:, :n_occ].max(),
        e[0][n_occ] - e[0][n_occ - 1], e_hf[0, n_occ:].min() - e_hf[0, :n_occ].max()))
