#!/usr/bin/env python3
"""Vibe Check.

An entry for the make.fun competition
"Vibe Check"
(u-pucuys-vibe-check-d15fe71b).

Running this program prints the vibe: one sentence, inside the
199-character gate. It names the codebase as a house renovated by
four different owners — one wing pristine TypeScript, one still
jQuery — and lands on the detail only this kind of repo has: a
file called temp.js, meant to live for an afternoon, that has run
production since 2019. No spaghetti, no TODO jokes; the truth of
the place is in the filename, and everybody who has inherited
a repository like this knows that filename by heart.
"""

# The whole entry is this one line; everything else in the file is plumbing.
LINE = "Our repo has the vibe of a house renovated by four different owners: one wing in pristine TypeScript, one in jQuery, and a file called temp.js that has run production since 2019."


def vibe() -> str:
    """Return the vibe: one sentence, exactly as it will be printed."""
    return LINE


def main() -> None:
    print(vibe())


if __name__ == "__main__":
    main()
