# Getting started with DP1 and DP2

<table>
<tr>
<td width="33%" valign="top"><a href="rubin_in_context.md#how-faint-is-rubin"><img src="magnitude_ranges.svg" alt="How faint is Rubin?" width="100%"></a><br><b>How faint is Rubin?</b><br><sub>From the naked eye to Hubble, on a common magnitude scale</sub></td>
<td width="33%" valign="top"><a href="rubin_in_context.md#where-the-fields-are"><img src="fields_among_stars.svg" alt="Where the fields are" width="100%"></a><br><b>Where the fields are</b><br><sub>The DP1 and DP2 fields among familiar stars</sub></td>
<td width="33%" valign="top"><a href="rubin_in_context.md#rubin-among-other-survey-telescopes"><img src="rubin_in_context.svg" alt="Rubin among other telescopes" width="100%"></a><br><b>Rubin among other telescopes</b><br><sub>The sky in one exposure and the primary mirrors of survey telescopes</sub></td>
</tr>
</table>

[Rubin in context](rubin_in_context.md) →

[Rubin Science Platform (RSP) in context](rsp_in_context.md) →

| Notebook | Description |
|---|---|
| [`00_schema`](00_schema.ipynb) | Saves every column of every catalog of Data Preview 1 (DP1) and Data Preview 2 (DP2) with its data type, unit, Unified Content Descriptor (UCD) and description, as served by the Table Access Protocol (TAP) service; marks the flags and, for DP2, the columns that Rubin's documentation deprecates or for which it states an issue; and lists the catalogs of the two releases side by side |
| [`01_column_ranges`](01_column_ranges.ipynb) | Gives, for every `Object` column queried, the number of objects with a value, the minimum, maximum and average over the whole catalog |
| [`02_one_star_four_catalogs`](02_one_star_four_catalogs.ipynb) | Follows one variable star, the RR Lyrae star V2 of the Milky Way satellite Virgo III, through the `Object`, `Source`, `ForcedSource` and `DiaSource` catalogs: shows which of them hold a row for it at each r-band visit, against the phase of its pulsation |
| [`03_fields`](03_fields.ipynb) | Shows the named DP1 and DP2 fields in one table, on a grid of right ascension (RA) and declination (Dec) and on a Mollweide map of the sky, and the number of objects in each patch of the sky, counted by the TAP service |
| [`04_table_access_protocol`](04_table_access_protocol.ipynb) | Queries the objects of every field through the TAP service and plots color-magnitude diagrams of every field |
| [`05_crowding`](05_crowding.ipynb) | Builds a lookup table of the objects per [square degree](rubin_in_context.md#how-much-sky-is-a-square-degree) in every field |

`dp2_tap_schema_columns.csv` is a local alternative to Rubin's [schema browser](https://sdm-schemas.lsst.io/) for looking up a column. `dp2.Object` descriptions are consistent with those on the [DP2 schema](https://sdm-schemas.lsst.io/dp2.html) page, a copy of which is `sdm_schemas_lsst_io_dp2.csv`.

`dp2_column_issues.csv` carries statements of the [DP2 documentation](https://dp2.lsst.io/) on deprecated columns, known issues and flags. [`00_schema`](00_schema.ipynb) writes them into `dp2_tap_schema_columns.csv`. DP2 documentation is the reference; updates can be expected.

## Row definition in each catalog

The catalogs describe the same sky in different ways, and one row stands for something different in each catalog.

The table gives four of the 18 catalogs on the [Catalogs](https://dp2.lsst.io/products/catalogs/index.html) page of the DP2 documentation. The TAP service serves 12 others: `ShearObject`, `IsolatedStarStellarMotions`, `DiaObject`, `ForcedSourceOnDiaObject`, `SSObject`, `SSSource`, `mpc_orbits`, `current_identifications`, `numbered_identifications`, `Visit`, `VisitDetector` and `CoaddPatches`. Two more, the visit summary and the deep coadd input summary, are accessible via [the Butler](https://dp2.lsst.io/access/index.html#the-butler) only.

| Catalog | Definition of a row | Number of rows |
|---|---|---|
| [`Object`](https://dp2.lsst.io/products/catalogs/object.html) | an astrophysical object at a static sky coordinate, detected with a signal-to-noise ratio above 5 in a deep coadd of any filter | distinct objects |
| [`Source`](https://dp2.lsst.io/products/catalogs/source.html) | a detection with a signal-to-noise ratio above 5 in a visit image | detections in single visit images, with or without a row in `Object` |
| [`ForcedSource`](https://dp2.lsst.io/products/catalogs/forced_source.html) | a measurement at the coordinates of an object in a visit image and in its difference image, "regardless of whether an above-threshold region was detected there in that particular image" | objects × visits, detected or not |
| [`DiaSource`](https://dp2.lsst.io/products/catalogs/dia_source.html) | a detection with a signal-to-noise ratio above 5 in a difference image | detections of change, astrophysical or not |

The terms, from the same documentation:
- a [visit](https://dp2.lsst.io/products/catalogs/visit.html) is "an observation in a single filter, obtained at a given time and sky coordinate"; the `Visit` catalog holds one row for each visit;
- a [visit image](https://dp2.lsst.io/products/images/visit_image.html) is an individual processed and calibrated image of the sky, with the data of one detector of the camera;
- a [deep coadd](https://dp2.lsst.io/products/images/deep_coadd.html) is the combination of multiple processed images of a patch of the sky in one filter; and
- a [difference image](https://dp2.lsst.io/products/images/difference_image.html) is "the result of subtracting a template coadd from a visit image".


## Rubin reading list

[Dissertations, theses and papers on Rubin](rubin_literature.md) is a reading list with a link for each entry, compiled on 26 December 2026:
- papers Rubin names for citation;
- 65 research papers;
- 43 dissertations and theses; and
- 17 of these on machine learning and AI, listed again in a section of their own.
