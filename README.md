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

## Project structure

- `example.py` — sample scene
- `scenes/` — put new scenes here
- `media/` — render output (git-ignored)
- `manim.cfg` — default Manim config
- `requirements.txt` — pinned dependencies

Manim docs: https://docs.manim.community/
