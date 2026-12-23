# All-electron RI-RS G₀W₀ in CP2K: contracted functions with steep and diffuse exponents

Inputs and outputs for the CP2K pull request that splits every AO function ϕ_μ = v_μ + h_μ into a diffuse part v_μ
(least-squares fit of ϕ_μ by all diffuse primitives, exponents at or below `GW%SEPARATE_CORE_VALENCE_BASIS`, of its set and l)
and a steep part h_μ, for all-electron G₀W₀ with `GW%FROZEN_CORE_BELOW_VBM`.

- Current CP2K master: commit `c81a53b47` (22 Dec 2026). Sections 2-5 were run with it and with it plus this pull
  request; the 40 runs of section 1 with an earlier version (see below).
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

### Earlier and final fit of the diffuse part (`fit_by_all_diffuse_primitives/`)

The 40 runs above fitted the diffuse part v_μ by the diffuse parts of the contracted functions; the final version of this
pull request fits it by all diffuse primitives of the set and l. For the `QZ-RPA-AE` sets of H and Be both fits are identical,
for the s functions of Li v_μ changes by at most 0.5 %. All six cubic Li compounds of the 40 were therefore run again
with the final fit, on the production k mesh and with the same inputs. G₀W₀@PBE gaps "indirect / direct", eV:

| compound | k mesh | earlier fit | final fit |
|---|---|---|---|
| LiF (Fm-3m) | 17x17x17 | 13.284 / 13.284 | 13.283 / 13.283 |
| LiCl (Fm-3m) | 14x14x14 | 9.190 / 9.192 | 9.190 / 9.192 |
| LiBr (Fm-3m) | 13x13x13 | 7.174 / 7.178 | 7.174 / 7.178 |
| LiI (Fm-3m) | 12x12x12 | 5.958 / 5.968 | 5.958 / 5.968 |
| Li₂S (Fm-3m) | 12x12x12 | 5.245 / 6.135 | 5.245 / 6.135 |
| LiMgN (F-43m) | 14x14x14 | 3.787 / 3.787 | 3.787 / 3.787 |

Of the 9265 levels below 20 eV (all occupied and the lowest empty ones, all k-points of the output), Σˣ changes by at most
7 meV. The G₀W₀ energy changes by more than 16 meV for 7 levels only (up to 0.18 eV); Σˣ of these 7 is the same within
1 meV, and CP2K marks them in both runs with `*`: their analytic continuation of Σᶜ is not reliable.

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
| 0.25 | −10.582 | −14.010 | −4.012 | −7.056 |
| X (SCF mesh) | −14.027 | −14.027 | −7.082 | −7.082 |

Conduction band (n = 3) at k = 0.001: Σˣ −347.810 eV (current CP2K master), −1.228 eV (this pull request; −1.228 eV at Γ).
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
| Γ (mesh) | −26.444 | −8.345 | 2.953 | 13.661 |
| (0.001, 0, 0) | −26.444 | −8.345 | 2.951 | 13.661 |
| (0.01, 0, 0) | −26.443 | −8.350 | 2.950 | 13.667 |
| (0.05, 0, 0) | −26.424 | −8.448 | 2.924 | 13.815 |
| (1/8, 0, 0) | −26.331 | −8.700 | 2.796 | 14.475 |
| (1/4, 0, 0) (mesh) | −26.120 | −8.529 | 2.453 | 15.963 |
| X (mesh) | −24.858 | −5.315 | 0.179 | 12.956 |

The conduction band dips between Γ and (1/4, 0, 0). The same path on an 8x8x8 mesh (`BeO_band_path_8x8x8/`), where
(1/8, 0, 0) is a mesh point, shows the same dip, so it is the band and not the interpolation. Σˣ of the conduction
band, eV:

| k | 4x4x4 | 8x8x8 |
|---|---|---|
| Γ | −8.345 (mesh) | −8.490 (mesh) |
| (1/16, 0, 0) | | −8.633 |
| (1/8, 0, 0) | −8.700 | −8.815 (mesh) |
| (3/16, 0, 0) | | −8.793 |
| (1/4, 0, 0) | −8.529 (mesh) | −8.591 (mesh) |
| X | −5.315 (mesh) | −5.428 (mesh) |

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

