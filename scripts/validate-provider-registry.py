"""Validate the closed v1 proposal. This schema cannot grant any approval."""
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate registry field")
    return dict(pairs)


def require(ok, field):
    if not ok:
        raise ValueError("Invalid registry field: " + field)


def validate(data):
    require(set(data) == {"schemaVersion", "scope", "providers", "runner", "recommendation",
                          "revalidateBy"}, "root")
    require(type(data["schemaVersion"]) is int and data["schemaVersion"] == 1, "schemaVersion")
    scope = data["scope"]
    require(scope == dict(repository="Azesp/factory-sandbox", solution="Azesp.FactorySandbox.sln",
                          purpose="internal-test-ci", framework="net10.0", platform="linux/amd64",
                          packable=False, redistribution=False, execution=False), "scope")
    for flag in ("execution", "packable", "redistribution"):
        require(scope[flag] is False, flag)
    require(data["runner"] == "protected-main/ephemeral-github-hosted/no-secrets/metadata-only", "runner")
    require(data["recommendation"] == "https://github.com/Azesp/azesp-governance/issues/194", "recommendation")
    deadline = datetime.strptime(data["revalidateBy"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    require(datetime.now(timezone.utc) < deadline, "expired")
    expected = {
        "Npgsql": ("9.0.4", "PostgreSql", "expression:PostgreSQL",
                   "https://github.com/npgsql/npgsql/blob/v9.0.4/LICENSE",
                   "postgres:17.6", "historical-only", "PostgreSQL Community"),
        "Microsoft.Data.SqlClient.SNI.runtime": ("6.0.2", "SqlServer", "file:LICENSE.txt", "LICENSE.txt",
                   "mcr.microsoft.com/mssql/server:2022-CU20-ubuntu-22.04", "manifest-only",
                   "Developer required, unverified"),
    }
    require(isinstance(data["providers"], list) and len(data["providers"]) == 2, "providers")
    for row in data["providers"]:
        require(set(row) == set("project package version sha256 license terms termsSha256 decision reviewEvidence servicingEvidence advisoryCheckedAt image".split()), "package fields")
        version, project, license_id, terms, tag, state, edition = expected.pop(row["package"])
        require(row["project"] == f"tests/Azesp.{project}.Tests/Azesp.{project}.Tests.csproj", "project")
        require((row["version"], row["license"], row["terms"]) == (version, license_id, terms), "package")
        for field in ("sha256", "termsSha256"):
            require(re.fullmatch("[0-9a-f]{64}", row[field]), field)
        require(row["decision"] == "pending" and all(row[k] is None for k in
                ("reviewEvidence", "servicingEvidence", "advisoryCheckedAt")), "decision")
        image = row["image"]
        require(set(image) == set("tag platformDigest source observation edition termsEvidence provenance scanTimestamp scanEvidence status".split()), "image fields")
        require((image["tag"], image["observation"], image["edition"]) == (tag, state, edition), "image")
        require(image["source"].startswith(("https://github.com/docker-library/repo-info/blob/",
                                            "https://mcr.microsoft.com/v2/mssql/server/manifests/")), "source")
        require(re.fullmatch("sha256:[0-9a-f]{64}", image["platformDigest"]), "digest")
        require(image["status"] == "denied" and all(image[k] is None for k in
                ("termsEvidence", "provenance", "scanTimestamp", "scanEvidence")), "image clearance")


if __name__ == "__main__":
    raw = (Path(__file__).resolve().parents[1] / "planning/providers/registry.json").read_text()
    # Reconcile with the reviewed-scope DevOps snapshot before changing evidence.
    require(hashlib.sha256(raw.encode()).hexdigest() ==
            "3406a0c5850b3eccc6885257a6fa349234c294d6882b6fe7fdf79eaa50414349", "snapshot digest")
    validate(json.loads(raw, object_pairs_hook=unique))
    for old, new in [('1,', 'true,'), ('"pending"', '"approved"'), ('false', '0'),
                     ('"denied"', '"allowed"'), ('9.0.4', '*'), ('2027-', '2000-'),
                     ('"schemaVersion":', '"schemaVersion":1,"schemaVersion":')]:
        try:
            validate(json.loads(raw.replace(old, new, 1), object_pairs_hook=unique))
        except ValueError:
            continue
        raise AssertionError("Unexpected acceptance: " + new)
    print("Registry v1 pending only. No license or execution grants.")
