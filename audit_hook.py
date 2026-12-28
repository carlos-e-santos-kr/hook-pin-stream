import datetime, json, pathlib, sys
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
target = pathlib.Path(sys.argv[1])
for idx, raw in enumerate(target.read_text().splitlines(), 1):
    line = raw.strip()
    if line and not line.startswith("#") and "==" not in line:
        rec = {"ts": now, "line": idx, "pkg": line, "pinned": False}
        print(json.dumps(rec))