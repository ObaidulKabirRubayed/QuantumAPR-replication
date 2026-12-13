import sys
import traceback
from pathlib import Path

path = sys.argv[1]
namespace = {"__name__": "__main__"}
stdout_parts = []

class Capture:
    def write(self, text):
        stdout_parts.append(text)
    def flush(self):
        pass

old_stdout = sys.stdout
sys.stdout = Capture()
status = "ok"
try:
    exec(compile(Path(path).read_text(encoding="utf-8"), path, "exec"), namespace)
except SystemExit:
    status = "ok"
except Exception:
    status = "error"
    traceback.print_exc(file=old_stdout)
finally:
    sys.stdout = old_stdout

print("STATUS", status)
print("---STDOUT---")
print("".join(stdout_parts).strip())
print("---OBJECTS---")
for name in ("qc", "circuit"):
    if name in namespace:
        print(name + "=" + str(namespace[name]))