This pull request: G₀W₀ 6.307 / 7.238, HF 11.368 / 12.587 (current CP2K master: not implemented).

## 5. Regtest 25 (`regtest_25/`)

The second Li s function of `25_RIRS_G0W0_PBE_LiH_all_electron_frozen_core.inp` now mixes a primitive with exponent
15 bohr⁻² with two diffuse ones (2.45 and 1.2 bohr⁻²). Current CP2K master: not implemented. The band path of the test
now also has the point Q = (1/4, 0, 0), which is not on the SCF k mesh; a new matcher (`GW_Sigma_x_band_2_kpoint_2` in
`tests/matchers.toml`) reads Σˣ of the valence band at Q from `bandstructure_SCF_and_G0W0`.

| | G₀W₀ gap | Σˣ, valence band at Q |
|---|---|---|
| this pull request (fit by all diffuse primitives), `pull_request/` | 13.958 / 13.970 | −14.038 |
| earlier version (fit by the diffuse parts of the contracted functions), `earlier_version_of_the_fit/` | 13.963 / 13.970 | −14.045 |

Run time 9-11 s (release build, 2 MPI ranks x 2 threads, loaded login node).

## 6. The whole crystal shifted in its cell (`shifted_crystal/`)

Outside the k mesh, the Coulomb interaction of the compensation Gaussians is interpolated with the shortest lattice
vectors R + N L, not with the shortest distances of each atom pair. The result there depends on which periodic image of
an atom lies in the cell. Test: LiH with steep functions on Li and H, the whole crystal at two positions in its cell, so that
only one of the two atoms changes its periodic image. Σˣ of the valence band, eV:

| system, k mesh | k outside the mesh | first position | second position |
|---|---|---|---|
| Li-H in a cubic cell of 6 Å, 2x2x1 | (1/4, 0, 0) | −14.162 (`cell6_apart`) | −14.192 (`cell6_together`) |
| rock-salt LiH, 2x2x2 | (1/4, 0, 1/4) | −14.917 (`fcc_in_222`) | −14.921 (`fcc_folded_222`) |
| rock-salt LiH, 4x4x4 | (1/8, 0, 1/8) | −15.620 (`fcc_in_444`) | −15.620 (`fcc_folded_444`) |

At Γ (on the mesh) the two runs agree in all three cases. The small basis of this test is not converged for gaps.

## Known limits

Products of the steep rests h_μ of two different atoms are neglected.

The steep rest h_μ keeps a small diffuse tail, which the one-centre expansion (l ≤ 6) treats approximately. The same function space written once as a
mixed contraction and once as separate functions gives: LiH of section 5 with Li s 15 contracted with 2.45 bohr⁻² only G₀W₀ gaps
13.897 / 13.912 vs 13.897 / 13.913 eV, Σˣ of the valence band at (1/4, 0, 0) −14.014 vs −14.010 eV; the RPA regtest
`11_RIRS_RPA_PBE_LiH_frozen_core.inp` with Li s 20 contracted with 1.5 bohr⁻² (coefficient 0.3) gives the same SCF and
correlation energy, E^EXX −2.3709856 vs −2.3713668 Ha (0.4 mHa, 10 meV) and Σˣ of the conduction band at Γ −3.928 vs
−3.936 eV. This is a worst case (one diffuse primitive, exponent ratio 13).


Σˣ of empty levels more than 300 eV above the gap depends on the exponent of the Gaussian compensation charges
(NaH, 4x4x4: exponent 4 vs 8 bohr⁻² changes Σˣ by at most 0.02 eV for levels within 30 eV of the gap, 0.23 eV for
levels 30-300 eV away and up to 43 eV for levels above 300 eV; the G₀W₀ gaps change by at most 0.001 eV and the HF gaps by at most 0.007 eV).
