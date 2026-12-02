import hashlib
import json
import os


def hash_file(path):
    h = hashlib.sha256()
    f = open(path, "rb")
    data = f.read(4096)
    while data:
        h.update(data)
        data = f.read(4096)
    f.close()
    return h.hexdigest()


baseline = {}
for name in os.listdir("test_folder"):
    full_path = "test_folder/" + name
    baseline[name] = hash_file(full_path)
    print(name, baseline[name])

if os.path.exists("baseline.json"):
    old = json.load(open("baseline.json"))
    for name in baseline:
        if baseline[name] != old[name]:
            print("⚠️ Changed:", name)
else:
    json.dump(baseline, open("baseline.json", "w"), indent=2)
    print("baseline saved")
