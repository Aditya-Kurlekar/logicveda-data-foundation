\# LogicVeda Data Foundation



Repository for the LogicVeda Data Science \& Analytics project.



\## Requirements



\- Python 3.11+

\- Docker

\- Git



\## Local Setup



Create a Python virtual environment:



```bash

py -3.13 -m venv .venv



## Task 2 – Project Metrics

The `measures.py` module contains five functions used to calculate project metrics from the April 2026 requests dataset.

### Metrics Implemented

| Metric | Description |
|---|---|
| Request Volume | Total number of requests |
| Median Time to Close | Median closure time in calendar hours |
| 90th Percentile Time to Close | 90th percentile closure time in calendar hours |
| Open Backlog | Number of requests with OPEN status |
| On-Time Closure Share | Percentage of completed requests closed within the allowed time |

### Calculation Assumptions

- Closure time is calculated using `COMPLETED_ON - RAISED_ON`.
- Time is measured in calendar hours.
- Only valid completed requests are included in closure-time calculations.
- Open requests are counted using the `STATUS` column.
- A temporary SLA of 48 hours is used for the on-time closure calculation. This assumption requires confirmation.

### Usage

```python
import pandas as pd
from measures import (
    calculate_volume,
    calculate_median_time_to_close,
    calculate_90th_percentile_time,
    calculate_open_backlog,
    calculate_on_time_closure_share
)

df = pd.read_csv("data/raw/AEFS_requests_2026_04.csv")

print(calculate_volume(df))
print(calculate_median_time_to_close(df))
print(calculate_90th_percentile_time(df))
print(calculate_open_backlog(df))
print(calculate_on_time_closure_share(df, 48))
```
