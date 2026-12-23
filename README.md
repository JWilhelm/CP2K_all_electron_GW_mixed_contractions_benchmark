# All-electron RI-RS G₀W₀ in CP2K: contracted functions with steep and diffuse exponents

Inputs and outputs for the CP2K pull request that splits every AO function ϕ_μ = v_μ + h_μ into a diffuse part v_μ
(least-squares fit of ϕ_μ with the weight r⁸ by all diffuse primitives, exponents at or below `GW%SEPARATE_CORE_VALENCE_BASIS`, of its set and l)
and a steep part h_μ, for all-electron G₀W₀ with `GW%FROZEN_CORE_BELOW_VBM`.

- Current CP2K master: commit `c81a53b47` (22 Dec 2026). The runs of the current CP2K master
  were made with it. The final version of this pull request (sections 2-9) was applied to commit `699288fad`; the 40 runs of
  section 1 were made with an earlier version (see below).
- Pull request: `pull_request.diff` (applied on top of the current CP2K master).
- Units: eV. Gaps are "indirect / direct" as printed by CP2K. All k meshes are Γ-centred.
- Cluster paths, user and host names in the outputs are replaced by `<run_dir>`, `<user>`, `<host>`.

## 1. The 40 H, Li and Be compounds of the GW benchmark set (`current_master_40_materials/`)

All 40 compounds of the set that contain H, Li or Be treated without pseudopotential (basis `QZ-RPA-AE` of
`data/BASIS_QZ_RPA`, the other elements with `QZ-RPA` and GTH pseudopotentials). The `QZ-RPA-AE` sets of H, Li and Be
contain contracted functions with exponents above and below 10 bohr⁻². Each input is the production input with the
k mesh reduced to 2x2x2 (the current CP2K master stops before the first GW step, so the mesh does not matter).

Current CP2K master: not implemented for all 40 (each output ends with
`GW%SEPARATE_CORE_VALENCE_BASIS: set 1 of basis set QZ-RPA-AE has exponents below and above 1.000E+01 bohr^-2; every
contracted function must be a core or a valence function.`).

