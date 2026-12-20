# TIDED Specifications (`tided-spec`)

Canonical open wire contracts, JSON Schemas, and versioned schema definitions for [TIDED](https://github.com/tided-io/tided).

External MCP clients, agent harnesses, plugins ([`tided-plugins`](https://github.com/tided-io/tided-plugins)), and downstream tools integrate against TIDED exclusively through the contracts versioned here.

## Contract families

| Directory | Schema / Contract | Status |
| :--- | :--- | :--- |
| `schemas/envelope/` | Read envelope (`fresh_as_of`, `changed_since`, `sha256`, budgets, upcoming `source_as_of`, `knowable_at`, untrusted framing) | Active (`v1` baseline; DR-007 & DR-008 in design) |
| `schemas/freshness/` | Source health outcomes, calendar-active freshness windows, and deterministic policy feature rows (`tided features` / `graphula/v1`) | In design (DR-007) |
| `schemas/manifest/` | `tided.toml` project manifest schema | Active (`v1`) |
| `schemas/worker/` | `fetch-worker`, `discover-worker` (`tided.discovery/v1`), `tided.search/v1`, and upcoming file-agnostic `Reader` / lens protocol | Active + DR-009 in design |
| `schemas/capture/` | `tided.page-components/v1`, `tided.capture-package/v1`, `tided.redirect-trace/v1` | Active (`v1`) |

## Governance and compatibility

- **Licence:** Apache-2.0 ([LICENSE](LICENSE)) with DCO (`Signed-off-by:`) on all commits.
- **Additive evolution:** Optional fields are added with `omitempty` semantics so existing manifests, stores, and harnesses keep working across upgrades. Breaking wire changes bump the explicit schema version string.
- **Contributing:** See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/DESIGN.md](docs/DESIGN.md). Contributors are invited to review and co-author schema drafts here alongside `tided-io/tided` decision records.
