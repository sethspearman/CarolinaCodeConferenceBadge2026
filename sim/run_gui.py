#!/usr/bin/env python3
r"""Badge GUI simulator -- runs a REAL, unmodified badge sample code.py in
a pygame window styled to look like the actual badge (img/Badge Concept -
Green.png), with a live LCD patch, glowing NeoPixels, and clickable
buttons.

Usage:
    python run_gui.py                              # boots the Launcher menu
    python run_gui.py ..\samples\LEDLab\code.py     # run one sample directly

Controls: click SW1/SW2/SW3 on the badge artwork, or press 1/2/3 (0=BOOT)
on the keyboard. Close the window or Ctrl+C in the terminal to quit.

Requires: pip install pygame
"""

import argparse
import builtins
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HW_DIR = os.path.join(HERE, "hw")
HW_GUI_DIR = os.path.join(HERE, "hw_gui")

DEFAULT_REPO = os.path.dirname(HERE)


def guess_repo_root(start_dir):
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
        sys.exit(1)

    # hw_gui overrides take priority; anything it doesn't define (board,
    # busio, wifi, ...) falls through to the plain hw/ stubs.
    sys.path.insert(0, HW_GUI_DIR)
    sys.path.insert(1, HW_DIR)
    restore_fs = patch_filesystem(repo_root)

    import _gui
    _gui.init()

    print("=== Badge GUI simulator ===")
    print("Repo root : %s" % repo_root)
    print("Running   : %s" % sample_path)
    print("Controls  : click badge buttons, or 1/2/3/0 on keyboard")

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
