#!/usr/bin/env bash
# Generate the meshes behind the MOAB gallery images, using only MOAB 5.7.0 command-line tools.
# Usage: MOAB_BIN=<moab-install>/bin MOAB_SRC=<moab-source> make_meshes.sh <work-dir>
# Needs a MOAB build with HDF5, NetCDF, TempestRemap, Eigen, Zoltan and METIS.
# Render the results with render.py (ParaView pvpython).
set -euo pipefail
: "${MOAB_BIN:?set MOAB_BIN to the bin directory of a MOAB install}"
: "${MOAB_SRC:?set MOAB_SRC to a MOAB source tree (for MeshFiles/unittest)}"
work=${1:?usage: make_meshes.sh <work-dir>}
mkdir -p "$work" && cd "$work"
run() { echo "+ $*"; "$@" >> make_meshes.log 2>&1 || { echo "failed: $*" >&2; exit 1; }; }

# 1. Overlap (intersection) mesh of a cubed sphere and an icosahedral dual (hexagon/pentagon) mesh.
run "$MOAB_BIN/mbtempest" -t 0 -r 12 -f cs12.h5m
run "$MOAB_BIN/mbtempest" -t 2 -r 10 --dual -f icod10.h5m
run "$MOAB_BIN/mbtempest" -t 5 -l cs12.h5m -l icod10.h5m -i intx.h5m

# 2. Conservative FV-FV remap of the stationary-vortex test field, cubed sphere -> icosahedral dual.
run "$MOAB_BIN/mbtempest" -t 0 -r 32 -f cs32.h5m
run "$MOAB_BIN/mbtempest" -t 2 -r 30 --dual -f icod30.h5m
run "$MOAB_BIN/mbtempest" -t 5 -l cs32.h5m -l icod30.h5m -w -f map_cs32_icod30.nc \
    --verify --var SV --soln_output remapsv

# 3. The same 16,002-cell sphere mesh split into 64 parts two ways.
run "$MOAB_BIN/mbtempest" -t 2 -r 40 --dual -f icod40.h5m
run "$MOAB_BIN/mbpart" 64 -z RCB --project_on_sphere 2 -b -t icod40.h5m icod40_rcb64.h5m
run "$MOAB_BIN/mbpart" 64 -m ML_KWAY -t icod40.h5m icod40_kway64.h5m

# 4. A 3D tetrahedral mesh from the MOAB test suite split into 16 parts.
run "$MOAB_BIN/mbpart" 16 -m ML_KWAY -t "$MOAB_SRC/MeshFiles/unittest/64bricks_12ktet.h5m" bricks_kway16.h5m

# ParaView reads legacy VTK; mbconvert writes dense tags as cell data.
for f in intx cs12 icod10 remapsv_src remapsv_tgt icod40_rcb64 icod40_kway64 bricks_kway16; do
  run "$MOAB_BIN/mbconvert" "$f.h5m" "$f.vtk"
done
echo "meshes written to $work"
