# MedIntel AI — Data Quality & Validation Report

Generated on: 2026-09-23

## 1. Executive Summary

This report documents the validation, deduplication, enrichment status, and unmatched drug breakdown of the MedIntel AI medication and drug-drug interaction (DDI) knowledge base.

---

## 2. Dataset Metrics

| Dataset Name | Source Row Count | Cleaned Row Count | Removed / Filtered Rows | Unique Drugs / Entities |
|---|---|---|---|---|
| **DDI Interaction Callset** | 36,889 | 28,712 | 8,177 | 3,139 Unique Normalized Drugs |
| **Drug Metadata Enrichment** | 2,032 | 1,774 | 258 | 1,772 Unique Normalized Drugs |

---

## 3. Data Integrity & Verification Details

- **Unique DDI Drug Pairs**: 19,054 distinct bidirectional drug-drug interaction pairs.
- **Enrichment Metadata Coverage**:
  - Total Enriched Drugs: 1,774
  - Missing PubChem CIDs: 142
  - Missing ATC Codes: 243
- **Self-Interactions**: Filtered out during preprocessing (0 self-interaction records).

---

## 4. Unmatched Drug Diagnostic Analysis

Out of **3,139** unique drug names present across the 28,712 DDI interaction pairs, **1,573** drug names did not have an exact normalized string match in the 1,774 enrichment records.

### Breakdown of 1,573 Unmatched Drug Names:
- **MATCHED**: 0 records
- **FORMAT_VARIATION**: 27 records (Salt/ester variations matching parent compound CIDs)
- **REQUIRES_REVIEW**: 129 records (Long IUPAC chemical names or complex structures requiring clinical review)
- **UNRESOLVED**: 1417 records (Absent from enrichment source)

> [!IMPORTANT]
> In accordance with strict medical data rules, **0 speculative mappings** have been imported into the authoritative PostgreSQL tables. All DDI interaction pairs (28,712) remain preserved in PostgreSQL using normalized string identifiers, while enrichment metadata (CID/ATC) is linked only when authoritatively matched.
