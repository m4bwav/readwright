"""Build directory/, the Markdown and JSON copy of readwright for a plugin directory that takes no scripts.

Run: python dev/build_directory.py           rebuild it
     python dev/build_directory.py --check   name each file of it that is behind

directory_copy.py does the work. Here is what this repository sets for itself.
"""
import sys

from directory_copy import Copy

NOTE = """# readwright (directory edition)

The skill text and its references only. The command-line tool the skill drives
(`scripts/rw.py` with its `rw.sh` and `rw.ps1` launchers), tests and evals live
in the full repository: https://github.com/m4bwav/readwright. The skill needs
that tool to read a file, so clone the repository (or install the plugin from
it) and run `rw.py` from there.

"""
DESCRIPTION = (
    "Read ebooks and documents a section at a time instead of dumping them into context: outline, then only the "
    "chapters needed, then search. Covers EPUB, DOCX, PDF, MOBI, Office files and more, and reports DRM without "
    "removing it. The standard-library Python CLI the skill runs is in the GitHub repository."
)

if __name__ == "__main__":
    sys.exit(Copy(NOTE, DESCRIPTION).main(sys.argv[1:]))
