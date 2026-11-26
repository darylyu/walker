import os
import subprocess
import sys

from walker import __version__


def execute_command(target):
    os.chdir(target)
    command = sys.argv[1:]
    try:
        subprocess.check_call(command)
    except Exception as e:
        print(f"ERROR in {target}: {e}")


def main():
    if sys.argv[1:2] == ['--version']:
        print(f"walker {__version__}")
        return

    base = os.getcwd() + "/"
    targets = None

    # Get immediate child directories.
    for _root, dirs, _files in os.walk('.'):
        targets = dirs
        break  # dirty hack so we only get the first level

    # Traverse through the directories.
    for target in sorted(targets, key=lambda s: s.lower()):
        target_full_path = base + target
        print(f"\nwalker: in {target_full_path}", flush=True)
        execute_command(target_full_path)
        os.chdir(base)


if __name__ == '__main__':
    main()
