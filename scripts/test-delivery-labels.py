"""Exercise the real shell provisioner against a stateful fake gh."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

script = Path(__file__).resolve().with_name("provision-delivery-labels.sh")
fake = '''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
from urllib.parse import unquote
p=Path(os.environ["LABEL_STATE"])
data=json.loads(p.read_text())
args=sys.argv[1:]
if args[:3]==["api","--paginate","--slurp"]:
    print(json.dumps([list(data.values())]))
elif args[:3]==["api","--method","POST"]:
    if os.environ.get("FAIL_POST")=="1":
        sys.exit(1)
    fields=dict(x.split("=",1) for x in args[4:] if "=" in x)
    name=fields["name"]
    if name in data:
        sys.exit(1)
    data[name]=fields
    p.write_text(json.dumps(data))
    print(json.dumps(fields))
elif args[0]=="api":
    name=unquote(args[1].rsplit("/",1)[-1])
    if name not in data or os.environ.get("FAIL_READBACK")=="1":
        sys.exit(1)
    print(json.dumps(data[name]))
else:
    sys.exit(1)
'''
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    gh=root/"gh"
    gh.write_text(fake)
    gh.chmod(0o755)
    state=root/"state.json"
    original={"priority:p0":{"name":"priority:p0","color":"abcdef","description":"custom"}}
    state.write_text(json.dumps(original))
    env=dict(os.environ, PATH=tmp+os.pathsep+os.environ["PATH"], LABEL_STATE=str(state))
    def run(name="fixture", **extra):
        return subprocess.run(["bash",str(script),name],env=dict(env,**extra),capture_output=True)
    assert run().returncode==0
    first=json.loads(state.read_text())
    assert len(first)==11 and first["priority:p0"]==original["priority:p0"]
    assert run().returncode==0 and json.loads(state.read_text())==first
    assert run("../other").returncode!=0
    assert run(FAIL_READBACK="1").returncode!=0
    state.write_text("{}")
    assert run(FAIL_POST="1").returncode!=0
    assert json.loads(state.read_text())=={}
print("Label provisioning positive, idempotent and negative tests passed")
