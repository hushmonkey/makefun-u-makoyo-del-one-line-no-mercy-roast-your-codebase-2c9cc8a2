line = "Your codebase has 47 folders named 'final', one test that only passes on your laptop, and a README that apologizes in advance."
assert 1 <= len(line) <= 180
import os
out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
open(out, "w", encoding="utf-8").write(line)
print(len(line), line)
