"""Run all six analyses; each writes results.json + charts in its folder."""
import subprocess, sys, glob
for script in sorted(glob.glob("projects/*/analysis.py")):
    print("==", script); subprocess.run([sys.executable, script], check=True)
print("All six projects done.")
