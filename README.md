# Do researchers really share data before publication?

A large-scale empirical analysis of pre-publication omics data-sharing practices
across the NCBI Gene Expression Omnibus (GEO) and the Sequence Read Archive (SRA).

## Summary

The imperative to share omics data openly and before formal publication has been a
cornerstone of open science for over 15 years. This project asks, at repository scale,
whether the community actually does so. We enumerate every accession in GEO and SRA,
link them to their publications and preprints, and reconstruct four dates per dataset:
repository submission, public release, journal publication, and (where present) preprint
posting.

**Uploading data early does not mean sharing it early.** Across all records with
complete submission, release, and publication dates (221,213 GEO series and 228,482 SRA
BioProjects), datasets are submitted a median of **4.2 months (GEO)** and **7.2 months
(SRA)** before they become public, yet they typically open only at the moment of
publication (median release-to-publication interval of **1 day in GEO** and **3 days in
SRA**). Fewer than 11% of datasets in either repository are public at least six months
before publication.

**Posting a preprint rarely means the data are open.** Among preprint-linked primary
datasets, only **9.2%** are public at or before preprint posting. Datasets are held
private a median of ~5 months after submission, remain unavailable a median of **6.7
months (GEO)** / **6.3 months (SRA)** after the preprint appears, and open only about
**1 month** before publication.

**Human data are released later than non-human data** in both repositories
(Mann-Whitney U, GEO p = 5.2e-26, SRA p = 3.3e-34).

See [RESULTS.md](RESULTS.md) for the full tables and [methods.md](methods.md) for the
pipeline. All reported numbers are in [data/summary_statistics.csv](data/summary_statistics.csv)
and are reproduced by [scripts/compute_statistics.py](scripts/compute_statistics.py).

## Repository scope

| Repository | Enumerated | Linked to a publication |
|---|--:|--:|
| GEO (GSE series) | 289,289 | 223,786 |
| SRA (BioProjects) | 1,070,391 | 254,770 |

## Data availability

The intermediate date tables (per-series submission/release/publication, ENA release
dates, Europe PMC preprint links) are large and are not committed here; the scripts
document how to regenerate them from public APIs (NCBI E-utilities, the NCBI BioProject
FTP dump, EBI/ENA, and Europe PMC).

## License

MIT (see [LICENSE](LICENSE)).
