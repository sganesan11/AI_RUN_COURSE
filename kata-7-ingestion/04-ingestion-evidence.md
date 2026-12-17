# Ingestion Connector Evidence

## Application

Retail Transaction Ingestion

## Technology

- Python
- DuckDB
- CSV Source
- Logging
- Checkpoint JSON
- Dead-Letter Queue

## Test 1: Clean Run

Input:
Valid retail transaction CSV

Expected:
All valid rows loaded into bronze.

Actual:
[Enter actual row count]

Checkpoint Created:
[YES/NO]

Result:
[PASS/FAIL]

## Test 2: Schema Failure

Input:
Renamed order_id column to id.

Expected:
Batch rejected before loading.

Actual:
[Paste actual error]

New Bronze Rows:
[Enter actual count]

New Checkpoint:
[YES/NO]

Result:
[PASS/FAIL]

## Test 3: Dead-Letter Queue

Input:
Five records with null order_id.

Expected:
Five rejected records in dead-letter CSV.

Actual Rejected Rows:
[Enter actual count]

Valid Rows Loaded:
[Enter actual count]

Dead-Letter File:
[Enter actual filename]

Result:
[PASS/FAIL]

## Test 4: Retry With Exponential Backoff

Scenario:
Source file temporarily unavailable.

Expected:
Retry with delays of 2, 4 and 8 seconds,
up to three retries.

Actual Retry Attempts:
[Enter actual count]

Recovery Successful:
[YES/NO]

Result:
[PASS/FAIL]

## Test 5: Checkpoint and Replay

Checkpoint File:
checkpoints/last_successful.json

Batch ID:
[Enter actual batch ID]

Source Hash:
[Enter actual hash]

Valid Row Count:
[Enter actual count]

Duplicate Records After Replay:
[Enter actual count]

Result:
[PASS/FAIL]

## Final Result

[COMPLETED / NOT COMPLETED]