# Mandatory completion gate

Run from repository root:

    python -m unittest discover -s scripts -p test_validate_completion.py
    python scripts/validate_completion.py
    # With genuine review evidence:
    python scripts/validate_completion.py --reviews /path/to/export.json

Exit 1 means unresolved findings. Execution errors are not passes. Regenerate inventory for every completion claim. Reports in audit/completion/ cover inventory rows, not deduplicated rendered cards; counts overlap. Do not publish private review notes. No Firecrawl calls are needed. HTTP evidence is reused, not refreshed; refresh old results before claiming current availability (check_links.py skips cached URLs). A response does not prove relevance. Byte hashes catch exact copies, not perceptual similarity. Text normalization catches exact/name-substituted repetition, not every paraphrase. Review evidence checks are structural, not proof of reviewer identity or accuracy. Missing export means missing evidence, not proof no review occurred. Review subcategory and source ownership manually. Never auto-approve, remove entries or fabricate evidence. Apply corrections separately, regenerate inventory, verify live rendering and record exact commit, scope, counts, exceptions and individual editorial approvals. Never mark a category complete based on automated checks alone.

The existing continuation plan remains authoritative for other tasks. Check the latest Agent skills audit and current source identities before resuming. GitHub Actions reports are available as run artifacts; without a review export the gate deliberately flags missing evidence.
