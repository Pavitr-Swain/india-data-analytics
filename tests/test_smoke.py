import glob, json, os, subprocess, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
def test_all_projects_run_and_produce_insight():
    scripts=sorted(glob.glob(os.path.join(ROOT,"projects/*/analysis.py")))
    assert len(scripts)==6
    for s in scripts:
        subprocess.run([sys.executable,s],check=True,capture_output=True)
        res=json.load(open(os.path.join(os.path.dirname(s),"results.json")))
        assert res["insight"] and res["recommendation"]
        assert glob.glob(os.path.join(os.path.dirname(s),"charts/*.png"))
