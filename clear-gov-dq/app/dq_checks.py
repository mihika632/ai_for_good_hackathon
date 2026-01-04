from snowflake.snowpark.functions import col, count, datediff, current_date

def run_dq_checks(session, table_name, max_stale_days, min_salary):
    df = session.table(table_name)

    total_rows = df.count()

    # Duplicate check
    duplicates = (
        df.group_by("job_id")
          .count()
          .filter(col("count") > 1)
          .count()
    )

    # Invalid salary check
    invalid_salary = df.filter(col("salary") < min_salary).count()

    # Stale data check
    stale_records = df.filter(
        datediff("day", col("last_updated"), current_date()) > max_stale_days
    ).count()

    # Null check (simple)
    null_counts = {}
    for c in df.columns:
        null_counts[c] = df.filter(col(c).is_null()).count()

    return {
        "total_rows": total_rows,
        "duplicate_records": duplicates,
        "invalid_salary_records": invalid_salary,
        "stale_records": stale_records,
        "null_counts": null_counts
    }
