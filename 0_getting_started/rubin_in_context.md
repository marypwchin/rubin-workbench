# Rubin in context

This page places Rubin in context in three figures: the range of apparent magnitudes that Rubin covers, the positions of the fields of Data Preview 1 (DP1) and Data Preview 2 (DP2) among familiar stars, and the area of sky in one exposure and the primary mirror beside those of other survey telescopes. All references were read on 26 December 2026. A last section gives a feel for the square degree, the unit of the areas referred to on this page. A companion page, [The RSP in context](rsp_in_context.md), places the Rubin Science Platform (RSP) beside the data sites of other survey catalogs, and the notebooks of this folder are listed in its [README](README.md).

## How faint is Rubin?

<p><img src="magnitude_ranges.svg" alt="Rubin begins 10,000 times fainter than our eyes can see: apparent magnitudes of familiar objects and the ranges of eyes, binoculars, telescopes, Gaia, Rubin and Hubble" width="600"></p>

## Where the fields are

<p><img src="fields_among_stars.svg" alt="Rubin's DP1 and DP2 fields among familiar stars: the named fields of Data Previews 1 and 2 on a Mollweide map of the whole sky, with Orion, Canis Major, Scorpius, Cygnus, the Square of Pegasus and twelve bright stars labeled" width="600"></p>

