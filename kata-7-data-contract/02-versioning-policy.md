# Retail Data Product Schema Versioning Policy

## 1. Purpose

This document defines how schema changes are
classified, versioned, reviewed and released.

The policy applies to:

- gold_daily_sales
- gold_returns_rate
- dim_region

## 2. Current Version

Schema Version: 1.0.0

Status: Initial release

Approval Status: Pending Data Product Owner approval

## 3. Semantic Versioning

Schema versions follow:

MAJOR.MINOR.PATCH

Example:

1.0.0

### MAJOR

Increment when a schema change breaks existing
consumer compatibility.

Example:

1.0.0 -> 2.0.0

### MINOR

Increment when backward-compatible functionality
or columns are added.

Example:

1.0.0 -> 1.1.0

### PATCH

Increment for documentation, metadata or
non-breaking corrections that do not alter
the consumer-facing data contract.

Example:

1.0.0 -> 1.0.1

## 4. Additive Changes

An additive change preserves existing
consumer behavior.

Examples:

1. Adding an optional column.
2. Adding a nullable description field.
3. Adding a new table without modifying
   existing tables.

Example:

ALTER TABLE gold_daily_sales
ADD COLUMN sales_channel VARCHAR;

This is additive because existing rows
and queries can continue to work.

However, consumers using SELECT *
or positional schemas must be assessed.

## 5. Breaking Changes

A breaking change causes existing consumers
to fail or changes their expected results.

Examples:

1. Removing an existing column.
2. Renaming a column.
3. Changing the business meaning of a field.
4. Changing the grain of a table.
5. Introducing a mandatory field that existing
   consumers cannot populate.

Example:

ALTER TABLE gold_daily_sales
RENAME COLUMN total_revenue TO net_revenue;

Existing queries referencing total_revenue
will fail.

This requires a MAJOR version increment.

## 6. Edge Case: Adding NOT NULL Column

Example:

ALTER TABLE gold_daily_sales
ADD COLUMN region_id INTEGER NOT NULL;

This may fail on a populated table because
existing records have no value for region_id.

A safer migration is:

1. Add region_id as nullable.
2. Backfill existing records.
3. Validate completeness.
4. Enforce NOT NULL after validation.

Classification depends on consumer impact.

If existing consumers remain compatible,
the migration may be treated as additive.

If consumers must change their queries or
data-loading logic, it is breaking.

## 7. Data Type Changes

A type change is not automatically breaking.

For example:

FLOAT -> DOUBLE

may preserve consumer compatibility.

However, the change must be evaluated for:

- Precision
- Data conversion
- Query compatibility
- Downstream application behavior

Any change that alters expected results
or causes existing queries to fail is breaking.

## 8. Approval Process

### Additive Changes

Required:

- Data Engineering review
- Automated schema validation
- Data contract validation
- Consumer compatibility checks

Approval:

Data Product Owner or delegated reviewer.

### Breaking Changes

Required:

1. Data Product Owner approval.
2. At least one affected Consumer Owner approval.
3. Impact assessment.
4. Migration plan.
5. Rollback plan.
6. Updated data contract.
7. Consumer notification.

Proposed notice period:

30 calendar days before implementation.

The actual notice period must be confirmed
with the consuming teams.

## 9. Version Control

All schema changes must be committed to Git.

Each change must include:

- Updated SQL DDL
- Updated ODCS contract
- Schema version
- Change classification
- Approval evidence
- Validation results

## 10. Release Gate

A schema change must not be released if:

- Naming standards fail.
- Contract validation fails.
- Breaking changes lack approval.
- Required consumer compatibility tests fail.