| compound | k mesh (production) | current CP2K master | this pull request (QZ-RPA all-electron) | aug-TZVP-MOLOPT-GTH tier 2, GTH pseudopotentials |
|---|---|---|---|---|
| Be₂C (Fm-3m) | 16x16x16 | not implemented | 2.090 | 2.084 |
| BeCl₂ (Ibam) | 8x8x8 | not implemented | 9.537 | 9.426 |
| BeF₂ (P6₂22) | 10x10x9 | not implemented | 13.332 ¹ | 12.969 |
| BeO (F-43m) | 18x18x18 | not implemented | 9.832 | 9.860 |
| BeO (Fm-3m) | 19x19x19 | not implemented | 10.754 | 10.777 |
| BeO (P4₂/mnm) | 11x11x18 | not implemented | 10.141 ¹ | 10.158 |
| BeO (P6₃mc) | 18x18x11 | not implemented | 10.550 | 10.575 |
| BeSe (F-43m) | 13x13x13 | not implemented | 3.954 | 3.838 |
| BeSe (P6₃/mmc) | 14x14x9 | not implemented | 1.073 | 1.076 |
| BeS (F-43m) | 14x14x14 | not implemented | 4.809 | 4.675 |
| BeTe (F-43m) | 12x12x12 | not implemented | 2.958 | 2.789 |
| BeTe (P6₃mc) | 12x12x8 | not implemented | 3.095 | 3.026 |
| CaHN (I4mm) | 13x13x13 | not implemented | 3.615 | 3.652 |
| Ca(OH)₂ (P-3m1) | 14x14x10 | not implemented | 7.055 | 7.072 |
| NH₄Cl (P-43m) | 13x13x13 | not implemented | 7.919 | 7.929 |
| Li₂CN₂ (I4/mmm) | 10x10x10 | not implemented | 6.068 | 6.056 |
| Li₂HfN₂ (P-3m1) | 15x15x9 | not implemented | 3.214 | 3.288 |
| Li₂HfO₃ (C2/m) | 9x9x15 | not implemented | 6.536 | 6.633 |
| Li₂O₂ (P6₃/mmc) | 16x16x7 | not implemented | 5.297 ¹ | 5.261 |
| Li₂S (Fm-3m) | 12x12x12 | not implemented | 5.245 | 5.188 |
| Li₂SnN₂ (P-3m1) | 15x15x9 | not implemented | 3.097 | 3.080 |
| Li₂ZrN₂ (P-3m1) | 15x15x9 | not implemented | 2.748 | 2.818 |
| Li₃P (P6₃/mmc) | 12x12x7 | not implemented | 1.647 | 1.677 |
| Li₃Sb (P6₃/mmc) | 11x11x6 | not implemented | 1.063 | 1.060 |
| LiAlO₂ (R-3m) | 10x10x10 | not implemented | 9.495 | 9.510 |
| LiBO₂ (I-42d) | 11x11x11 | not implemented | 10.383 | 10.390 |
| LiBr (Fm-3m) | 13x13x13 | not implemented | 7.174 | 7.079 |
| LiBr (P6₃mc) | 12x12x8 | not implemented | 7.418 | 7.281 |
| LiCl (Fm-3m) | 14x14x14 | not implemented | 9.190 | 9.244 |
| LiCl (P6₃mc) | 12x12x8 | not implemented | 8.940 | 8.968 |
| LiF (Fm-3m) | 17x17x17 | not implemented | 13.284 | 13.195 |
| LiOH (Aem2) | 14x14x11 | not implemented | 7.628 | 7.640 |
| LiI (Fm-3m) | 12x12x12 | not implemented | 5.958 | 5.966 |
| LiMgBN₂ (I-4m2) | 10x10x10 | not implemented | 4.476 | 4.472 |
| LiMgN (F-43m) | 14x14x14 | not implemented | 3.787 | 3.830 |
| MgBeN₂ (P-3m1) | 16x16x10 | not implemented | 5.878 | 5.883 |
| MgH₂ (P4₂/mnm) | 11x11x16 | not implemented | 5.924 | 5.886 |
| Mg(OH)₂ (P-3m1) | 15x15x11 | not implemented | 7.645 | 7.672 |
| NaH (Fm-3m) | 14x14x14 | not implemented | 6.222 | 6.143 |
| NaOH (P2₁) | 14x15x9 | not implemented | 6.755 | 6.701 |

Last two columns: G₀W₀@PBE indirect gap on the production k mesh. All 40 runs of this pull request used the current CP2K master with this pull request (Otus, 4 nodes each), in an earlier version, which differs by the fit of the diffuse part (compared in the next section), the Boys function of CP2K in place of an own series for the potential of the compensation Gaussians (mathematically the same function), named constants, and the interaction radii of the diffuse parts of elements without steep primitives, now computed with the GW threshold `EPS_FILTER` as for all other elements; the GW regtests give the same values with both; the three marked ¹ (BeF₂, BeO P4₂/mnm, Li₂O₂) additionally contain the separate fix of the sum over MPI ranks in `valence_compensation_exchange`, without which the current CP2K master stops with an MPI error once that array exceeds 2³¹ elements. Inputs and outputs: `pull_request_40_materials/` (output and band structure file compressed with xz). Two of the 40 were rerun with a later version (same fit as the 40 runs) on the current CP2K master `c81a53b47` (which adds RPA forces through the steep terms and half-shifted k meshes) and give the same gaps: BeTe (F-43m) 2.958 / 4.680 eV and LiI (Fm-3m) 5.958 / 5.968 eV.

### Final version on the production k meshes (`final_version_production_meshes/`)

The 40 runs above fitted the diffuse part v_μ by the diffuse parts of the contracted functions, without a weight. The final
version of this pull request fits it by all diffuse primitives of the set and l with the weight r⁸, and corrects the radial
integrals for the kink of the Coulomb kernel (section 7). Ten of the 40 compounds were run again with the final version, on the
production k mesh and with the same inputs. The gaps change by at most 24 meV. G₀W₀@PBE indirect gaps, eV:

