import subprocess, sys
out = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
raw = open("/output/entry.txt", "rb").read()
print("raw bytes:", len(raw), "raw chars:", len(raw.decode()))
assert len(raw.decode()) <= 1000, "RAW OUTPUT > 1000"
assert raw.decode() == open("entry.txt").read().rstrip("\n") or raw.decode() == open("entry.txt").read(), "mismatch"
print("VERIFIER OK raw<=1000")
