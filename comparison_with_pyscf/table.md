# Exact-exchange energy E^EXX of CP2K (RI-RS RPA, all-electron) compared with PySCF

Crystals: Si (diamond structure, *a* = 5.431 Å), ZnO (zinc blende, 4.584 Å), GaAs (5.653 Å), 2 atoms per cell, each with seven
published all-electron basis sets. Both codes use the same basis-set file, the same cell and the same Γ-centred 3x3x3 k mesh,
PBE orbitals, and the same treatment of the q → 0 term. The mesh is not converged; the comparison is made on this one mesh.

- CP2K: `SEPARATE_CORE_VALENCE_BASIS 20`, `RI_AO_RATIO 10` (default 3), `RS_AO_RATIO 24`, `FROZEN_CORE_BELOW_VBM`
  200 eV (GaAs 250 eV). The RPA runs start from the wavefunction of the SCF run in `scf/`.
- PySCF 2.15.1: range-separated Gaussian density fitting (RSDF), even-tempered auxiliary basis with ratio 2.0,
  no real-space grid for the orbital products (`pyscf/pyscf_exchange.py`).

## Results

Energies in Ha per cell, differences in mHa per cell (1 mHa = 27.2 meV).

| crystal | basis set | PySCF | CP2K before | CP2K now | before − PySCF | now − PySCF |
|---|---|---|---|---|---|---|
| Si | def2-SVP | −40.761930 | – | −40.762397 | – | −0.5 |
| Si | 6-31G\* | −40.797302 | – | −40.797952 | – | −0.6 |
| Si | SVP-MOLOPT-PBE-ae | −40.770393 | −40.770756 | −40.770759 | −0.4 | −0.4 |
| Si | cc-pVDZ | −40.787455 | −40.787338 | −40.788134 | 0.1 | −0.7 |
| Si | pc-1 | −40.778069 | – | −40.778797 | – | −0.7 |
| Si | pob-TZVP | −40.738353 | – | −40.739504 | – | −1.2 |
| Si | def2-TZVP | −40.792589 | – | −40.793199 | – | −0.6 |
| ZnO | def2-SVP | −77.857766 | −77.875987 | −77.858718 | −18.2 | −1.0 |
| ZnO | 6-31G\* | −77.858160 | −77.880335 | −77.860335 | −22.2 | −2.2 |
| ZnO | SVP-MOLOPT-PBE-ae | −77.589283 | −77.607989 | −77.590677 | −18.7 | −1.4 |
| ZnO | cc-pVDZ | −77.861219 | −77.860138 | −77.862805 | 1.1 | −1.6 |
| ZnO | pc-1 | −77.836522 | −77.834462 | −77.837548 | 2.1 | −1.0 |
| ZnO | pob-TZVP | −77.854616 | −77.874947 | −77.856504 | −20.3 | −1.9 |
| ZnO | def2-TZVP | −77.850311 | −77.870116 | −77.852008 | −19.8 | −1.7 |
| GaAs | def2-SVP | −154.922533 | −154.960828 | −154.923823 | −38.3 | −1.3 |
| GaAs | 6-31G\* | −154.859988 | −154.905009 | −154.861893 | −45.0 | −1.9 |
| GaAs | SVP-MOLOPT-PBE-ae | −154.869858 | −154.909726 | −154.871469 | −39.9 | −1.6 |
| GaAs | cc-pVDZ | −154.849554 | −154.851830 | −154.849718 | −2.3 | −0.2 |
| GaAs | pc-1 | −154.916987 | −154.951096 | −154.918288 | −34.1 | −1.3 |
| GaAs | pob-TZVP | −154.924520 | −154.965614 | −154.926660 | −41.1 | −2.1 |
| GaAs | def2-TZVP | −154.921662 | −154.962531 | −154.923407 | −40.9 | −1.7 |

- **CP2K before**: earlier version of the pull request, unweighted fit of the diffuse part of each function, no correction of the
  radial sum. Run for 16 of the 21 cases; "–" means not run. Largest difference 45.0 mHa (GaAs, 6-31G\*); 11 of the 14 ZnO and GaAs cases
  differ by more than 4 mHa (2 mHa per atom).
