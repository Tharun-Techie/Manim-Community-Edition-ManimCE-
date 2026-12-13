# ManimCE

Manim (Community Edition) animation project.

## Setup

```powershell
# create venv (already done if .venv exists)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# install dependencies
pip install -r requirements.txt
```

## Render

```powershell
# preview (low quality)
.\.venv\Scripts\manim.exe -pql example.py SquareToCircle

# high quality
.\.venv\Scripts\manim.exe -pqh example.py SquareToCircle
```

### ManimCE scenes (`scenes/`, run with `manim`)

```powershell
.\.venv\Scripts\manim.exe -pql scenes\aeroplane_takeoff.py AirplaneTakeoff
```

### ManimGL scenes (`from manimlib import *`, run with `manimgl`)

```powershell
# GLTest — basic square→circle sanity check
.\.venv\Scripts\manimgl.exe scenes\manimgl_test.py GLTest -w -l

# RiemannHypothesisGL — critical strip + zeta(s) winding (~15s)
# set SIGMA in the file to 0.5 (zeros hit origin) or 0.8 (miss)
.\.venv\Scripts\manimgl.exe scenes\riemann_hypothesis_gl.py RiemannHypothesisGL -w -l
```

## Scenes

| File | Engine | Class | Description |
| ---- | ------ | ----- | ----------- |
| `example.py` | ManimCE | `SquareToCircle` | sample square→circle |
| `scenes/aeroplane_takeoff.py` | ManimCE | `AirplaneTakeoff` | cartoon airplane taxi → takeoff |
| `scenes/manimgl_test.py` | ManimGL | `GLTest` | square→circle sanity check |
| `scenes/riemann_hypothesis_gl.py` | ManimGL | `RiemannHypothesisGL` | zeta zeros on Re(s)=1/2, toggle `SIGMA` |

## Project structure

- `example.py` — sample scene
- `scenes/` — put new scenes here
- `media/` — render output (git-ignored)
- `manim.cfg` — default Manim config
- `requirements.txt` — pinned dependencies

Manim docs: https://docs.manim.community/
