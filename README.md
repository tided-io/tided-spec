<!-- markframe:start -->
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/hero.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/hero-light.svg"/><img src="./brand/readme/hero.svg" width="100%" alt="TIDED Spec — Canonical Draft 2020-12 JSON Schemas and golden fixtures for TIDED."/></picture>
</p>

<p align="center">
  <a href="#ecosystem"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/nav-ecosystem.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/nav-ecosystem-light.svg"/><img src="./brand/readme/nav-ecosystem.svg" alt="Ecosystem"/></picture></a>&nbsp;
  <a href="#schemas"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/nav-schemas.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/nav-schemas-light.svg"/><img src="./brand/readme/nav-schemas.svg" alt="Schemas"/></picture></a>&nbsp;
  <a href="#validate"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/nav-validate.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/nav-validate-light.svg"/><img src="./brand/readme/nav-validate.svg" alt="Validate"/></picture></a>&nbsp;
  <a href="./docs/DESIGN.md"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/nav-design.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/nav-design-light.svg"/><img src="./brand/readme/nav-design.svg" alt="Design"/></picture></a>&nbsp;
  <a href="https://github.com/tided-io/tided"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/nav-tided-io-tided.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/nav-tided-io-tided-light.svg"/><img src="./brand/readme/nav-tided-io-tided.svg" alt="tided-io/tided"/></picture></a>&nbsp;
  <a href="https://github.com/tided-io/tided-plugins"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/nav-tided-plugins.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/nav-tided-plugins-light.svg"/><img src="./brand/readme/nav-tided-plugins.svg" alt="tided-plugins"/></picture></a>
</p>

<p align="center">
  <a href="./docs/DESIGN.md">
    <picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/feature.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/feature-light.svg"/><img src="./brand/readme/feature.svg" width="100%" alt="One schema repo shared by Core, Plugins, and Agents."/></picture>
  </a>
</p>

<p align="center">
  <a href="./schemas/reader/reader-request.v1.schema.json"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/card-reader.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/card-reader-light.svg"/><img src="./brand/readme/card-reader.svg" width="48.8%" alt="Reader Protocol (v1)"/></picture></a>&nbsp;
  <a href="./schemas/freshness/freshness-config.v1.schema.json"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/card-freshness.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/card-freshness-light.svg"/><img src="./brand/readme/card-freshness.svg" width="48.8%" alt="Freshness &amp; Bitmask (v1)"/></picture></a>
  <br/>
  <a href="./schemas/envelope/envelope.v1.schema.json"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/card-envelope.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/card-envelope-light.svg"/><img src="./brand/readme/card-envelope.svg" width="48.8%" alt="Read Envelope &amp; Exposure (v1)"/></picture></a>&nbsp;
  <a href="./schemas/manifest/tided-toml.v1.schema.json"><picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/card-manifest.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/card-manifest-light.svg"/><img src="./brand/readme/card-manifest.svg" width="48.8%" alt="Project Manifest (tided.toml)"/></picture></a>
</p>
<!-- markframe:end -->

<!-- markframe:block:sec-eco:start -->
<a id="ecosystem"></a>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/section-sec-eco.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/section-sec-eco-light.svg"/><img src="./brand/readme/section-sec-eco.svg" width="100%" alt="01 -- Contract Ecosystem Map"/></picture>
</p>
<!-- markframe:block:sec-eco:end -->

<!-- markframe:block:spec-layers:start -->
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/diagram-spec-layers.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/diagram-spec-layers-light.svg"/><img src="./brand/readme/diagram-spec-layers.svg" width="100%" alt="HOW TIDED-SPEC CONNECTS THE OPEN ECOSYSTEM -- SPECIFICATION / IMPLEMENTATIONS / PEERS &amp; AGENTS"/></picture>
</p>
<!-- markframe:block:spec-layers:end -->

<!-- markframe:block:sec-schemas:start -->
<a id="schemas"></a>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/section-sec-schemas.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/section-sec-schemas-light.svg"/><img src="./brand/readme/section-sec-schemas.svg" width="100%" alt="02 -- Active Schema Inventory"/></picture>
</p>
<!-- markframe:block:sec-schemas:end -->

<!-- markframe:block:schemas-table:start -->
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/table-schemas-table.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/table-schemas-table-light.svg"/><img src="./brand/readme/table-schemas-table.svg" width="100%" alt="TABLE 1 — PUBLISHED DRAFT 2020-12 JSON SCHEMAS IN TIDED-SPEC"/></picture>
</p>

<details>
<summary>Copy as Markdown</summary>

| Schema File | Contract Scope | Fixtures | Status |
| :--- | :--- | ---: | ---: |
| `schemas/reader/reader-request.v1` | Subprocess reader request | `1 valid · 1 bad` | active |
| `schemas/reader/reader-response.v1` | Structured index + /ModDate | `1 valid` | active |
| `schemas/freshness/freshness-config.v1` | 63-bit operating window config | `1 valid` | active |
| `schemas/freshness/freshness-features.v1` | Null-honest Graphula rows | `1 valid · 1 bad` | active |
| `schemas/envelope/envelope.v1` | Read provenance + exposure | `1 valid` | active |
| `schemas/manifest/tided-toml.v1` | Project tided.toml contract | `1 valid` | active |

<sub>TABLE 1 — PUBLISHED DRAFT 2020-12 JSON SCHEMAS IN TIDED-SPEC</sub>

</details>
<!-- markframe:block:schemas-table:end -->

<!-- markframe:block:sec-validate:start -->
<a id="validate"></a>
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/section-sec-validate.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/section-sec-validate-light.svg"/><img src="./brand/readme/section-sec-validate.svg" width="100%" alt="03 -- Validate Locally"/></picture>
</p>
<!-- markframe:block:sec-validate:end -->

<!-- markframe:block:validate-term:start -->
<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/code-validate-term.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/code-validate-term-light.svg"/><img src="./brand/readme/code-validate-term.svg" width="100%" alt="SESSION 1 — ZERO-DEP SCHEMA GATE · EXPAND BELOW TO COPY"/></picture>
</p>

<details>
<summary>Copy runnable commands</summary>

```bash
git clone https://github.com/tided-io/tided-spec.git && cd tided-spec
sh hack/ci.sh
```

</details>
<!-- markframe:block:validate-term:end -->

<!-- markframe:block:compat-note:start -->
<p align="center">
  <a href="./CONTRIBUTING.md">
    <picture><source media="(prefers-color-scheme: dark)" srcset="./brand/readme/callout-compat-note.svg"/><source media="(prefers-color-scheme: light)" srcset="./brand/readme/callout-compat-note-light.svg"/><img src="./brand/readme/callout-compat-note.svg" width="100%" alt="NOTE: Additive evolution with explicit version bumps on breaking changes"/></picture>
  </a>
</p>
<!-- markframe:block:compat-note:end -->

<!-- markframe:footer:start -->
---

<div align="center">

<sub>Built with [markframe](https://github.com/grassclaw/markframe)</sub>

</div>
<!-- markframe:footer:end -->
