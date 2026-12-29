# The RSP in context

Data Preview 1 (DP1) and Data Preview 2 (DP2) are hosted on the Rubin Science Platform (RSP), and an account on the RSP requires Rubin data rights. This page places the RSP alongside the data sites of other large survey catalogs, *according to references read on 28 December 2026*. The catalogs and data sites listed are not exhaustive. A companion page, [Rubin in context](rubin_in_context.md), compares the telescope and the survey with others, and the notebooks of this folder are listed in its [README](README.md).

## Access to catalogs

A survey catalog is too large for downloading, and its site customarily offers one or both of two access routes:
- notebooks on the site's servers, where a Jupyter server runs beside the data; and
- remote queries from one's own computer, where a query goes to a service of the data site. The service is most often the Table Access Protocol (TAP) of the International Virtual Observatory Alliance (IVOA), which takes queries in the Astronomical Data Query Language (ADQL) and accepts `pyvo` and `astroquery` calls.

The RSP offers both. Its [guides](https://rsp.lsst.io/guides/index.html) describe three aspects:

- Portal, a graphical interface in the browser;
- Notebook aspect, which runs Jupyter notebooks; and
- API aspect, which serves the data through IVOA standards to clients inside and outside the RSP. 

The notebooks of the Rubin Workbench are run in the Notebook aspect, and their queries go to the TAP service.

## Catalogs and data sites

| Catalog | Holds | Released | Data site | References |
|---|---|---|---|---|
| Rubin DP1 | images and catalogs from observations with LSSTComCam, the commissioning camera, of seven fields of about 1 deg² each, over seven weeks in late 2024; 2,299,757 rows in `Object` | 30 June 2025 | RSP | [DP1](https://dp1.lsst.io/), [`Object`](https://dp1.lsst.io/products/catalogs/object.html) |
| Rubin DP2 | images and catalogs from observations with LSSTCam between April 2025 and January 2026; coadded images and catalogs over about 3,000 deg²; 786,420,720 rows in `Object` | 15 December 2026 | RSP | [DP2](https://dp2.lsst.io/), [`Object`](https://dp2.lsst.io/products/catalogs/object.html) |
| DES DR2 | about 691 million objects over about 5,000 deg² of the southern Galactic cap, in g, r, i, z, Y | 2021 | Astro Data Lab; the [release site](https://des.ncsa.illinois.edu/releases/dr2) of DES | [Abbott et al. (2021)](https://arxiv.org/abs/2101.05765), [Astro Data Lab surveys](https://datalab.noirlab.edu/data) |
| DESI DR1 | first release of the main survey: spectra of more than 18 million unique targets, observed from May 2021 to June 2022 | 19 March 2025 | DESI data site; public databases at NERSC for holders of a NERSC account, with a copy at Astro Data Lab | [DESI releases](https://data.desi.lbl.gov/doc/releases/), [data access](https://data.desi.lbl.gov/doc/access/) |
| Euclid DR1-Foundation | about 13 months of the Euclid Wide and Deep Surveys: more than a billion objects, about 1,900 deg² of the wide survey, and spectra of more than 160 million sources | 12 November 2026; the page of releases gives 16 June 2027 for DR1 | ESA's Euclid archive; IRSA | [DR1 contents](https://www.cosmos.esa.int/web/euclid/dr1-contents), [public data releases](https://www.cosmos.esa.int/web/euclid/public-data-releases), [DR1 data access](https://www.cosmos.esa.int/web/euclid/dr1-data) |
| Gaia DR4 | positions, parallaxes, proper motions, radial velocities and photometry from 66 months of data, with the individual observations behind them: about 2.8 billion sources, about 2 billion of them in `gaia_source`; about 400 TB, most of it epoch data | 2 December 2026 | ESA's Gaia Archive and its partner data centers | [DR4 content](https://www.cosmos.esa.int/web/gaia/dr4), [release scenario](https://www.cosmos.esa.int/web/gaia/release), [Gaia Archive](https://gea.esac.esa.int/archive/) |
| HSC-SSP PDR3 | deep multi-color imaging with Hyper Suprime-Cam on the Subaru telescope, over 600 deg², in three layers (Wide, Deep, UltraDeep) | 31 August 2021 | NAOJ | [HSC-SSP](https://hsc-release.mtk.nao.ac.jp/doc/) |
| Hubble Source Catalog, version 4 | detections in Hubble images, matched into objects: 139,162,343 objects from 540,956,105 detections, over 56.2 deg² of sky | 30 June 2026 | MAST | [HSC v4](https://outerspace.stsci.edu/spaces/HSC/overview), [FAQ](https://outerspace.stsci.edu/spaces/HSC/pages/421462898/HSCv4+FAQ+Hubble+Source+Catalog) |
| Pan-STARRS1 DR2 | imaging in g, r, i, z, y with a 1.8 m telescope: stacked images and source catalogs | 28 January 2019 | MAST | [PS1 archive](https://outerspace.stsci.edu/spaces/PANSTARRS/overview) |
| SDSS DR20 | second release of the fifth phase of SDSS (SDSS-V): optical and infrared spectra of stars, quasars and galaxies | 30 July 2026 | SkyServer; SciServer | [DR20](https://www.sdss.org/dr20/), [data access](https://www.sdss.org/dr20/data_access/), [release publications](https://www.sdss.org/science/publications/data-release-publications/) |

The pipeline of HSC-SSP was built on the prototype of the LSST pipeline, and algorithms written for it was adopted by the LSST code ([Bosch et al. 2018](https://arxiv.org/abs/1705.06766)).

## Two access routes

| Site | Holds | Notebooks on its servers | Queries from one's own computer | Account | References |
|---|---|---|---|---|---|
| Rubin Science Platform | DP1, DP2 and Rubin's other data products | Notebook aspect | API aspect: TAP and other IVOA services | Rubin data rights holders only | [RSP](https://rsp.lsst.io/), [guides](https://rsp.lsst.io/guides/index.html) |
| ESA: Gaia Archive, Euclid archive | Gaia; Euclid | ESA Datalabs. For Euclid, access to the analysis feature is requested with an ESA Cosmos account, and the feature is in public moderated beta | ADQL queries, without an account | none for queries; anyone can register, and registered users receive larger quotas | [Gaia FAQ](https://www.cosmos.esa.int/web/gaia/faqs), [Euclid DR1 data access](https://www.cosmos.esa.int/web/euclid/dr1-data) |
| IRSA (IPAC) | 1,015 tables in 36 schemas under one TAP service, among them Spitzer (391 tables), Herschel (131), WISE (76), Gaia (64), COSMOS (60, with the two COSMOS2020 catalogs), 2MASS (54) and Euclid (49) | Fornax Science Console of NASA's archives HEASARC, IRSA and MAST, which takes beta testers | TAP | none for TAP | [IRSA TAP](https://irsa.ipac.caltech.edu/docs/program_interface/TAP.html), counted in its `TAP_SCHEMA.tables`; [Fornax](https://docs.fornax.sciencecloud.nasa.gov/) |
| MAST (STScI) | Hubble Source Catalog, Pan-STARRS1, and the data of Hubble, JWST, TESS and Kepler | TIKE, a free JupyterHub with four cores, built for the time series of TESS, Kepler and K2; data of Hubble, JWST, GALEX and Pan-STARRS are also available | TAP and CasJobs (SQL). For the Hubble Source Catalog v4, TAP serves selected tables and CasJobs serves all | a MyST account for TIKE, by request | [TIKE](https://timeseries.science.stsci.edu/), [HSC v4](https://outerspace.stsci.edu/spaces/HSC/overview), [PS1 archive](https://outerspace.stsci.edu/spaces/PANSTARRS/overview) |
| NAOJ: HSC-SSP | public data releases of HSC-SSP | none listed on its data access page | an online SQL search and a command-line SQL tool | registration; the archive is restricted to non-commercial scientific or educational use | [HSC-SSP data access](https://hsc-release.mtk.nao.ac.jp/doc/index.php/tools/) |
| NOIRLab Astro Data Lab | over 35 surveys, among them DES, DESI, the Legacy Surveys, NSC, DELVE, SkyMapper, Gaia, SDSS and Euclid | a Jupyter notebook server | TAP and Python clients, without an account | none for queries; a free account, which a person confirms, for the notebook server and storage | [Astro Data Lab](https://datalab.noirlab.edu/), [accounts](https://datalab.noirlab.edu/docs/manual/UsingAstroDataLab/WebPortal/Accounts/Accounts.html), [surveys](https://datalab.noirlab.edu/data) |
| SDSS: SkyServer, SciServer | SDSS | SciServer Compute: Jupyter notebooks on free virtual machines, beside the SDSS data | SkyServer, with SQL | a SciServer login for Compute | [DR20 data access](https://www.sdss.org/dr20/data_access/), [SciServer](https://www.sciserver.org/) |

## Notes

- Each catalog comes with its own terms and acknowledgments. Euclid DR1, for example, is released under the CC BY-NC 3.0 IGO license.
- A busy service may refuse synchronous queries and still complete asynchronous jobs: on 27 December 2026, two services refused synchronous queries, and each completed an asynchronous job in 16 s. In `pyvo`, an asynchronous job is `run_async` in place of `run_sync`.
