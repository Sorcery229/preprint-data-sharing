#!/usr/bin/env python
"""
Reproduce the summary statistics reported in the presubmission letter and RESULTS.md.

Inputs (regenerate from public sources per methods.md; not committed here):
  geo_threedate.parquet   GEO series with submission, release, pubdate
  sra_threedate.parquet   SRA BioProjects with submission, release (ENA), pubdate
  geo_primary.csv         GEO preprint-linked primary set (adds preprint_date, is_human)
  sra_primary.csv         SRA preprint-linked primary set

Usage:
  python compute_statistics.py --data-dir /path/to/data
"""
import argparse
import pandas as pd
from scipy.stats import mannwhitneyu

MONTH = 30.44  # days


def med_months(a, b):
    return ((a - b).dt.days / MONTH).median()


def main(d):
    g = pd.read_parquet(f"{d}/geo_threedate.parquet")
    s = pd.read_parquet(f"{d}/sra_threedate.parquet")

    print("== Full set (submission, release, publication) ==")
    for name, df in [("GEO", g), ("SRA", s)]:
        n = len(df)
        sub_rel = med_months(df["release"], df["submission"])
        rel_pub_d = (df["pubdate"] - df["release"]).dt.days.median()
        early6 = ((df["pubdate"] - df["release"]).dt.days / MONTH >= 6).mean() * 100
        print(f"{name}: n={n:,}  sub->release={sub_rel:.1f} mo  "
              f"release->pub={rel_pub_d:+.0f} d  public>=6mo-before-pub={early6:.1f}%")

    print("\n== Preprint-linked primary sets ==")
    for name, fn in [("GEO", "geo_primary.csv"), ("SRA", "sra_primary.csv")]:
        df = pd.read_csv(f"{d}/{fn}")
        for c in ["preprint_date", "release", "pubdate"]:
            df[c] = pd.to_datetime(df[c], errors="coerce")
        df = df.dropna(subset=["preprint_date", "release", "pubdate"])
        rel, pre, pub = df["release"], df["preprint_date"], df["pubdate"]
        # one-week tolerance: released within 7 days after publication counts as
        # released at publication, not after it (applied to both repositories)
        grace = pd.Timedelta(days=7)
        at = (rel <= pre).mean() * 100
        between = ((rel > pre) & (rel <= pub + grace)).mean() * 100
        after = (rel > pub + grace).mean() * 100
        print(f"{name}: n={len(df):,}  at/before-preprint={at:.1f}%  "
              f"between={between:.1f}%  after-publication={after:.1f}%")

        if "is_human" in df.columns:
            rp = (df["release"] - df["preprint_date"]).dt.days / MONTH
            h = rp[df["is_human"] == True]
            nh = rp[df["is_human"] == False]
            u, p = mannwhitneyu(h, nh, alternative="two-sided")
            print(f"       human vs non-human preprint->release: "
                  f"{h.median():.1f} vs {nh.median():.1f} mo  "
                  f"Mann-Whitney U p={p:.2e}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default="data")
    main(ap.parse_args().data_dir)