| compound | k mesh | the 40 runs | final version |
|---|---|---|---|
| BeF₂ (P6₂22) | 10x10x9 | 13.332 | 13.350 |
| Be₂C (Fm-3m) | 16x16x16 | 2.090 | 2.091 |
| LiF (Fm-3m) | 17x17x17 | 13.284 | 13.289 |
| LiCl (Fm-3m) | 14x14x14 | 9.190 | 9.186 |
| LiBr (Fm-3m) | 13x13x13 | 7.174 | 7.172 |
| LiI (Fm-3m) | 12x12x12 | 5.958 | 5.956 |
| Li₂S (Fm-3m) | 12x12x12 | 5.245 | 5.245 |
| LiMgN (F-43m) | 14x14x14 | 3.787 | 3.811 |
| MgH₂ (P4₂/mnm) | 11x11x16 | 5.924 | 5.921 |
| NaH (Fm-3m) | 14x14x14 | 6.222 | 6.220 |

The folder `fit_by_all_diffuse_primitives/` holds an intermediate version (all diffuse primitives, no weight) of the six Li compounds.

## 2. Σˣ at k-points outside the SCF k mesh (`LiH_band_path/`)

Input: regtest `QS/regtest-gw-realspace-kp/25_RIRS_G0W0_PBE_LiH_all_electron_frozen_core.inp` of the current CP2K
master (2x2x2 mesh, contractions without mixed exponents, so the current CP2K master runs) with a band path from Γ
along a* through k-points next to Γ to X. Only Γ and X are on the SCF k mesh. Valence band (n = 2), eV:

| k (units of a*) | Σˣ current CP2K master | Σˣ this pull request | G₀W₀ current CP2K master | G₀W₀ this pull request |
|---|---|---|---|---|
| Γ (SCF mesh) | −14.034 | −14.034 | −7.066 | −7.066 |
| 0.001 | −118.627 | −14.034 | −112.770 | −7.066 |
| 0.01 | −11.709 | −14.034 | −5.021 | −7.066 |
| 0.05 | −10.668 | −14.032 | −4.079 | −7.065 |
| 0.125 | −10.612 | −14.023 | −4.031 | −7.059 |
| 0.25 | −10.582 | −14.011 | −4.012 | −7.056 |
| X (SCF mesh) | −14.027 | −14.027 | −7.082 | −7.082 |

Conduction band (n = 3) at k = 0.001: Σˣ −347.810 eV (current CP2K master), −1.227 eV (this pull request; −1.227 eV at Γ).
G₀W₀ gap: −66197.445 / −66162.842 eV (current CP2K master), 13.898 / 13.913 eV (this pull request).

