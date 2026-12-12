# Feature Specification: Tiny Log Summary CLI (`spec.md`)

## 1. Goal
Provide a lightweight Python CLI tool that ingests an input CSV file containing raw log events (`events.csv`), processes and normalises the records, aggregates them by service and log level, and outputs a summary report (`summary.csv`).

## 2. Inputs
* **File path:** `data/events.csv` (default) or specified via CLI arguments.
* **Columns:** `timestamp`, `level`, `service`, `message`.

## 3. Outputs
* **File path:** `data/summary.csv` (default) or specified via CLI arguments.
* **Columns:** `service`, `level`, `count`, `first_seen`, `last_seen`.

## 4. Normalisation Rules
* **Log Level:** Converted to uppercase (e.g., `info` $\rightarrow$ `INFO`, `warning` $\rightarrow$ `WARNING`). If missing or empty, normalise to `UNKNOWN`.
* **Service Name:** Trim leading/trailing whitespace and convert to lowercase (e.g., ` Auth-Svc ` $\rightarrow$ `auth-svc`). If missing or empty, normalise to `unknown-service`.
* **Timestamp:** Parsed as ISO-8601 UTC timestamps.

## 5. Grouping Rule
* Events are grouped by the composite key: **`service` + `level`**.

## 6. Aggregation
For each group (`service`, `level`), compute:
* **`count`:** Total number of matching events (integer).
* **`first_seen`:** Earliest ISO-8601 timestamp among the grouped events.
* **`last_seen`:** Latest ISO-8601 timestamp among the grouped events.

## 7. Edge Cases & Filtering
* **Missing Level:** Normalise missing level values to `UNKNOWN`.
* **Malformed Timestamp:** If a timestamp cannot be parsed as a valid ISO-8601 string, log a warning to stderr, assign a default sentinel timestamp (`1970-01-01T00:00:00Z`), and continue processing (do not crash).
* **Empty Input (`events.csv` is empty or contains only headers):** Output an empty `summary.csv` containing only the header row and exit with code `0`.
* **Minimum Count Filtering (`--min-count N`):** When specified, only output aggregated groups whose `count` is $\ge N$. Default behavior (`N=1`) retains all groups.

## 8. CLI Interface & Exit Codes
* **Command:** `python src/logsum.py [input] [output] [--min-count N]`
* **Exit Codes:**
  * `0`: Success (summary generated successfully or handled empty input).
  * `1`: General runtime error (e.g., input file not found, permission denied).
  * `2`: Malformed arguments or invalid CLI usage.

## 9. Out of Scope
* Real-time streaming log tailing or log ingestion servers.
* Graphical user interfaces (GUIs) or web dashboards.
* Advanced natural language processing (NLP) of log message text content.
* Database persistence or remote cloud storage backends.

---

## Signed Off
* **Signed by:** A. Engineer (Lead Developer)
* **Date:** 2026-12-11

## Implementation Notes
* **Surprise / Decision:** Handling malformed timestamps by logging a warning to `stderr` and assigning the Unix epoch sentinel (`1970-01-01T00:00:00Z`) allowed processing to continue smoothly without crashing the pipeline on dirty log files. Added `--min-count N` support for filtering low-frequency noise.