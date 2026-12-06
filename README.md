# The Niner Intake | UNC Charlotte Enrollment Analytics

UNC Charlotte enrolled **433 more first-year students** in Fall 2025 than in Fall 2023, even as the share of admitted students who enrolled fell from **24.7% to 23.3%**. The number of admission offers grew from 18,207 to 21,170, so a smaller share of a larger admitted group still produced a larger class.

![First-year enrollment rose while admissions yield fell](enrollment_and_yield.png)

## What a headcount forecast would have missed

Imagine Fall 2025 admission counts are available and the planning team needs a headcount estimate. I ran a one-year historical backtest using only Fall 2024 yield rates and Fall 2025 admission counts.

| Method | Fall 2025 estimate | Actual | Absolute error |
| --- | ---: | ---: | ---: |
| One overall Fall 2024 yield rate | 5,185 | 4,934 | 251 |
| Separate rates by applicant address group | 5,075 | 4,934 | 141 |

The second approach reduced this backtest's error by about 110 students. The result illustrates why a team planning orientation or advising capacity might track where admitted applicants come from. One backtest cannot establish which method will forecast better in future years. The estimates use reported fall admission counts and are conditional on those counts being available.

## How to reproduce

Run `python analyze.py` to recalculate the totals, yields, and forecast errors. Run `python analyze.py --chart` with Matplotlib installed to regenerate the chart. The [input CSV](admissions.csv) transcribes Section C1 from the university's reports. Yield is enrolled divided by admitted. Address groups follow the source's known physical address at application and should not be read as tuition-residency classifications.

Source: UNC Charlotte's [Common Data Set archive](https://ir.charlotte.edu/home/common-data-set/), Section C1 of the [2023–24](https://ir.charlotte.edu/wp-content/uploads/sites/871/2024/06/CDS_2023-2024.pdf), [2024–25](https://ir.charlotte.edu/wp-content/uploads/sites/871/2025/03/CDS_2024-2025.pdf), and [2025–26](https://ir.charlotte.edu/wp-content/uploads/sites/871/2026/10/CDS-2025-26.pdf) reports.
