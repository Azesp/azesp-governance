"""Shared-account contributor attribution is owner-attested, not authenticated."""
AGENTS = {"chatgpt", "codex", "kiro", "copilot", "human-owner"}

def contributors_for(snapshot, attestation):
    if not isinstance(attestation, dict):
        raise ValueError("Missing trusted attestation")
    for key in ("pr", "headSha", "baseSha"):
        if attestation.get(key) != snapshot.get(key) or not snapshot.get(key):
            raise ValueError("Stale or wrong contributor attestation")
    if attestation.get("attestedBy") != "azasp":
        raise ValueError("Missing owner attestation")
    names = attestation.get("contributors")
    if not isinstance(names, list) or not names or any(
        not isinstance(x, str) or x not in AGENTS for x in names
    ) or len(set(names)) != len(names):
        raise ValueError("Invalid contributor roster")
    commits = snapshot.get("observedCommits")
    if not isinstance(commits, list) or not commits:
        raise ValueError("Missing commit inventory")
    shas = [c["sha"] for c in commits]
    if len(set(shas)) != len(shas) or shas[-1] != snapshot["headSha"]:
        raise ValueError("Incomplete commit inventory")
    if attestation.get("commitShas") != shas:
        raise ValueError("Commit inventory mismatch")
    return names

if __name__ == "__main__":
    from copy import deepcopy
    s = dict(pr="Azesp/factory-sandbox#1", headSha="a"*40, baseSha="b"*40,
             observedCommits=[dict(sha="a"*40)])
    a = dict(pr=s["pr"], headSha=s["headSha"], baseSha=s["baseSha"],
             attestedBy="azasp", contributors=["chatgpt"], commitShas=["a"*40])
    assert contributors_for(s,a)==["chatgpt"]
    for change in (dict(contributors=[]),dict(contributors=["unknown"]),
                   dict(contributors=["chatgpt","chatgpt"]),dict(commitShas=[]),
                   dict(attestedBy="other"),dict(headSha="c"*40)):
        try: contributors_for(s, a | change)
        except ValueError: pass
        else: raise AssertionError("Invalid attestation accepted")
    print("Contributor policy fixtures passed")
