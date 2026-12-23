"""Inputs of the test of published all-electron basis sets with the steep/diffuse split (FROZEN_CORE_BELOW_VBM,
SEPARATE_CORE_VALENCE_BASIS). Folder runs/<material>/<family>/{gw,rpa}_t<threshold>/gw.inp; the basis files in data/ are
the unmodified files of CP2K data/ and of the Basis Set Exchange (bse/, REST format cp2k).
Usage: make_inputs.py <output folder> <material> <family> <threshold> [<threshold> ...]"""
import os
import sys

D = "<run_dir>/data/"
# family: basis file, basis-set name in the file
FAMILIES = {"def2-SVP": ("EMSL_BASIS_SETS", "Ahlrichs-def2-SVP"), "def2-TZVP": ("EMSL_BASIS_SETS", "Ahlrichs-def2-TZVP"),
            "cc-pVDZ": ("BSE_cc-pvdz.cp2k", "cc-pVDZ"), "cc-pVTZ": ("BSE_cc-pvtz.cp2k", "cc-pVTZ"),
            "pc-1": ("EMSL_BASIS_SETS", "pc-1"), "pc-2": ("EMSL_BASIS_SETS", "pc-2"),
            "pob-TZVP": ("BASIS_pob", "pob-TZVP"), "6-31Gx": ("BSE_6-31gx.cp2k", "6-31G*"),
            "SVP-MOLOPT-PBE-ae": ("BASIS_MOLOPT_UZH", "SVP-MOLOPT-PBE-ae"),
            "TZVPP-MOLOPT-PBE-ae": ("BASIS_MOLOPT_UZH", "TZVPP-MOLOPT-PBE-ae"),
            "QZ-RPA-AE": ("BASIS_QZ_RPA", "QZ-RPA-AE")}
# material: lattice constant (angstrom), atoms (fractional), frozen core below the VBM (eV)
MATERIALS = {"LiH": (4.084, [("Li", 0.0), ("H", 0.5)], 200), "NaH": (4.880, [("Na", 0.0), ("H", 0.5)], 200),
             "C": (3.567, [("C", 0.0), ("C", 0.25)], 200), "Si": (5.431, [("Si", 0.0), ("Si", 0.25)], 200),
             "MgO": (4.211, [("Mg", 0.0), ("O", 0.5)], 200), "ZnO": (4.584, [("Zn", 0.0), ("O", 0.25)], 200),
             "GaAs": (5.653, [("Ga", 0.0), ("As", 0.25)], 250)}
MESH = 3

RI_RS = """        FROZEN_CORE_BELOW_VBM [eV] {frozen}
        SEPARATE_CORE_VALENCE_BASIS {threshold}
        &RI_RS
          &AUTO_RI
            RI_AO_RATIO {ri_ratio}
          &END AUTO_RI
          &GRID_OPTIMIZATION
            RS_AO_RATIO {ratio}
          &END GRID_OPTIMIZATION
        &END RI_RS"""


def write_input(folder, material, family, threshold, method, ratio=14, eps_default="1.0E-24", frozen=None, ri_ratio=3):
    a, atoms, frozen_default = MATERIALS[material]
    file, name = FAMILIES[family]
    ri_rs = RI_RS.format(frozen=frozen or frozen_default, threshold=threshold, ratio=ratio, ri_ratio=ri_ratio)
    rpa = "      &WF_CORRELATION\n        &RI_RS_RPA\n%s\n        &END RI_RS_RPA\n      &END WF_CORRELATION\n" % ri_rs
    gw = """  &PROPERTIES
    &BANDSTRUCTURE
      &BANDSTRUCTURE_PATH
        NPOINTS 1
        SPECIAL_POINT GAMMA 0 0 0
        SPECIAL_POINT A 1/3 0 0
        SPECIAL_POINT B 1/3 1/3 0
      &END BANDSTRUCTURE_PATH
      &GW
%s
      &END GW
    &END BANDSTRUCTURE
  &END PROPERTIES
""" % ri_rs
    kinds = "".join("    &KIND %s\n      BASIS_SET %s\n      POTENTIAL ALL\n      LEBEDEV_GRID 194\n      RADIAL_GRID 100\n    &END KIND\n" % (e, name)
                    for e in dict.fromkeys(e for e, _ in atoms))
    text = f"""&GLOBAL
  PROJECT gw
  PRINT_LEVEL MEDIUM
  RUN_TYPE ENERGY
&END GLOBAL
&FORCE_EVAL
  &DFT
    BASIS_SET_FILE_NAME {D}{file}
    POTENTIAL_FILE_NAME {D}ALL_POTENTIALS
    WFN_RESTART_FILE_NAME ../scf/gw-RESTART.kp
    SORT_BASIS EXP
    &KPOINTS
      SCHEME MONKHORST-PACK {MESH} {MESH} {MESH}
      GAMMA_CENTERED T
      PARALLEL_GROUP_SIZE -1
    &END KPOINTS
    &MGRID
      CUTOFF 600
      REL_CUTOFF 80
    &END MGRID
    &QS
      METHOD GAPW
      EPS_DEFAULT {eps_default}
    &END QS
    &SCF
      ADDED_MOS -1
      CHOLESKY OFF
      EPS_EIGVAL 1.0E-11
      EPS_SCF 1.0E-5
      MAX_SCF 100
      SCF_GUESS {"ATOMIC" if method == "scf" else "RESTART"}
      &MIXING
        METHOD BROYDEN_MIXING
        ALPHA 0.2
        BETA 0.5
        NBROYDEN 8
        GMIX_P T
      &END MIXING
    &END SCF
    &XC
      &XC_FUNCTIONAL PBE
      &END XC_FUNCTIONAL
{rpa if method == "rpa" else ""}    &END XC
  &END DFT
{gw if method == "gw" else ""}  &SUBSYS
    &CELL
      CANONICALIZE F
      A 0 {a/2:.5f} {a/2:.5f}
      B {a/2:.5f} 0 {a/2:.5f}
      C {a/2:.5f} {a/2:.5f} 0
    &END CELL
    &COORD
      SCALED T
{"".join("      %s %s %s %s%s" % (e, x, x, x, chr(10)) for e, x in atoms)}    &END COORD
{kinds}  &END SUBSYS
&END FORCE_EVAL
"""
    os.makedirs(folder, exist_ok=True)
    with open(folder + "/gw.inp", "w") as f:
        f.write(text)


if __name__ == "__main__":
    out, material, family = sys.argv[1:4]
    base = f"{out}/{material}/{family}"
    write_input(base + "/scf", material, family, 10, "scf")
    for t in sys.argv[4:]:
        for method in ("gw", "rpa"):
            write_input(f"{base}/{method}_t{t}", material, family, t, method)
