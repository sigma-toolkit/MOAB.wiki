MOAB installs a set of command-line tools next to the library. Each tool has a manual page in [`tools/docs/`](https://github.com/sigma-toolkit/MOAB/tree/main/tools/docs). Those pages are checked against the source and are part of the Doxygen documentation; the table below only points to them. Some tools are built only when MOAB has the right dependencies, for example `mbpart` needs Zoltan or METIS, and `mbtempest` needs TempestRemap.

| Tool | Purpose |
|---|---|
| [`mbconvert`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbconvert.md) | Convert meshes between formats; extract subsets |
| [`mbtempest`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbtempest.md) | Generate climate meshes (CS/RLL/ICO) and compute conservative remap weights |
| [`mbintxchk`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbIntxCheck.md) | Verify a precomputed mesh intersection against its source/target |
| [`mbcmpmaps`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/compareMaps.md) | Diff two sparse remap-weight `.nc` map files |
| [`mbcmpfiles`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/compareFiles.md) | Diff per-tag values between two `.h5m` files of the same mesh |
| [`mbsize`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbsize.md) | List entity counts and per-set size statistics |
| [`mbpart`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbpart.md) | Partition a mesh with Zoltan or Metis for parallel runs |
| [`mbskin`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbskin.md) | Compute the skin of a mesh; optionally tag the skin vertices |
| [`mbsurfplot`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbsurfplot.md) | Plot a single geometric surface to GNUPlot / EPS / SVG |
| [`mbtagprop`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbtagprop.md) | Propagate tags from sets to their contained entities |
| [`hexmodops`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/hexmodops.md) | Build sample meshes for local hex modification operations |
| [`spheredecomp`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/spheredecomp.md) | All-hex mesh around vertex-located spheres in a substrate |
| [`mbcleantags`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbcleantags.md) | Delete a list of tags from an `.h5m` file, or keep only a given list |
| [`mbdepth`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbdepth.md) | Tag each element with its layer depth from the mesh boundary |
| [`mbgsets`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbgsets.md) | Export entity-set relations as a Graphviz graph |
| [`mbhonodes`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbhonodes.md) | Add higher-order nodes to hexahedra |
| [`mbmem`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbmem.md) | Report MOAB memory use for a mesh |
| [`mbmerge`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbmerge.md) | Merge coincident vertices of a mesh or of many mesh files |
| [`mbquality`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbquality.md) | Report mesh quality measures per element type |
| [`mbslavepart`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbslavepart.md) | Partition a mesh to follow the partitioning of another |
| [`mbumr`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbumr.md) | Generate a hierarchy of uniformly refined meshes |
| [`mbedgesplit`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbedgesplit.md) | Split target mesh edges along an intersection mesh for edge maps |
| [`mbaddnc`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbaddnc.md) | Add a NetCDF variable to a mesh as a tag |
| [`mbaddchunk`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbaddchunk.md) | Add E3SM chunk or gsmap decompositions to a mesh as tags |
| [`mbvisumap`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mbvisumap.md) | Visualize the weights of a remap map file |
| [`h5mtoscrip`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/h5mtoscrip.md) | Convert an h5m weights file to a SCRIP map file |
| [`mcnpmit`](https://github.com/sigma-toolkit/MOAB/blob/main/tools/docs/mcnpmit.md) | Interpolate MCNP meshtal tallies onto points or the vertices of a mesh |

Common conventions: readers and writers are chosen from the file extension; `.h5m`, MOAB's HDF5-based native format, is the only format that round-trips everything. MPI-enabled tools run under `mpiexec -n <N>`.

See the [[Gallery]] for pictures made with `mbtempest` and `mbpart`, with the commands.
