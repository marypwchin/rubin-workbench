# Rubin Workbench

<p>
<img src="assets/logo.png" alt="Rubin Workbench logo: a telescope, six colored stars and research books on a wooden workbench" width="220">
</p>

[![Checks](https://github.com/marypwchin/rubin-workbench/actions/workflows/checks.yml/badge.svg)](https://github.com/marypwchin/rubin-workbench/actions/workflows/checks.yml)

The notebooks in this repository explore the Vera C. Rubin Observatory's Data Preview 1 (DP1) and Data Preview 2 (DP2) on the Rubin Science Platform (RSP).

Rubin Observatory carries out the Legacy Survey of Space and Time (LSST). Until its renaming, [announced in January 2020](https://rubinobservatory.org/news/vera-rubin-naming), the project was named the Large Synoptic Survey Telescope, and the abbreviation remains in names such as LSSTCam and `lsst.io`.

## Status

This is an active and evolving workbench: a record of ongoing exploration. Comments, corrections and peer review are welcome.

## The workbench at a glance

[Rubin in context](0_getting_started/rubin_in_context.md) →

[RSP in context](0_getting_started/rsp_in_context.md) →

[Dissertations, theses and papers on Rubin](0_getting_started/rubin_literature.md) →

| Folder | What it holds |
|---|---|
| `0_getting_started/` | Six Jupyter notebooks that show what the catalogs hold, what values the columns take, how one star appears across four catalogs, where the DP1 and DP2 fields are, how to query the catalogs through the Table Access Protocol (TAP), and how crowded each field is. |

### Gallery

A few figures from the workbench; each opens the page it comes from.

<table>
<tr>
<td width="33%" valign="top"><a href="0_getting_started/rubin_in_context.md#how-faint-is-rubin"><img src="0_getting_started/magnitude_ranges.svg" alt="How faint is Rubin?" width="100%"></a><br><b>How faint is Rubin?</b><br><sub>From the naked eye to Hubble, on a common magnitude scale</sub></td>
<td width="33%" valign="top"><a href="0_getting_started/rubin_in_context.md#where-the-fields-are"><img src="0_getting_started/fields_among_stars.svg" alt="Where the fields are" width="100%"></a><br><b>Where the fields are</b><br><sub>The DP1 and DP2 fields among familiar stars</sub></td>
<td width="33%" valign="top"><a href="0_getting_started/rubin_in_context.md#rubin-among-other-survey-telescopes"><img src="0_getting_started/rubin_in_context.svg" alt="Rubin among other telescopes" width="100%"></a><br><b>Rubin among other telescopes</b><br><sub>The sky in one exposure and the primary mirrors of survey telescopes</sub></td>
</tr>
</table>

## Nuts and bolts

- The notebooks use RSP, which requires Rubin data rights. They were run with the `lsst-scipipe-12.3.0` image, which uses Python 3.13; `environment.yml` lists the other packages.
- The workbench refers to `Object`, `Source` and the other tables of DP1 and DP2 as catalogs, as the [Catalogs](https://dp2.lsst.io/products/catalogs/index.html) page of the [DP2 documentation](https://dp2.lsst.io/) does.
- `workbench.mplstyle` is the plotting style shared with OpenMC Workbench ([Paul Tol Bright colors](https://sronpersonalpages.nl/~pault/#fig:scheme_bright), inferno_r).
- Notebook outputs contain aggregates and figures, and the object ID of one star ([`0_getting_started/02_one_star_four_catalogs`](0_getting_started/02_one_star_four_catalogs.ipynb)).
- Parquet tables and the light curve the notebooks write are excluded from the repository by `.gitignore`. They hold identifiers, coordinates, magnitudes and fluxes of DP1 and DP2 objects, which only Rubin data rights holders may access.

## License

The code is released under the Apache License 2.0 (`LICENSE`, `NOTICE`). The text and figures (READMEs, notebook prose, plots) are released under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0).

## Citation

To cite this workbench, use `CITATION.cff`.

Please also cite the data and software it builds on:
- NSF-DOE Vera C. Rubin Observatory (2025), Legacy Survey of Space and Time Data Preview 1, DOI [10.71929/rubin/2570308](https://doi.org/10.71929/rubin/2570308); data release paper, DOI [10.71929/rubin/2570536](https://doi.org/10.71929/rubin/2570536).
- NSF-DOE Vera C. Rubin Observatory (2026), Legacy Survey of Space and Time Data Preview 2, DOI [10.71929/rubin/3382528](https://doi.org/10.71929/rubin/3382528); data release paper, DOI [10.71929/rubin/3377440](https://doi.org/10.71929/rubin/3377440).
- LSST Science Pipelines, DOI [10.3847/1538-4365/aeb5ed](https://doi.org/10.3847/1538-4365/aeb5ed).

## Acknowledgements

This material is based upon work supported in part by the National Science Foundation through Cooperative Agreements AST-1258333 and AST-2241526 and Cooperative Support Agreements AST-1202910 and 2211468 managed by the Association of Universities for Research in Astronomy (AURA), and the Department of Energy under Contract No. DE-AC02-76SF00515 with the SLAC National Accelerator Laboratory managed by Stanford University. Additional Rubin Observatory funding comes from private donations, grants to universities, and in-kind support from LSST-DA Institutional Members.

This research uses services or data provided by the Rubin Science Platform at NSF-DOE Vera C. Rubin Observatory, which is jointly funded by the U.S. National Science Foundation and the U.S. Department of Energy, Office of Science.

This publication is based in part on proprietary Rubin Observatory Legacy Survey of Space and Time (LSST) data, and was prepared in accordance with the Rubin Observatory data rights and access policies. All authors of this publication meet the requirements for co-authorship of proprietary LSST data.

## About

Rubin Workbench is maintained by [Mary P. W. Chin](https://marypwchin.github.io/) (me@marychin.org). Its sibling for neutron transport is [OpenMC Workbench](https://github.com/marypwchin/openmc-workbench).
