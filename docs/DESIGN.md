# `tided-spec` Design and Scope

**Status:** initial scope (open for collaborator input alongside `tided-io/tided` DR-007, DR-008, and DR-009).

## Purpose

Provide one canonical, language-neutral home for TIDED's public contracts so the core daemon (`tided-io/tided`), external plugins (`tided-io/tided-plugins`), MCP harnesses, and downstream pipelines share exact, testable wire definitions without importing Go internal packages.

## Initial schema roadmap

1. **Freshness & provenance (DR-007):** `fresh_as_of`, `source_as_of` (+ `source_as_of_basis`), `knowable_at`, typed fetch outcomes (`changed`, `unchanged`, `failed_retryable`, `failed_permanent`, `failed_config`), source health/silence records, calendar-active freshness windows, and deterministic `tided features` JSONL rows (compatible with optional Graphula policy gates).
2. **Trust envelope (DR-008):** Versioned untrusted-content framing for MCP reads (`delimited` / `none`, collision-safe nonce delimiter, `content_altered` / `neutralized` honesty counters) with a clean rollout path for existing JSON consumers.
3. **File-agnostic `Reader` / lens & driver wire protocols (DR-009):** Request/response schemas for `fetch-worker`, external `Reader` lenses (such as `tided-reader-pdf`), `tided.search/v1`, and `tided.discovery/v1`.
4. **Manifest and structural capture (`v1`):** JSON Schemas mirroring `tided.toml`, `tided.page-components/v1`, `tided.capture-package/v1`, and `tided.redirect-trace/v1`.
5. **Typed fetch result (`schemas/fetch/fetch-result.v1.schema.json`):** The object `tided fetch <url> -json` prints for a success and a failure alike: `outcome`, `status`, `reason`, `retry_after_s`, `signals`, the one `next` step with `next_command`, and under `-auto` the `hops` taken and the `candidates` a probe found. An external fetch driver answers with the same `files`, `final_url`, `content_type`, `status` and `error` fields, and reports `status` on a success and on a refusal. The read envelope carries `robots_policy = "operator_opt_out"` for a version fetched with a `robots.txt` check skipped by the operator (DR-011).
