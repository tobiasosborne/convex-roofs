from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"src/al-lower"))
OUT=ROOT/"runs/al-copies"
from benchmark import wishart
from bounds import prepare
from support_caps import Support

def fixture(r,d=20):
    return wishart(d,r,20261210+1000*d+r)

