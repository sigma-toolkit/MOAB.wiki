**MOAB**, the Mesh-Oriented datABase, is a library for representing and manipulating structured, unstructured and polyhedral meshes, in serial and in parallel. It is part of [SIGMA](https://sigma.mcs.anl.gov/), the Scalable Interfaces for Geometry and Mesh based Applications. The MOAB-based coupler is the default driver on the E3SM development branch, and MOAB is also used in nuclear-engineering and multiphysics codes.

![Overlap mesh of a cubed-sphere grid and an icosahedral grid, computed with mbtempest](https://raw.githubusercontent.com/wiki/sigma-toolkit/MOAB/images/moab-overlap-mesh.jpg)

## Where things are

| | |
|---|---|
| Latest release | [5.7.0](https://github.com/sigma-toolkit/MOAB/releases/tag/5.7.0) ([release notes](https://github.com/sigma-toolkit/MOAB/blob/main/RELEASE_NOTES.md)) |
| Tarballs and checksums | [sigma.mcs.anl.gov/downloads](https://sigma.mcs.anl.gov/downloads/) |
| User guide and API reference | [Doxygen documentation](https://web.cels.anl.gov/projects/sigma/docs/moab/index.html) |
| Command-line tools | [`tools/docs/`](https://github.com/sigma-toolkit/MOAB/tree/main/tools/docs), one page per tool |
| Bugs and feature requests | [Issues](https://github.com/sigma-toolkit/MOAB/issues) |
| Questions | the [moab-dev mailing list](https://mailman3.cels.anl.gov/mailman3/lists/moab-dev.lists.mcs.anl.gov/) |

## Wiki pages

- [[Building MOAB|Building-MOAB]]: build recipes, from a serial library to a full parallel build with remapping.
- [[Command-line tools|Command-line-tools]]: what each `mb*` tool does, with links to its manual page.
- [[Gallery]]: pictures made with the MOAB tools, with the commands that made them.
- [[Moving from Bitbucket|Moving-from-Bitbucket]]: what changed when the repository moved to GitHub in December 2026.

The repository is the reference for anything versioned: [`README.md`](https://github.com/sigma-toolkit/MOAB/blob/main/README.md), [`RELEASE_NOTES.md`](https://github.com/sigma-toolkit/MOAB/blob/main/RELEASE_NOTES.md), [`FAQ.md`](https://github.com/sigma-toolkit/MOAB/blob/main/FAQ.md) and [`CONTRIBUTING.md`](https://github.com/sigma-toolkit/MOAB/blob/main/CONTRIBUTING.md). This wiki collects how-tos and pictures that do not belong in the source tree.
