#!/usr/bin/env python3
"""Zero-dependency structural JSON Schema Draft 2020-12 validator for tided-spec fixtures."""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAIRS = [
    ("schemas/reader/reader-request.v1.schema.json", "fixtures/valid/reader-request.v1.json", True),
    ("schemas/reader/reader-response.v1.schema.json", "fixtures/valid/reader-response.v1.json", True),
    ("schemas/freshness/freshness-config.v1.schema.json", "fixtures/valid/freshness-config.v1.json", True),
    ("schemas/freshness/freshness-features.v1.schema.json", "fixtures/valid/freshness-features.v1.json", True),
    ("schemas/envelope/envelope.v1.schema.json", "fixtures/valid/envelope.v1.json", True),
    ("schemas/manifest/tided-toml.v1.schema.json", "fixtures/valid/tided-toml.v1.json", True),
    ("schemas/recipe/fetch-recipe.v1.schema.json", "fixtures/valid/fetch-recipe.v1.json", True),
    ("schemas/corridor/corridor-event.v1.schema.json", "fixtures/valid/corridor-event.v1.json", True),
    ("schemas/fetch/fetch-result.v1.schema.json", "fixtures/valid/fetch-result.v1.json", True),
    ("schemas/fetch/fetch-result.v1.schema.json", "fixtures/valid/fetch-result-refused.v1.json", True),
    ("schemas/fetch/fetch-result.v1.schema.json", "fixtures/invalid/fetch-result-bad-outcome.json", False),
    ("schemas/reader/reader-request.v1.schema.json", "fixtures/invalid/reader-request-bad-slug.json", False),
    ("schemas/freshness/freshness-features.v1.schema.json", "fixtures/invalid/freshness-features-bad-param.json", False),
    ("schemas/recipe/fetch-recipe.v1.schema.json", "fixtures/invalid/fetch-recipe-bad-driver.json", False),
]


def type_matches(val, t):
    if t == "null":
        return val is None
    if t == "boolean":
        return isinstance(val, bool)
    if t == "integer":
        return isinstance(val, int) and not isinstance(val, bool)
    if t == "number":
        return isinstance(val, (int, float)) and not isinstance(val, bool)
    if t == "string":
        return isinstance(val, str)
    if t == "array":
        return isinstance(val, list)
    if t == "object":
        return isinstance(val, dict)
    return False


def validate(schema, val, path="$"):
    errs = []
    if "const" in schema and val != schema["const"]:
        errs.append(f"{path}: expected const {schema['const']!r}, got {val!r}")
        return errs
    if "enum" in schema and val not in schema["enum"]:
        errs.append(f"{path}: {val!r} not in enum {schema['enum']!r}")
    if "type" in schema:
        types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(type_matches(val, t) for t in types):
            errs.append(f"{path}: expected type {types}, got {type(val).__name__}")
            return errs
    if isinstance(val, str):
        if "minLength" in schema and len(val) < schema["minLength"]:
            errs.append(f"{path}: string shorter than {schema['minLength']}")
        if "pattern" in schema and not re.search(schema["pattern"], val):
            errs.append(f"{path}: string {val!r} does not match /{schema['pattern']}/")
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        if "minimum" in schema and val < schema["minimum"]:
            errs.append(f"{path}: {val} < minimum {schema['minimum']}")
        if "maximum" in schema and val > schema["maximum"]:
            errs.append(f"{path}: {val} > maximum {schema['maximum']}")
    if isinstance(val, list) and "items" in schema:
        for i, item in enumerate(val):
            errs.extend(validate(schema["items"], item, f"{path}[{i}]"))
    if isinstance(val, dict):
        props = schema.get("properties", {})
        for req in schema.get("required", []):
            if req not in val:
                errs.append(f"{path}: missing required key {req!r}")
        addl = schema.get("additionalProperties", True)
        for k, v in val.items():
            if k in props:
                errs.extend(validate(props[k], v, f"{path}.{k}"))
            elif addl is False:
                errs.append(f"{path}: unexpected additional property {k!r}")
            elif isinstance(addl, dict):
                errs.extend(validate(addl, v, f"{path}.{k}"))
    return errs


def main():
    failed = 0
    # Ensure every schema file parses as valid JSON with $schema and $id.
    for dirpath, _, filenames in os.walk(os.path.join(ROOT, "schemas")):
        for fn in sorted(filenames):
            if fn.endswith(".json"):
                p = os.path.join(dirpath, fn)
                doc = json.load(open(p, encoding="utf-8"))
                if "$schema" not in doc or "$id" not in doc:
                    print(f"FAIL: {p} missing $schema or $id", file=sys.stderr)
                    failed += 1
    for sp, fp, expect_ok in PAIRS:
        schema = json.load(open(os.path.join(ROOT, sp), encoding="utf-8"))
        data = json.load(open(os.path.join(ROOT, fp), encoding="utf-8"))
        errs = validate(schema, data)
        ok = len(errs) == 0
        if ok != expect_ok:
            print(f"FAIL: {fp} against {sp}: expect_ok={expect_ok}, errs={errs}", file=sys.stderr)
            failed += 1
        else:
            tag = "PASS (valid)" if expect_ok else "PASS (rejected invalid)"
            print(f"  {tag}: {fp}")
    if failed:
        sys.exit(1)
    print(f"validate: {len(PAIRS)}/{len(PAIRS)} schema fixture checks passed")


if __name__ == "__main__":
    main()
