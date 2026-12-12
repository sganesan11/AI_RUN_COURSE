# Agent vs Human Comparison

1. **Time-Saving:** The agent correctly generated the complete multi-layer data pipeline (Bronze CSV ingestion → Silver Parquet cleaning with mixed date parsing & window deduplication → Gold aggregations → 6 automated DQ checks → Plotly dashboard), saving 15+ minutes of manual boilerplate coding.

2. **Mistake (Corrected):** The agent initially included `in_progress` students in the denominator (`total_enrollments = completed + in_progress + dropped`) for the dropout rate formula. A human reviewer caught this, noting that `in_progress` students are still active and have neither dropped nor completed. The SQL was corrected to calculate the dropout rate strictly against resolved outcomes (`completed + dropped`), or alternatively, to properly delineate active versus resolved enrollment pools.