<sub>Positions of the stars: [IAU Catalog of Star Names](https://www.pas.rochester.edu/~emamajek/WGSN/IAU-CSN.txt). Positions of the fields: `03_to_04_fields.csv`, from the DP1 and DP2 Observations pages.</sub>

## Rubin among other survey telescopes

<p><img src="rubin_in_context.svg" alt="One Rubin exposure covers about 45 full Moons: the fields of view and the primary mirrors of Rubin and other survey telescopes, drawn to scale" width="600"></p>

<sub>About 45 full Moons: [SLAC, LSST Camera](https://www6.slac.stanford.edu/research/slac-science-explained/lsst-camera). Apparent diameter of the Moon: [NASA Moon fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html). LSSTComCam, the camera of DP1: [LSSTComCam](https://lsstcomcam.lsst.io/) and [the DP1 paper](https://arxiv.org/abs/2603.23786), section II.2. LSSTCam, the camera of DP2: [DP2 Observations](https://dp2.lsst.io/overview/observations.html). Other values: the references in the table.</sub>

### Telescopes and surveys

The table lists the two parameters drawn in the figure, the primary mirror and the area of sky in one exposure, with the pixel scale, the area of each survey and its depth, in the order of the lower panel. The depths are not directly comparable: they are in different bands, and each survey defines its depth in its own way, as the column of definitions states. For Euclid, Roman and Rubin, the survey area and the depth are those estimated or planned for the complete survey.

| Survey | Primary mirror | Sky in one exposure | Pixel scale | Survey area | Depth | Definition of the depth | References |
|---|---|---|---|---|---|---|---|
| Euclid Wide Survey | 1.2 m | 0.54 deg² | 0.1″ | 14,000 deg² | I<sub>E</sub> = 26.2 | 5σ for a point-like source, estimated for the reference survey of 2021 | Mirror, sky in one exposure, area: [Q1 overview](https://arxiv.org/abs/2503.15302). Pixel scale: [VIS paper](https://arxiv.org/abs/2405.13492). Depth: [Scaramella et al. (2022)](https://arxiv.org/abs/2108.01201). |
| Gaia, Data Release 3 | two of 1.45 m × 0.5 m | continuous scan | 0.059″ × 0.177″ | whole sky | G ≈ 21 | limiting magnitude of the release | Mirrors, scan, pixel scale: [DR2 documentation](https://gea.esac.esa.int/archive/documentation/GDR2/Introduction/chap_cu0int/cu0int_sec_mission/cu0int_ssec_spacecraft_intro.html). Area: [EDR3 documentation](https://gea.esac.esa.int/archive/documentation/GEDR3/Introduction/chap_cu0int/cu0int_sec_mission/cu0int_ssec_scanning_law_concepts.html). Depth: [DR3 contents](https://www.cosmos.esa.int/web/gaia/dr3). |
| Pan-STARRS1 3π Survey | 1.8 m | about 7 deg² | 0.258″ | sky north of declination (Dec) −30° | r = 23.2 | mean 5σ for a point source in the stacked images | All values: [Chambers et al. (2016)](https://arxiv.org/abs/1612.05560). |
| COSMOS with Hubble's ACS | 2.4 m | 202″ × 202″ | 0.05″ | 1.64 deg² | F814W = 27.2 | 5σ for a point source | Mirror: [NASA, Hubble's optics](https://science.nasa.gov/mission/hubble/observatory/design/optics/). Sky in one exposure, pixel scale: [ACS Instrument Handbook](https://hst-docs.stsci.edu/acsihb/chapter-3-acs-capabilities-design-and-operations/3-5-acs-quick-reference-guide). Area, depth: [Koekemoer et al. (2007)](https://arxiv.org/abs/astro-ph/0703095). |
| Roman High-Latitude Wide-Area Survey, medium tier | 2.4 m | 0.281 deg² | 0.11″ | 2,283 deg² | F158 = 26.4 | 5σ for a point source, as planned | Mirror, sky in one exposure, pixel scale: [Roman documentation, Wide Field Instrument](https://roman-docs.stsci.edu/roman-instruments/the-wide-field-instrument). Area, depth: [Roman documentation, the survey](https://roman-docs.stsci.edu/roman-community-defined-surveys/high-latitude-wide-area-survey). |
| SDSS imaging | 2.5 m | continuous scan | 0.396″ | 14,555 deg² | r = 22.2 | 95% completeness for point sources | Mirror, scan: [DR7 instruments](https://classic.sdss.org/dr7/instruments/index.php). Pixel scale, depth: [DR12 scope](https://www.sdss4.org/dr12/scope). Area: [Aihara et al. (2011)](https://arxiv.org/abs/1101.1559). |
| DES, Data Release 2 | 4 m | 3 deg² | 0.263″ | about 5,000 deg² | r = 24.4 | a signal-to-noise ratio (S/N) of 10 in an aperture 1.95″ in diameter, median of the coadded catalog | Mirror, sky in one exposure, area, depth: [Abbott et al. (2021)](https://arxiv.org/abs/2101.05765). Pixel scale: [Flaugher et al. (2015)](https://arxiv.org/abs/1504.02900). |
| Rubin LSST | 8.4 m | 9.6 deg² | 0.2″ | 18,000 deg² in the main survey | r = 26.9 | 5σ for a point source, idealized for the coadded images after 10 years | All values: [Rubin key numbers](https://rubinobservatory.org/for-scientists/rubin-101/key-numbers). |

### Bands and observations of the same sky

The table gives the bands of each survey and its observations of the same sky. Each survey counts these observations in its own unit (pass, epoch, transit, orbit, visit). For Euclid, Roman and Rubin, the entries are those planned.

| Survey | Bands | Observations of the same sky | References |
|---|---|---|---|
| Euclid Wide Survey | one visible band (VIS, I<sub>E</sub>) and three near-infrared bands (NISP: Y, J, H) | one pass; four dithered frames per pointing | All values: [Scaramella et al. (2022)](https://arxiv.org/abs/2108.01201). |
| Gaia, Data Release 3 | G, G<sub>BP</sub>, G<sub>RP</sub> | 34 months of scanning in this release; on average about 70 transits of each source over the nominal five-year mission | Bands, months: [DR3 contents](https://www.cosmos.esa.int/web/gaia/dr3). Transits: [EDR3 documentation](https://gea.esac.esa.int/archive/documentation/GEDR3/Introduction/chap_cu0int/cu0int_sec_mission/cu0int_ssec_scanning_law_concepts.html). |
| Pan-STARRS1 3π Survey | g, r, i, z, y | designed as 60 epochs in the five bands; four exposures of a field per year in a filter | All values: [Chambers et al. (2016)](https://arxiv.org/abs/1612.05560). |
| COSMOS with Hubble's ACS | F814W | one orbit at each position (median exposure 2,028 s) | All values: [Koekemoer et al. (2007)](https://arxiv.org/abs/astro-ph/0703095). |
| Roman High-Latitude Wide-Area Survey, medium tier | F106, F129, F158 | two passes; each pointing is dithered three times | All values: [Roman documentation, the survey](https://roman-docs.stsci.edu/roman-community-defined-surveys/high-latitude-wide-area-survey). |
| SDSS imaging | u, g, r, i, z | 31,637 deg² of imaging for 14,555 deg² of unique area, overlaps included and the supernova runs left out: 2.2 times the unique area (computed) | All values: [DR12 scope](https://www.sdss4.org/dr12/scope). |
| DES, Data Release 2 | g, r, i, z, Y | typically 7 to 10 overlapping exposures of each position in each of the g, r, i and z bands, and fewer in Y, from six years of operations | All values: [Abbott et al. (2021)](https://arxiv.org/abs/2101.05765). |
| Rubin LSST | u, g, r, i, z, y | 800 visits per pointing in the main survey, over 10 years (fiducial) | All values: [Rubin key numbers](https://rubinobservatory.org/for-scientists/rubin-101/key-numbers). |

## How much sky is a square degree?

A square degree (deg²) is the area of a patch of sky 1° wide and 1° tall. The tip of a little finger held at arm's length is about 1° across and covers about one square degree. The full Moon is about half a degree across and covers about a fifth of one.

| | Square degrees |
|---|---|
| One patch of the DP2 sky map, the unit of the count maps in [`03_fields`](03_fields.ipynb) | about 0.03 |
| The full Moon | about 0.2 |
| A fingertip at arm's length | about 1 |
| One Rubin exposure | 9.6 |
| A fist at arm's length, about 10° across | roughly 100 |
| Orion, the whole constellation | 594 |
| DP2, coadded images and catalogs | about 3,000 |
| DP2, single-epoch images and catalogs | about 15,000 |
| The sky above the horizon at one moment | about 20,600 |
| The whole sky | about 41,253 |

The 3,000 square degrees of DP2's coadded images and catalogs are about 7% of the whole sky:
- about 5 times Orion, or about 14,000 full Moons;
- about 310 Rubin exposures side by side, without overlap; and
- about the area of a strip 150° long and 20° tall along the celestial equator. The region of DP2 that is covered somewhat like the future wide-fast-deep survey is of similar extent: from right ascension (RA) about 240° through 0° to about 30°, over about 20° of Dec.

The 15,000 square degrees of the single-epoch images and catalogs are about 36% of the whole sky, or nearly three quarters of the sky above the horizon at one moment.

If the sky were the surface of the Earth, one square degree would be about 12,400 km², about the land area of Connecticut. The 3,000 square degrees would be nearly four times the area of the United States, and the 15,000 would be more than all the land on Earth, which is about 29% of the surface.

<sub>Whole sky: 4π steradians, or 129,600/π square degrees. Areas of DP2, the field of view of 9.6 square degrees and the extent of the wide region: [DP2 Observations](https://dp2.lsst.io/overview/observations.html). Patch: a tract of about 1.66° per side is divided into 100 patches, [DP2 skymap](https://dp2.lsst.io/products/maps/skymap.html). Moon: mean apparent diameter 1,896″, [NASA Moon fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html). Finger and fist: [Chandra X-ray Center](https://chandra.si.edu/photo/scale.html). Orion: [table of the constellations](https://www.astro.keele.ac.uk/jkt/constellations.html), J. Southworth, Keele University. Earth: mean radius 6,371.0 km, [NASA Earth fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html); Connecticut (land, 12,542 km²) and the United States (9,833,517 km²), [U.S. Census Bureau](https://www.census.gov/geographies/reference-files/2010/geo/state-area.html); water on 71% of the surface, [USGS](https://www.usgs.gov/special-topics/water-science-school/science/how-much-water-there-earth). The other values are computed from these. The Rubin pages were read on 28 December 2026.</sub>