- **CP2K now**: this pull request, i.e. fit with the weight r⁸ and correction of the radial sum at r = r′ (kink of the Coulomb
  kernel). Largest difference 2.2 mHa (ZnO, 6-31G\*). All 21 differences are negative; the reason is not known.

The two changes were made together here, so the table does not show how much each of them contributes.
These results need `RI_AO_RATIO 10`. With the default 3 the auxiliary basis is too small for this accuracy in ZnO and GaAs.

## Three further changes in the program used for "CP2K now"

The runs "CP2K now" were made with this pull request plus three changes that are **not** part of it:

- **A**: RPA removes the same nearly linearly dependent combinations of basis functions as the SCF (threshold `EPS_EIGVAL` of the
  SCF, here 1e-11, instead of a fixed 1e-12).
- **C**: a warning when an occupied band is not well described by the diffuse functions. Only a message.
- **D**: RPA no longer takes over settings of a `GW` section in the same input.

The runs "CP2K before" contain A and C. None of the three can act in these 21 cases: the smallest eigenvalue of the overlap matrix
is 6e-8 (ZnO, def2-TZVP; PySCF outputs), far above both thresholds, so nothing is removed; C changes no number; no
input has a `GW` section. Check: 10 of the 21 cases were also run with this pull request alone (`cp2k_now_without_A_C_D/`,
24 MPI ranks with 8 threads, another computer; the runs with A, C, D used 4 ranks with 4 threads or 16 ranks with 8 threads).
E^EXX in Ha per cell:

| crystal | basis set | with A, C, D | without A, C, D | difference (mHa) |
|---|---|---|---|---|
| Si | cc-pVDZ | −40.78813438 | −40.78813471 | 0.0003 |
| ZnO | 6-31G\* | −77.86033550 | −77.86033560 | 0.0001 |
| ZnO | SVP-MOLOPT-PBE-ae | −77.59067677 | −77.59067456 | −0.0022 |
| ZnO | cc-pVDZ | −77.86280470 | −77.86280533 | 0.0006 |
| ZnO | pc-1 | −77.83754758 | −77.83748982 | −0.0578 |
| ZnO | def2-TZVP | −77.85200776 | −77.85200782 | 0.0001 |
| GaAs | 6-31G\* | −154.86189299 | −154.86189341 | 0.0004 |
| GaAs | SVP-MOLOPT-PBE-ae | −154.87146935 | −154.87147634 | 0.0070 |
| GaAs | cc-pVDZ | −154.84971846 | −154.84971972 | 0.0013 |
| GaAs | pc-1 | −154.91828770 | −154.91830493 | 0.0172 |

The largest difference is 0.06 mHa (ZnO, pc-1). It comes from the SCF, not from A, C or D: the runs without A, C, D did a new SCF from
the atomic guess, the others read the wavefunction in `scf/`, and both stop anywhere below `EPS_SCF` 1e-5. With A, C, D and a new
SCF from the atomic guess (`cp2k_now_new_SCF/ZnO/pc-1/`), E^EXX is −77.83748982 Ha, the same as without A, C, D. This was
repeated for ZnO, pc-1 only.

The other 11 cases were not run without A, C and D.

## Files

| folder | content |
|---|---|
| `cp2k_now/`, `cp2k_before/`, `cp2k_now_without_A_C_D/` | input and output (xz-compressed) of each RPA run |
| `cp2k_now_new_SCF/` | ZnO, pc-1 repeated with a new SCF from the atomic guess |
| `scf/` | input and output of the SCF run whose wavefunction the RPA runs read |
| `pyscf/` | script, its helper `make_inputs.py` (crystals, basis sets), output of each run; E^EXX is in the line `RESULT` |
| `data/` | basis-set and potential files named in the inputs: `EMSL_BASIS_SETS`, `BASIS_MOLOPT_UZH`, `BASIS_pob` and `ALL_POTENTIALS` are the files of CP2K, `BSE_*.cp2k` were downloaded from the Basis Set Exchange |

6-31G\* is called `6-31Gx` in file names. Paths, user and host names are replaced by `<run_dir>`, `<path>`, `<user>` and `<host>`: set
`<run_dir>` in the inputs to this folder. Start with the input in `scf/`; the RPA inputs read the wavefunction file `gw-RESTART.kp` that it writes. The git
revision numbers in the outputs are those of local builds and are not in the CP2K repository.
