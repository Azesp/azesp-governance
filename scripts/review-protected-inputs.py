"""Read-only pilot input loader. Caller must pin an independently accepted governance main revision."""
import json
import re

def load_inputs(get, revision, snapshot):
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Unpinned governance revision")
    match = re.fullmatch(r"Azesp/factory-sandbox#([1-9][0-9]*)", snapshot["pr"])
    if not match:
        raise ValueError("Outside pilot")
    head, base = snapshot["headSha"], snapshot["baseSha"]
    if not all(re.fullmatch(r"[0-9a-f]{40}", x) for x in (head, base)):
        raise ValueError("Invalid PR revision")
    prefix = "/repos/Azesp/azesp-governance/contents/planning/review-pilot/"
    import base64
    def read(path):
        data = get(prefix + path + "?ref=" + revision)
        if data["type"] != "file" or data["encoding"] != "base64":
            raise ValueError("Invalid protected input")
        return json.loads(base64.b64decode(data["content"].replace("\n",""), validate=True))
    policy = read("policy.json")
    attestation = read("attestations/" + match[1] + "-" + head + "-" + base + ".json")
    if policy.get("active") is not True or policy.get("repository") != "Azesp/factory-sandbox":
        raise ValueError("Inactive policy")
    if any(attestation.get(k) != snapshot[k] for k in ("pr","headSha","baseSha")):
        raise ValueError("Stale attestation")
    return policy, attestation

if __name__ == "__main__":
    import base64
    h,b = "a"*40,"b"*40
    s = dict(pr="Azesp/factory-sandbox#40",headSha=h,baseSha=b)
    policy = dict(active=True,repository="Azesp/factory-sandbox")
    def get(path):
        assert path.endswith("?ref="+h)
        value = policy if "/policy.json?" in path else s
        return dict(type="file",encoding="base64",content=base64.b64encode(json.dumps(value).encode()).decode())
    assert load_inputs(get,h,s)==(policy,s)
    for revision, snapshot in [("main",s),(h,dict(s,pr="Azesp/other#40"))]:
        try: load_inputs(get,revision,snapshot)
        except ValueError: continue
        raise AssertionError("Invalid input accepted")
    policy["active"]=False
    try: load_inputs(get,h,s)
    except ValueError: pass
    else: raise AssertionError("Inactive policy accepted")
    print("Protected input fixtures passed")
