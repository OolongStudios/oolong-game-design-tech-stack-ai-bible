"""Takes pictures of a Godot scene without a window popping up.

    python shoot.py <project folder> <res://scene.tscn> <output folder> [options]

      --at 1,3,10                  when to take a picture, in seconds of game time
      --size 1280x720              picture size
      --do jump@1.5,move_right@2:0.8   input actions: name@when, or name@when:seconds held
      --godot <path>               the console Godot 4 program (or set GODOT)
      --timeout 120                give up after this many real seconds

Godot can't draw with --headless, so this opens a real window, but borderless, unfocused and far
off-screen, where nobody sees it. The project's own window settings (often fullscreen) win over Godot's
--windowed flag, so they are replaced through override.cfg for as long as the run takes.
Exit code 0 only if every picture was saved shows more than one flat color,
and Godot printed no script or shader error.
Python 3.8+, standard library only.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

HIDDEN = """[display]
window/size/mode=0
window/size/borderless=true
window/size/no_focus=true
window/size/initial_position_type=0
window/size/initial_position=Vector2i(-9000, -9000)
window/size/window_width_override={}
window/size/window_height_override={}
"""
BAD = ("SCRIPT ERROR", "SHADER ERROR", "Parse Error", "SHOOT FAILED", "Failed to load script")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("project", type=Path)
    p.add_argument("scene")
    p.add_argument("out", type=Path)
    p.add_argument("--at", default="1,3,10")
    p.add_argument("--size", default="1280x720")
    p.add_argument("--do", default="")
    p.add_argument("--godot", default=os.environ.get("GODOT") or shutil.which("godot"))
    p.add_argument("--timeout", type=float, default=120)
    a = p.parse_args()
    if not a.godot:
        sys.exit("Where is Godot? Pass --godot or set GODOT.")
    if not (a.project / "project.godot").is_file():
        sys.exit(f"No project.godot in {a.project}")
    try:
        width, height = (int(n) for n in a.size.split("x"))
    except ValueError:
        sys.exit("--size looks like 1280x720")
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)

    override = a.project / "override.cfg"
    try:
        with open(override, "x", encoding="utf8") as f:   # "x": never replace one that is already there
            f.write(HIDDEN.format(width, height))
    except FileExistsError:
        sys.exit(f"{override} already exists. If a stopped run left it, delete it; if it is yours, move it away first.")
    try:
        run = subprocess.run(
            [a.godot, "--path", str(a.project), "--audio-driver", "Dummy", "--fixed-fps", "60",
             "--script", str(Path(__file__).resolve().with_name("shoot.gd")), "--",
             f"--scene={a.scene}", f"--out={out.as_posix()}", f"--at={a.at}", f"--size={a.size}", f"--do={a.do}"],
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf8", errors="replace", timeout=a.timeout)
    except subprocess.TimeoutExpired:
        sys.exit(f"Godot was still running after {a.timeout:.0f} s and was stopped.")
    finally:
        override.unlink(missing_ok=True)

    lines = run.stdout.splitlines()
    shots = [l[5:] for l in lines if l.startswith("SHOT ")]
    errors = [l.strip() for l in lines if any(b in l for b in BAD)]
    print("\n".join(shots))
    for e in dict.fromkeys(errors):
        print("ERROR:", e, file=sys.stderr)
    wanted = len([t for t in a.at.split(",") if t])
    if len(shots) != wanted:
        print(f"Only {len(shots)} of {wanted} pictures were saved.", file=sys.stderr)
    sys.exit(1 if errors or run.returncode or len(shots) != wanted else 0)


if __name__ == "__main__":
    main()