The current CP2K master leaves out the q → 0 term of the steep functions at k-points outside the mesh, and evaluates
the Coulomb interaction of the compensation charges there as a reciprocal-space sum whose term 4π/(Ω|k − k'|²)
diverges next to a mesh point k'. This pull request adds the q → 0 term at every k and interpolates the Coulomb
interaction of the compensation charges from the k mesh, in the same way as the RI-RS Coulomb interaction of the
diffuse functions. On a 3x3x3 mesh the same path gives Σˣ from −13.998 eV (Γ) to −13.995 eV (X) with this pull request.

BeO (zinc blende, F-43m, two atoms in the cell, Be and O at different positions), 4x4x4 mesh, QZ-RPA-AE (mixed
contractions), this pull request (`BeO_band_path/`), eV:

| k | Σˣ, valence band | Σˣ, conduction band | G₀W₀, valence band | G₀W₀, conduction band |
|---|---|---|---|---|
| Γ (mesh) | −26.443 | −8.358 | 2.953 | 13.650 |
| (0.001, 0, 0) | −26.443 | −8.358 | 2.950 | 13.650 |
| (0.01, 0, 0) | −26.442 | −8.362 | 2.949 | 13.656 |
| (0.05, 0, 0) | −26.423 | −8.460 | 2.924 | 13.805 |
| (1/8, 0, 0) | −26.330 | −8.708 | 2.795 | 14.467 |
| (1/4, 0, 0) (mesh) | −26.119 | −8.532 | 2.453 | 15.960 |
| X (mesh) | −24.858 | −5.315 | 0.178 | 12.955 |

The conduction band dips between Γ and (1/4, 0, 0). The same path on an 8x8x8 mesh (`BeO_band_path_8x8x8/`), where
(1/8, 0, 0) is a mesh point, shows the same dip, so it is the band and not the interpolation. Σˣ of the conduction
band, eV:

| k | 4x4x4 | 8x8x8 |
|---|---|---|
| Γ | −8.358 (mesh) | −8.503 (mesh) |
| (1/16, 0, 0) | | −8.644 |
| (1/8, 0, 0) | −8.708 | −8.823 (mesh) |
| (3/16, 0, 0) | | −8.797 |
| (1/4, 0, 0) | −8.532 (mesh) | −8.594 (mesh) |
| X | −5.315 (mesh) | −5.427 (mesh) |

## 3. NaH without a core band (`NaH_no_core_band/`)

NaH, 4x4x4, H all-electron with the `QZ-RPA-AE` contractions written as separate functions (`BASIS_QZ_RPA_AE_SPLIT`,
no mixed contraction, so the current CP2K master runs), Na with GTH-PBE-q9, `FROZEN_CORE_BELOW_VBM 200 eV` (no band
below it), `SEPARATE_CORE_VALENCE_BASIS 30`.

| | HF gap | G₀W₀ gap |
|---|---|---|
| current CP2K master | 11.484 / 12.672 | 6.433 / 7.323 |
| this pull request | 11.484 / 12.672 | 6.433 / 7.323 |

The current CP2K master already includes the exchange with the two steep H functions (exponents 706 and 106 bohr⁻²)
when no band lies below `FROZEN_CORE_BELOW_VBM` (an older master gave 6.300 / 7.191 eV). For a basis without mixed
contractions this pull request gives the same result.

## 4. NaH with the mixed contractions, 4x4x4 (`NaH_4x4x4_mixed_contractions/`)

This pull request: G₀W₀ 6.310 / 7.243, HF 11.370 / 12.568 (current CP2K master: not implemented).

## 5. Regtest 25 (`regtest_25/`)

The second Li s function of `25_RIRS_G0W0_PBE_LiH_all_electron_frozen_core.inp` now mixes a primitive with exponent
15 bohr⁻² with two diffuse ones (2.45 and 1.2 bohr⁻²). Current CP2K master: not implemented. The band path of the test
now also has the point Q = (1/4, 0, 0), which is not on the SCF k mesh; a new matcher (`GW_Sigma_x_band_2_kpoint_2` in
`tests/matchers.toml`) reads Σˣ of the valence band at Q from `bandstructure_SCF_and_G0W0`.

| | G₀W₀ gap | Σˣ, valence band at Q |
|---|---|---|
| this pull request, `pull_request/` | 13.962 / 13.970 | −14.046 |
| earlier version (fit by the diffuse parts of the contracted functions), `earlier_version_of_the_fit/` | 13.963 / 13.970 | −14.045 |

Run time 9-11 s (release build, 2 MPI ranks x 2 threads, loaded login node).

## 6. The whole crystal shifted in its cell (`shifted_crystal/`)

Outside the k mesh, the Coulomb interaction of the compensation Gaussians is interpolated with the shortest lattice
vectors R + N L, not with the shortest distances of each atom pair. The result there depends on which periodic image of
an atom lies in the cell. Test: LiH with steep functions on Li and H, the whole crystal at two positions in its cell, so that
only one of the two atoms changes its periodic image. Σˣ of the valence band, eV:

| system, k mesh | k outside the mesh | first position | second position |
|---|---|---|---|
| Li-H in a cubic cell of 6 Å, 2x2x1 | (1/4, 0, 0) | −14.157 (`cell6_apart`) | −14.191 (`cell6_together`) |
| rock-salt LiH, 2x2x2 | (1/4, 0, 1/4) | −14.906 (`fcc_in_222`) | −14.854 (`fcc_folded_222`) |
| rock-salt LiH, 4x4x4 | (1/8, 0, 1/8) | −15.620 (`fcc_in_444`) | −15.620 (`fcc_folded_444`) |

On the coarse 2x2x1 and 2x2x2 meshes the two positions differ by up to 0.05 eV, on the 4x4x4 mesh they agree: the interpolation error disappears quickly with
the k mesh. At Γ (on the mesh) the two runs agree in all three cases. The small basis of this test is not converged for gaps.

## 7. Exact-exchange energies compared with PySCF (`comparison_with_pyscf/`)

E^EXX of Si, ZnO and GaAs, each with seven published all-electron basis sets (def2-SVP, 6-31G*, SVP-MOLOPT-PBE-ae, cc-pVDZ, pc-1,
pob-TZVP, def2-TZVP), 3x3x3 mesh, `SEPARATE_CORE_VALENCE_BASIS 20`, `RI_AO_RATIO 10`. Difference to PySCF in mHa per cell:

| crystal | earlier version (unweighted fit, no kink correction) | this pull request |
|---|---|---|
| Si | at most 0.4 (2 of the 7 cases run) | at most 1.2 |
| ZnO | at most 22.2 | at most 2.2 |
| GaAs | at most 45.0 | at most 2.1 |

All values and details: `comparison_with_pyscf/table.md`.

## 8. Band gaps of 71 combinations of material and basis set (`71_combinations/`)

Seven crystals with ten published all-electron basis sets each, LiH also with QZ-RPA-AE. Band gaps in eV on a `3x3x3` mesh (not converged with the k mesh), `SEPARATE_CORE_VALENCE_BASIS 20`. HF: Hartree-Fock with PBE orbitals. G₀W₀ was not computed with PySCF. Bands: largest difference of the HF band energies between CP2K and PySCF at three k-points, from 30 eV below the valence band maximum to the fourth empty band.

| material | basis set | HF, PySCF | HF, CP2K | G₀W₀, CP2K | bands (meV) |
|---|---|---|---|---|---|
| LiH | def2-SVP | 14.53 | 14.54 | 8.59 | 29 |
| LiH | 6-31G\* | 14.60 | 14.60 | 8.22 | 3864 |
| LiH | SVP-MOLOPT-PBE-ae | 14.64 | 14.66 | 8.92 | 176 |
| LiH | cc-pVDZ | 14.49 | 14.49 | 8.37 | 21 |
| LiH | pc-1 | 14.53 | 14.54 | 8.58 | 27 |
| LiH | pob-TZVP | 14.69 | 14.70 | 8.91 | 11 |
| LiH | QZ-RPA-AE | 14.53 | 14.53 | 8.34 | 19 |
| LiH | def2-TZVP | 14.54 | 14.54 | 8.59 | 10 |
| LiH | TZVPP-MOLOPT-PBE-ae | 14.54 | 14.54 | 8.46 | 10 |
| LiH | cc-pVTZ | 14.53 | 14.53 | 8.36 | 20 |
| LiH | pc-2 | 14.53 | 14.53 | 8.43 | 12 |
| NaH | def2-SVP | 13.86 | 13.86 | 8.38 | 58 |
| NaH | 6-31G\* | 13.85 | 13.87 | 8.16 | 83 |
| NaH | SVP-MOLOPT-PBE-ae | 14.07 | 14.08 | 8.83 | 49 |
| NaH | cc-pVDZ | 13.78 | 13.78 | 8.31 | 38 |
| NaH | pc-1 | 14.07 | 14.08 | 8.83 | 49 |
| NaH | pob-TZVP | 14.16 | 14.18 | 9.08 | 31 |
| NaH | def2-TZVP | 13.80 | 13.80 | 8.25 | 7 |
| NaH | TZVPP-MOLOPT-PBE-ae | 13.81 | 13.81 | 8.32 | 5 |
| NaH | cc-pVTZ | 13.78 | 13.79 | 8.30 | 84 |
| NaH | pc-2 | 13.78 | 13.78 | 8.36 | 12 |
| C | def2-SVP | 13.52 | 13.52 | 6.54 | 13 |
| C | 6-31G\* | 13.26 | 13.27 | 6.33 | 13 |
| C | SVP-MOLOPT-PBE-ae | 13.84 | 13.85 | 6.96 | 22 |
| C | cc-pVDZ | 13.28 | 13.28 | 6.28 | 7 |
| C | pc-1 | 13.29 | 13.29 | 6.35 | 14 |
| C | pob-TZVP | 13.34 | 13.34 | 6.43 | 11 |
| C | def2-TZVP | 13.28 | 13.28 | 6.23 | 9 |
| C | TZVPP-MOLOPT-PBE-ae | 13.28 | 13.28 | 6.38 | 2 |
| C | cc-pVTZ | 13.28 | 13.28 | 6.23 | 6 |
| C | pc-2 | 13.28 | 13.28 | 6.27 | 4 |
| Si | def2-SVP | 6.90 | 6.90 | 1.73 | 36 |
| Si | 6-31G\* | 6.89 | 6.90 | 1.69 | 23 |
| Si | SVP-MOLOPT-PBE-ae | 7.21 | 7.23 | 2.09 | 22 |
| Si | cc-pVDZ | 6.85 | 6.85 | 1.66 | 24 |
| Si | pc-1 | 6.88 | 6.88 | 1.71 | 23 |
| Si | pob-TZVP | 7.23 | 7.22 | 2.31 | 8 |
| Si | def2-TZVP | 6.88 | 6.88 | 1.62 | 4 |
| Si | TZVPP-MOLOPT-PBE-ae | 6.91 | 6.91 | 1.71 | 4 |
| Si | cc-pVTZ | 6.87 | 6.87 | 1.66 | 4 |
| Si | pc-2 | 6.89 | 6.89 | 1.69 | 6 |
| MgO | def2-SVP | 16.10 | 16.09 | 8.24 | 46 |
| MgO | 6-31G\* | 15.60 | 15.60 | 7.70 | 60 |
| MgO | SVP-MOLOPT-PBE-ae | 16.89 | 16.90 | 9.11 | 46 |
| MgO | cc-pVDZ | 15.56 | 15.57 | 7.67 | 74 |
| MgO | pc-1 | 15.62 | 15.62 | 8.35 | 66 |
| MgO | pob-TZVP | 19.08 | 19.08 | 11.07 | 21 |
| MgO | def2-TZVP | 15.67 | 15.67 | 7.88 | 4 |
| MgO | TZVPP-MOLOPT-PBE-ae | 15.68 | 15.68 | 7.90 | 7 |
| MgO | cc-pVTZ | 15.65 | 15.66 | 7.87 | 26 |
| MgO | pc-2 | 15.65 | 15.65 | 7.95 | 9 |
| ZnO | def2-SVP | 12.50 | 12.50 | 3.73 | 35 |
| ZnO | 6-31G\* | 12.01 | 12.02 | 2.66 | 31 |
| ZnO | SVP-MOLOPT-PBE-ae | 13.09 | 13.13 | 4.01 | 58 |
| ZnO | cc-pVDZ | 12.00 | 12.00 | 2.90 | 10 |
| ZnO | pc-1 | 12.05 | 12.07 | 3.18 | 24 |
| ZnO | pob-TZVP | 12.07 | 12.08 | 3.04 | 16 |
| ZnO | def2-TZVP | 12.00 | 12.00 | 3.03 | 11 |
| ZnO | TZVPP-MOLOPT-PBE-ae | 12.71 | 12.71 | 3.73 | 3 |
| ZnO | cc-pVTZ | 11.98 | 11.99 | 3.29 | 31 |
| ZnO | pc-2 | 11.97 | 11.97 | 3.00 | 3 |
| GaAs | def2-SVP | 7.88 | 7.88 | 2.61 | 34 |
| GaAs | 6-31G\* | 7.87 | 7.87 | 2.58 | 140 |
| GaAs | SVP-MOLOPT-PBE-ae | 7.94 | 7.95 | 2.74 | 18 |
| GaAs | cc-pVDZ | 7.83 | 7.84 | 2.56 | 161 |
| GaAs | pc-1 | 7.80 | 7.80 | 2.52 | 158 |
| GaAs | pob-TZVP | 8.14 | 8.14 | 3.04 | 19 |
| GaAs | def2-TZVP | 7.84 | 7.84 | 2.59 | 14 |
| GaAs | TZVPP-MOLOPT-PBE-ae | 7.84 | 7.84 | 2.58 | 17 |
| GaAs | cc-pVTZ | 7.84 | 7.84 | 2.59 | 17 |
| GaAs | pc-2 | 7.83 | 7.86 | 2.59 | 87 |

LiH with 6-31G\*: the large difference is in empty bands about 24 eV above the valence band maximum; the PBE energies of these bands already differ by 3.2 eV (cause unknown).

Folders: `<crystal>/<basis set>/exponent_20/` (input, outputs), `scf.inp` (SCF that writes the wavefunction the G₀W₀ input reads), `pyscf/`
(PySCF outputs, scripts in `comparison_with_pyscf/pyscf/`). The basis-set and potential files are in `comparison_with_pyscf/data/`
(`<run_dir>/data/` in the inputs). SVP-MOLOPT-PBE-ae and TZVPP-MOLOPT-PBE-ae are in `BASIS_MOLOPT_UZH`.

## 9. ZnO: dependence on `SEPARATE_CORE_VALENCE_BASIS`

G₀W₀@PBE gap of ZnO (eV), 3x3x3 mesh, and the smallest fraction of an occupied band that the diffuse parts describe (in brackets):

| basis set | 5 | 10 | 20 |
|---|---|---|---|
| def2-SVP | 4.935 (0.69) | 3.897 (0.86) | 3.729 (0.95) |
| 6-31G\* | 3.795 (0.65) | 2.647 (0.93) | 2.660 (0.93) |
| SVP-MOLOPT-PBE-ae | 4.495 (0.79) | 4.344 (0.86) | 4.011 (0.94) |
| cc-pVDZ | 3.131 (0.90) | 2.902 (0.92) | 2.897 (0.97) |
| pc-1 | 4.080 (0.82) | 3.201 (0.82) | 3.181 (0.97) |

This pull request warns below 0.90 (cc-pVDZ with 5: 0.8985). The program used for these runs warned below 0.96; the numbers do not depend on this.

Two quadruple-zeta sets with relativistic core functions, 12x12x12 mesh (`ZnO_quadruple_zeta_12x12x12/`, basis files in its `data/`):

| basis set | 5 | 20 |
|---|---|---|
| first basis (`QZ-RPA-core-valence-separated-20-dep1e-3-nonorth`) | 2.561 | 2.550 |
| second basis (`zno-unsplit`) | 2.564 | 2.707 |

A small value describes the exchange of the Zn 2s and 3s electrons better, a large value the correlation of the Zn 3d electrons of small basis sets.

## Known limits

Products of the steep rests h_μ of two different atoms are neglected.

The default of 3 RI functions per AO function (`RI_AO_RATIO`) is not enough for accurate exact-exchange energies of RPA in heavier
elements such as GaAs; 10 is (section 7).

Σˣ of empty levels more than 300 eV above the gap depends on the exponent of the Gaussian compensation charges
(NaH, 4x4x4: exponent 4 vs 8 bohr⁻² changes Σˣ by at most 0.02 eV for levels within 30 eV of the gap, 0.23 eV for
levels 30-300 eV away and up to 43 eV for levels above 300 eV; the G₀W₀ gaps change by at most 0.001 eV and the HF gaps by at most 0.007 eV).
