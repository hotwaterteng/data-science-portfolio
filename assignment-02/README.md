# Assignment 02 · Mobile Payments and Credit Cards in Macao

CISC7204 Data Science and Data Visualization · Pair 08 · University of Macau

As mobile payments grew in Macao, did aggregate credit-card use decline? The revised proposal combined AMCM payment statistics with DSEC retail sales from **2019 Q1 through 2026 Q2**.

![Four panels comparing turnover, turnover-to-retail ratios, average transaction values, and indexed retail subsector sales](macao-payments.png)

## Findings from the revised proposal

| Measure | 2019 Q1 | 2026 Q2 |
| --- | ---: | ---: |
| Mobile-payment turnover | MOP 89.0 million | MOP 8,724.9 million |
| Credit-card turnover | MOP 5,664.2 million | MOP 6,005.3 million |
| Debit-card turnover | MOP 934.7 million | MOP 422.8 million |

Credit turnover rose **6.0%** between the endpoints and debit turnover fell **54.8%**. In 2026 Q2 the average transaction was **MOP 82.2** for mobile payments, **MOP 419.5** for credit cards and **MOP 221.6** for debit cards.

These aggregate patterns are consistent with credit cards continuing to be used alongside mobile payments. Identifying consumer switching requires customer- or merchant-level evidence. Mobile-linked card transactions may enter both payment series. DSEC retail sales and AMCM payment turnover have different coverage, so turnover-to-retail ratios should be read as descriptive comparisons.

## Contribution

I collected, cleaned and analysed DSEC retail sales and subsector data and served as the project coordinator and progress tracker. My partner prepared the AMCM payment series. We jointly reviewed the figure, calculations and interpretation.

## Inspect or reproduce

- [Original four-panel figure from the revised proposal](macao-payments.png)
- [Matched 30-quarter dataset](data/macao-payments-and-retail.csv)
- [Python data preparation](build_quarterly_data.py)

The matched CSV is included for inspection. To rebuild it, download the AMCM workbook and export DSEC’s quarterly retail-sales table from the source links below. Save the inputs in this directory as `data/amcm-payment-statistics.xls` and `data/dsec-retail-sales.xlsx`, retaining the original worksheet layout. Run these commands from the `assignment-02` directory. The four-panel figure is preserved from the revised proposal.

```sh
python -m pip install -r requirements.txt
python build_quarterly_data.py
```

The script joins the sources by calendar quarter, converts AMCM values from thousand to million MOP, and divides turnover in MOP by reported counts for average transaction values. DSEC sales and subsector columns are in million MOP. Subsector sales supply retail context while the payment figures are reported at territory level.

Sources: [AMCM Mobile Payment and Payment Card Statistics](https://cdn.amcm.gov.mo/uploads/attachment/2026-08/PC_MPS_time_series_22.xls) · [DSEC Quarterly Retail Sales Statistics](https://www.dsec.gov.mo/ts/#!/step2/PredefinedReport/zh-MO/16) · [Portfolio](https://hotwaterteng.github.io/data-science-portfolio/#assignment-02).
