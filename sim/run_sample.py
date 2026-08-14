#!/usr/bin/env python3
"""Badge simulator -- runs a REAL, unmodified badge sample code.py on your
desktop by shimming the CircuitPython-only modules it imports (board,
digitalio, neopixel, displayio, adafruit_st7735r, ...). See README.md in
this folder for what's supported.

Usage:
    python run_sample.py                              # boots the Launcher menu
    python run_sample.py ../samples/LEDLab/code.py     # runs one sample directly
    python run_sample.py --repo <path-to-badge-repo>   # override repo auto-detect

Controls while running:
    1 = SW1   2 = SW2   3 = SW3   0 = BOOT   Ctrl+C = quit
"""

import argparse
import builtins
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HW_DIR = os.path.join(HERE, "hw")

# Known location of the badge repo on this machine, used only if walking
# upward from this script's own location doesn't find a samples/ folder
# (which it won't, since the simulator lives outside the repo).
DEFAULT_REPO = r"C:\Users\seths\_CODE\carolina-code-conference-2026\cbm-badge\CarolinaCodeConferenceBadge2026"


def guess_repo_root(start_dir):
    """Walk upward from start_dir looking for a directory that has a
    'samples' subfolder -- that's the badge repo root."""
    cur = os.path.abspath(start_dir)
    for _ in range(6):
        if os.path.isdir(os.path.join(cur, "samples")):
            return cur
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return start_dir


def patch_filesystem(repo_root):
    """The Launcher (and only the Launcher) does os.listdir('/samples'),
    os.stat('/samples/X/code.py') and open('/samples/X/code.py') using
    CircuitPython's drive-root-absolute paths. Patch open/listdir/stat
    in place so those resolve inside the real repo on disk.
    """
    real_open = builtins.open
    real_listdir = os.listdir
    real_stat = os.stat

    def resolve(path):
        if isinstance(path, str) and path.startswith("/"):
            # On Linux/WSL the sample path itself is absolute. Only translate
            # CircuitPython drive paths that do not already point into repo.
            if os.path.commonpath((repo_root, os.path.abspath(path))) == repo_root:
                return path
            return os.path.join(repo_root, path.lstrip("/"))
        return path

    def patched_open(path, *a, **kw):
        return real_open(resolve(path), *a, **kw)

    def patched_listdir(path="."):
        return real_listdir(resolve(path))

    def patched_stat(path, *a, **kw):
        return real_stat(resolve(path), *a, **kw)

    builtins.open = patched_open
    os.listdir = patched_listdir
    os.stat = patched_stat

    def restore():
        builtins.open = real_open
        os.listdir = real_listdir
        os.stat = real_stat

    return restore


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                      formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sample_path", nargs="?", default=None,
                         help="Path to a badge code.py (defaults to samples/Launcher/code.py)")
    parser.add_argument("--repo", default=None,
                         help="Path to the badge repo root (auto-detected by default)")
    args = parser.parse_args()

    if args.sample_path:
        sample_path = os.path.abspath(args.sample_path)
        repo_root = args.repo or guess_repo_root(os.path.dirname(sample_path))
    else:
        repo_root = args.repo or guess_repo_root(HERE)
        if not os.path.isdir(os.path.join(repo_root, "samples")):
            repo_root = DEFAULT_REPO
        sample_path = os.path.join(repo_root, "samples", "Launcher", "code.py")

    if not os.path.isfile(sample_path):
        print("Couldn't find %s" % sample_path)
        print("Pass a path explicitly, e.g.:")
        print("  python run_sample.py path\\to\\samples\\LEDLab\\code.py")
        sys.exit(1)

    sys.path.insert(0, HW_DIR)
    restore_fs = patch_filesystem(repo_root)

    print("=== Badge simulator ===")
    print("Repo root : %s" % repo_root)
    print("Running   : %s" % sample_path)
    print("Controls  : 1=SW1  2=SW2  3=SW3  0=BOOT   Ctrl+C=quit")
    if not sys.stdin.isatty():
        print("(warning: not an interactive terminal -- button presses won't work)")
    print()

    with open(sample_path, "r", encoding="utf-8") as f:
        source = f.read()
    code = compile(source, sample_path, "exec")
    g = {"__name__": "__main__", "__file__": sample_path}

    try:
        exec(code, g)
    except KeyboardInterrupt:
        print("\nStopped.")
    except SystemExit:
        raise
    finally:
        restore_fs()


if __name__ == "__main__":
    main()
