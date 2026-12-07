Pictures made with the MOAB 5.7.0 command-line tools and rendered with ParaView 6.1. Under each picture are the commands that build its mesh. [`make_meshes.sh`](https://raw.githubusercontent.com/wiki/sigma-toolkit/MOAB/scripts/make_meshes.sh) runs all of them, and [`render.py`](https://raw.githubusercontent.com/wiki/sigma-toolkit/MOAB/scripts/render.py) colours and renders the results with ParaView's `pvpython`. Running both a second time gave pixel-identical images.

## Overlap mesh of two sphere grids

![Overlap mesh of a cubed-sphere grid and an icosahedral dual grid](https://raw.githubusercontent.com/wiki/sigma-toolkit/MOAB/images/moab-overlap-mesh.jpg)

A cubed-sphere grid (864 quadrilaterals, white edges) intersected with an icosahedral hexagon–pentagon grid (1,002 cells, black edges). Each of the 4,003 coloured polygons is where one cell of each grid overlaps; conservative remapping weights are integrals over these polygons.

```bash
mbtempest -t 0 -r 12 -f cs12.h5m                 # cubed sphere, 12 x 12 quads per face
mbtempest -t 2 -r 10 --dual -f icod10.h5m        # icosahedral dual (hexagons and 12 pentagons)
mbtempest -t 5 -l cs12.h5m -l icod10.h5m -i intx.h5m
```

## Remapping a vortex between grids

![Stationary vortex on a cubed-sphere grid and after remapping to an icosahedral dual grid](https://raw.githubusercontent.com/wiki/sigma-toolkit/MOAB/images/moab-remap-vortex.jpg)

Left: the stationary-vortex test field averaged on a 6,144-cell cubed-sphere grid. Right: the same field after first-order conservative remapping onto a 9,002-cell icosahedral dual grid. Both globes share one colour scale. `--verify` evaluates the test field through the map and prints error norms; `--soln_output` writes the fields to `remapsv_src.h5m` and `remapsv_tgt.h5m`.

```bash
mbtempest -t 0 -r 32 -f cs32.h5m
mbtempest -t 2 -r 30 --dual -f icod30.h5m
mbtempest -t 5 -l cs32.h5m -l icod30.h5m -w -f map_cs32_icod30.nc --verify --var SV --soln_output remapsv
```

## One sphere mesh, two 64-way partitions

![The same sphere mesh partitioned by Zoltan RCB and by METIS k-way](https://raw.githubusercontent.com/wiki/sigma-toolkit/MOAB/images/moab-partition-sphere.jpg)

A 16,002-cell icosahedral dual mesh split into 64 parts. Left: Zoltan recursive coordinate bisection, cutting in the gnomonic (cube-face) projection. Right: METIS multilevel k-way, which follows the mesh connectivity rather than the coordinates.

```bash
mbtempest -t 2 -r 40 --dual -f icod40.h5m
mbpart 64 -z RCB --project_on_sphere 2 -b -t icod40.h5m icod40_rcb64.h5m
mbpart 64 -m ML_KWAY -t icod40.h5m icod40_kway64.h5m
```

## Tetrahedral mesh in 16 parts

![A tetrahedral mesh split into 16 parts and cut open](https://raw.githubusercontent.com/wiki/sigma-toolkit/MOAB/images/moab-partition-tets.jpg)

The 12,310-tetrahedron test mesh `MeshFiles/unittest/64bricks_12ktet.h5m` from the MOAB source tree, split into 16 parts with METIS k-way. A crinkle cut along a plane keeps whole tetrahedra, so the jagged faces show how the parts fill the interior.

```bash
mbpart 16 -m ML_KWAY -t MeshFiles/unittest/64bricks_12ktet.h5m bricks_kway16.h5m
```

## Viewing the results

VisIt reads `.h5m` files directly with its MOAB plugin. For ParaView, convert to VTK first. Dense tags such as `PARALLEL_PARTITION` (written by `mbpart -t`) become cell data:

```bash
mbconvert icod40_rcb64.h5m icod40_rcb64.vtk
```

To suggest a picture for this page, open an [issue](https://github.com/sigma-toolkit/MOAB/issues). Include the MOAB version and the commands that made it.
