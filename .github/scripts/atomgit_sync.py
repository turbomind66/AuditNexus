#!/usr/bin/env python3
"""把当前目录的文件通过 AtomGit API 同步到指定仓库（逐文件：存在则更新，不存在则新建）。
用法: python atomgit_sync.py <token> <owner> <repo> [branch]
仅同步白名单文件，避免把 .git 之类带上去。
"""
import sys, os, base64, json, urllib.request, urllib.error, urllib.parse

TOKEN, OWNER, REPO = sys.argv[1], sys.argv[2], sys.argv[3]
BRANCH = sys.argv[4] if len(sys.argv) > 4 else "main"
BASE = "https://api.atomgit.com/api/v5/repos"
OWNER_Q = urllib.parse.quote(OWNER, safe="")  # 三段命名空间里的 / 要编码

# 要同步的文件（相对路径）
FILES = ["index.html", "README.md", "README-en.md", "LICENSE"]
for name in sorted(os.listdir("assets/screenshots")):
    if name.lower().endswith(".png"):
        FILES.append("assets/screenshots/" + name)


def api(method, path, payload=None):
    url = f"{BASE}/{OWNER_Q}/{REPO}/contents/{urllib.parse.quote(path)}?access_token={urllib.parse.quote(TOKEN)}"
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"Content-Type": "application/json",
                                          "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        try:
            body = json.loads(body)
        except Exception:
            pass
        return e.code, body


ok = True
for path in FILES:
    with open(path, "rb") as f:
        content = base64.b64encode(f.read()).decode()
    # 先查是否已存在（拿 sha）
    status, info = api("GET", path)
    existed = status == 200 and isinstance(info, dict) and "sha" in info
    msg = f"sync {path} ({'update' if existed else 'create'})"
    if existed:
        status, resp = api("PUT", path, {
            "content": content, "sha": info["sha"],
            "message": msg, "branch": BRANCH,
        })
    else:
        status, resp = api("POST", path, {
            "content": content, "message": msg, "branch": BRANCH,
        })
    good = status in (200, 201)
    print(f"{'OK ' if good else 'FAIL'} {path} -> HTTP {status}"
          + ("" if good else f" : {resp}"))
    ok = ok and good

print("ALL_OK" if ok else "HAS_ERRORS")
sys.exit(0 if ok else 1)
