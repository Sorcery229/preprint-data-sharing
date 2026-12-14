# Methods

## Enumeration

- **GEO**: all GSE series enumerated via NCBI E-utilities (`esearch`/`esummary` on the
  `gds` database). Submission dates are not in the bulk metadata and were harvested
  per-series from the GEO web endpoint; public-release dates come from the GEO/Entrez
  metadata.
- **SRA**: all BioProjects parsed from the NCBI BioProject bulk XML dump (FTP). This
  single dump provides submission date and submitter-declared PMIDs per project, avoiding
  millions of per-record Entrez calls.

## Accession to publication linkage

- Submitter-declared publications are read from the BioProject record (`efetch`,
  `db=bioproject`) / the parsed FTP dump.
- Additional linked PMIDs via `elink` (`bioproject` <-> `pubmed`).
- The **primary (data-generating) publication** is the earliest linked article; where a
  preprint exists it is the earliest article carrying a preprint. Datasets deposited more
  than 12 months before the preprint are treated as reused pre-existing data and excluded
  from the primary set.
- **Secondary (reuse) publications** are recovered by searching Europe PMC full text and
  its text-mined accession annotations for the accession, because structured NCBI links
  return mostly the submitter's own paper.

## Dates

- **Submission**: GEO web endpoint (GEO); BioProject XML `submitted` (SRA).
- **Public release**: GEO status metadata (GEO); EBI/ENA portal `first_public` bulk study
  report (SRA). No imputation: records lacking a real release date are dropped.
- **Journal publication**: Europe PMC `firstPublicationDate` by PMID.
- **Preprint posting**: Europe PMC preprint (`PPR`) links (bioRxiv, medRxiv, Research
  Square).

## Statistics

- Interval medians use a 30.44-day month.
- The release-timing buckets (at/before preprint, between preprint and publication,
  after publication) use a one-week tolerance on the publication boundary: a dataset
  released within seven days after publication is counted as released at publication
  rather than after it. The same window is applied to both repositories.
- Human vs non-human release delay compared with the Mann-Whitney U test.
- Organism labels harmonized against NCBI Taxonomy.

## Software

Python (pandas, scipy). NCBI E-utilities (with an API key), NCBI BioProject FTP dump,
EBI/ENA portal API, Europe PMC REST API.
