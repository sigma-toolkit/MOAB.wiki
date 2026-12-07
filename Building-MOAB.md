MOAB 5.7.0 needs a C++14 compiler and CMake 3.20 or newer. 5.7.0 is the last release that also builds with autotools; use CMake for new builds. Complete instructions are in the repository's [`README.md`](https://github.com/sigma-toolkit/MOAB/blob/main/README.md) and [`install/INSTALL-MOAB.md`](https://github.com/sigma-toolkit/MOAB/blob/main/install/INSTALL-MOAB.md). This page gives short recipes and the problems people run into.

## Get the source

```bash
git clone https://github.com/sigma-toolkit/MOAB.git moab
cd moab && git checkout 5.7.0      # or stay on main / develop
```

Release tarballs with SHA-256 checksums are on the [SIGMA downloads page](https://sigma.mcs.anl.gov/downloads/). MOAB is also packaged on conda-forge (`conda install -c conda-forge moab`) and in Spack (`spack install moab`). Check the version each one carries before relying on it.

## Serial library, no dependencies

```bash
cmake -S moab -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=$HOME/opt/moab
cmake --build build -j 8
ctest --test-dir build
cmake --install build
```

The `cmake --build`, `ctest` and `cmake --install` commands work with any generator (Make or Ninja). There is no `make check` target in a CMake build.

## Parallel build with I/O, partitioning and remapping

Point CMake at the libraries you already have. The options follow one pattern: `ENABLE_<PKG>=ON` plus a root or directory variable for that package.

```bash
cmake -S moab -B build -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=$HOME/opt/moab \
  -DENABLE_MPI=ON -DCMAKE_C_COMPILER=mpicc -DCMAKE_CXX_COMPILER=mpicxx \
  -DENABLE_HDF5=ON -DHDF5_ROOT=$HDF5_DIR \
  -DENABLE_NETCDF=ON -DNETCDF_DIR=$NETCDF_DIR \
  -DENABLE_PNETCDF=ON -DPNETCDF_DIR=$PNETCDF_DIR \
  -DENABLE_METIS=ON -DMETIS_DIR=$METIS_DIR \
  -DENABLE_PARMETIS=ON -DPARMETIS_DIR=$PARMETIS_DIR \
  -DENABLE_ZOLTAN=ON -DZOLTAN_DIR=$ZOLTAN_DIR \
  -DENABLE_EIGEN=ON -DEIGEN_DIR=$EIGEN_DIR \
  -DENABLE_TEMPESTREMAP=ON -DTEMPESTREMAP_DIR=$TEMPESTREMAP_DIR
```

TempestRemap enables `mbtempest` and the remapping parts of iMOAB. It needs Eigen, NetCDF and LAPACK.

## Let the installer fetch everything

`install/install-moab.sh` builds MOAB together with any third-party library it cannot find. Preview the plan before building:

```bash
./suggest_configuration.sh                 # what would be built, and with which options
./install/install-moab.sh --download-all   # build every missing dependency, then MOAB
./install/install-moab.sh --profile=e3sm   # read the library paths from E3SM machine files
```

## Known problems

| Symptom | Cause and fix |
|---|---|
| `ENABLE_EIGEN3` or `DOWNLOAD_EIGEN3` has no effect | The options were renamed `ENABLE_EIGEN` and `DOWNLOAD_EIGEN` in 5.7.0. CMake silently ignores the old names. |
| `use of undeclared identifier 'BilinearWeights'` while compiling `LinearRemapDualMesh.cpp` | The TempestRemap install is too old. Build a recent TempestRemap, or let `install-moab.sh` build it. |
| Undefined LAPACK symbols (`_dgesv_`, `_dgetrf_`, …) when linking `libMOAB` with TempestRemap | With `ENABLE_FORTRAN=OFF`, MOAB does not look for BLAS/LAPACK. Turn Fortran on, or pass the LAPACK library through the linker flags. On macOS: `-DCMAKE_SHARED_LINKER_FLAGS="-framework Accelerate" -DCMAKE_EXE_LINKER_FLAGS="-framework Accelerate"`. |
| `Could NOT find NETCDF (missing: NETCDF_LIBRARIES)` | Set `NETCDF_DIR` to the NetCDF prefix (the directory containing `bin/nc-config`). |
| `PNetCDF not found` | Set `PNETCDF_DIR`. |
| `mbtempest --caas` is rejected | Renamed `--limiter` in 5.7.0. |

The BilinearWeights, LAPACK and NetCDF/PnetCDF problems above were met while building 5.7.0 on macOS (arm64) against MPICH, HDF5 1.14, NetCDF 4.9 and TempestRemap. Add more as you find them.
