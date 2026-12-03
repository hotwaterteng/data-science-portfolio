# Ip Soi Teng · Data Science Portfolio

[Live portfolio](https://hotwaterteng.github.io/data-science-portfolio/) · [Project directory](https://hotwaterteng.github.io/data-science-portfolio/#projects) · [Featured research](https://hotwaterteng.github.io/data-science-portfolio/#semester-project)

This portfolio presents my data science and marketing projects at the University of Macau, together with selected independent and earlier work.

## Featured CISC7204 research

**Hong Kong Housing Prices and First Marriage · Class B, Team 03 · Completed**

- **Question:** Were annual changes in private housing prices associated with first-marriage timing in Hong Kong from 1997 to 2025?
- **Approach:** Calendar-year joins of official aggregate series; descriptive comparisons; same-year and one-year-lag regressions with HAC standard errors and Holm adjustment; sensitivity checks.
- **Findings:** Women’s median first-marriage age rose from 26.8 to 31.3 years and men’s from 29.6 to 32.9. None of the four primary regression results met the 5% significance threshold after adjustment.
- **Limitation:** The study uses 29 annual territory-wide observations. The regressions describe aggregate associations and cannot establish whether housing prices cause individuals to marry later.

[Team repository and setup guide](https://github.com/bccyclwy/CISC7204-Team03-Housing-and-First-Marriage) · [Executed notebook](https://github.com/bccyclwy/CISC7204-Team03-Housing-and-First-Marriage/blob/main/Housing_Marriage_Analysis.ipynb) · [Python requirements](https://github.com/bccyclwy/CISC7204-Team03-Housing-and-First-Marriage/blob/main/requirements.txt) · [Data dictionary and sources](https://github.com/bccyclwy/CISC7204-Team03-Housing-and-First-Marriage/blob/main/data/README.md)

- [Figure 1: Housing prices and first-marriage timing](https://github.com/bccyclwy/CISC7204-Team03-Housing-and-First-Marriage/blob/main/outputs_v2/figures/01_long_term_trends.png)
- [Figure 3: First-marriage age composition](https://github.com/bccyclwy/CISC7204-Team03-Housing-and-First-Marriage/blob/main/outputs_v2/figures/03_age_group_shares.png)

The analysis uses aggregate statistics from [Hong Kong Rating and Valuation Department](https://www.rvd.gov.hk/en/publications/property_market_statistics.html) and [Hong Kong Census and Statistics Department](https://www.censtatd.gov.hk/en/web_table.html?id=115-01011). The Team 03 repository links the official tables, records the data snapshot and transformations, and documents provenance. See the [C&SD usage terms](https://www.censtatd.gov.hk/en/page_31.html). This portfolio credits the source agencies and links to the team’s public materials rather than republishing the project’s raw inputs.

## CISC7204 bonus entries

| Work | Public evidence |
| --- | --- |
| Assignment 01 · Peak House, Shrinking Household | [Analysis repository](https://github.com/hotwaterteng/data-science-project) |
| Assignment 02 · Mobile Payments and Credit Cards in Macao | [Project files and figure](https://github.com/hotwaterteng/data-science-portfolio/tree/main/assignment-02) |
| Bonus Assignment 03 · Data Wrangling with pandas | [Coursework summary](https://hotwaterteng.github.io/data-science-portfolio/#assignment-03) |

## Verification record · 3 December 2026

- Installed Team 03’s listed dependencies in a fresh Python 3.12 environment. Re-ran data preparation, analysis, report generation, and the team validation script on a copy of the public repository. Validation covered 29 annual observations, three source-file hashes, 12 models, and 15 figures.
- Ran all 24 notebook code cells in sequence using IPython in the same environment, without errors. The four recalculated primary estimates and adjusted p-values agree with the numbers shown in the portfolio at the displayed precision.
- Portfolio release: [project directory commit](https://github.com/hotwaterteng/data-science-portfolio/commit/7fb3d00d54d05be06d5ccd8256975a81764a23cb) and [featured-project documentation commit](https://github.com/hotwaterteng/data-science-portfolio/commit/614236a552644eacf1fd9a1163c6a6ee362289ce).
- **Classmate feedback:** Pending. A classmate’s actual comment, the resulting improvement, and its commit should be recorded here after the review. The commits above are implementation evidence, not evidence of a classmate review.

Open `index.html` to preview the portfolio. GitHub Pages serves it from the root of `main` without a build step.
