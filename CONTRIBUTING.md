# Contributing to `tided-spec`

`tided-spec` is an open-source repository under [Apache-2.0](LICENSE) maintained by `@veronaimars` alongside `tided-io/tided`.

## Local gate (`hack/check.sh`)

Hosted GitHub Actions workflows are intentionally absent. Run the local gate before opening or updating any pull request:

```sh
sh hack/check.sh
```

## Commit and PR conventions

1. **Conventional Commits** (`feat`, `fix`, `docs`, `test`, `refactor`, `build`, `ci`, `chore`), imperative lowercase subject (<= 72 chars), one change per commit.
2. **DCO sign-off required** (`git commit -s`). Never add attribution trailers.
3. **Contract discipline:** Every schema change must document backward compatibility with existing manifests, stores, and MCP clients, and align with the corresponding decision record in `tided-io/tided/docs/decisions/`.
4. **Clean-room rule:** Specifications are written from public standards (RFCs, MCP spec, JSON Schema) and TIDED's own open interfaces.
