
# measures.py
# This file contains all five project measures.
import pandas as pd

def calculate_volume(df):
    """Calculate the total number of requests."""

    # Count the number of rows in the dataset
    return len(df)


def calculate_median_time_to_close(df):
    """Calculate the median closure time in calendar hours."""

    # Convert both date columns into datetime format
    raised = pd.to_datetime(df["RAISED_ON"], format="mixed",
                            dayfirst=True, errors="coerce")

    completed = pd.to_datetime(df["COMPLETED_ON"], format="mixed",
                               dayfirst=True, errors="coerce")

    # Keep only valid completed requests
    valid = raised.notna() & completed.notna() & (completed >= raised)

    # Calculate closure time in hours
    closure_hours = (completed[valid] - raised[valid]).dt.total_seconds() / 3600

    # Return the median closure time
    return closure_hours.median()

def calculate_90th_percentile_time(df):
    """Calculate the 90th percentile closure time in calendar hours."""

    raised = pd.to_datetime(df["RAISED_ON"], format="mixed",
                            dayfirst=True, errors="coerce")

    completed = pd.to_datetime(df["COMPLETED_ON"], format="mixed",
                               dayfirst=True, errors="coerce")

    valid = raised.notna() & completed.notna() & (completed >= raised)

    closure_hours = (completed[valid] - raised[valid]).dt.total_seconds() / 3600

    return closure_hours.quantile(0.90)

def calculate_open_backlog(df):
    """Count the requests that are still open."""

    # Count requests with OPEN status
    return (df["STATUS"] == "OPEN").sum()


def calculate_on_time_closure_share(df, allowed_time):
    """Calculate the percentage of completed requests closed on time."""

    raised = pd.to_datetime(df["RAISED_ON"], format="mixed",
                            dayfirst=True, errors="coerce")

    completed = pd.to_datetime(df["COMPLETED_ON"], format="mixed",
                               dayfirst=True, errors="coerce")

    valid = raised.notna() & completed.notna() & (completed >= raised)

    closure_hours = (completed[valid] - raised[valid]).dt.total_seconds() / 3600

    # Calculate the percentage closed within the allowed time
    return (closure_hours <= allowed_time).mean() * 100