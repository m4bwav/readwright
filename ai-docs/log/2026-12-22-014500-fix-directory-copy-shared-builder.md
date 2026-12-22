## [2026-12-22] fix | one shared builder for `directory/`

`directory/` is a copy of this plugin without scripts, for a plugin directory that takes none. Seven plugins build such a copy, each with its own version of the same script.

- A test runs `python dev/build_directory.py --check`, which names each file that is behind. Research notes, lessons and other upkeep records alone do not fail it.
- The common part of the builder is the new `dev/directory_copy.py`, the same file in seven plugins. It has its tests in unity-agent. `dev/build_directory.py` keeps this repository's note, description and folders.

The rule for the next session is in AGENTS.md.
