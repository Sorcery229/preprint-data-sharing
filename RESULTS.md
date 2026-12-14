# Results

All figures below are computed from the full GEO and SRA sets with real dates (no
imputation). SRA public-release dates come from EBI/ENA; GEO submission dates were
harvested per-series from the GEO web endpoint.

## 1. Full set (submission, release, publication; no preprint required)

| Measure | GEO | SRA |
|---|--:|--:|
| Records with all three dates | 221,213 | 228,482 |
| Median months, submission to public release | 4.2 | 7.2 |
| Median release-to-publication | +1 day | -3 days |
| % public at least 6 months before publication | 8.5% | 10.7% |

Datasets are submitted months before they are made public but open essentially at the
moment of publication.

## 2. Preprint-linked primary datasets

A preprint accompanied 11.3% of publication-linked GEO datasets and 12.1% of SRA
datasets. Primary datasets are those first generated and deposited by the paper that
produced them (earliest linked publication; deposits more than 12 months before the
preprint are excluded as reused pre-existing data).

| Measure | GEO | SRA |
|---|--:|--:|
| Primary preprint-linked datasets | 23,174 | 23,647 |
| % public at/before preprint posting | 9.2% | 9.3% |
| Median months, submission to release | 5.1 | 4.8 |
| Median months, preprint to release | 6.7 | 6.3 |
| Median months, release to publication | 1.0 | 1.0 |
| % released between preprint and publication | 74.2% | 69.0% |
| % released only after publication | 16.6% | 21.8% |

The between/after split uses a one-week tolerance window: a dataset released within
seven days after journal publication is counted as released at publication, not after it.
Applied consistently to both repositories.

## 3. Accession disclosure in preprints

Full-text search of every preprint for the associated accession: the accession appeared
in **40.2%** of preprint-and-accession pairs (20,944 of 52,138); 11,888 pairs contained
the exact recorded accession and 9,056 a related identifier from the same NCBI
submission. The remaining 59.8% contained no accession. Presence in the text indicates
disclosure of the identifier, not that the data were publicly accessible at that time.

## 4. Human vs non-human

Human datasets are released later than non-human datasets in both repositories.

| | GEO | SRA |
|---|--:|--:|
| Median months preprint to release, human | 7.2 | 7.1 |
| Median months preprint to release, non-human | 6.2 | 5.9 |
| Mann-Whitney U, two-sided | p = 5.2e-26 | p = 3.3e-34 |
