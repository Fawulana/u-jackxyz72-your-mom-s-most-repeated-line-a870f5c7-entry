#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Writes one line -- the sentence Mom has repeated ten thousand times --
to /output/entry.txt. Deterministic, offline, standard library only.
"""

LINE = "Nanti kalau Mama sudah nggak ada, baru kamu nyesel."
# Chosen line: the guilt line an Indonesian mom drops at every scolding,
# in her own words and rhythm -- the sentence you hear at every age, at
# every argument, in the exact voice only your family recognises. One exact,
# vivid detail -- "kalau Mama sudah nggak ada" -- that no generic mom line
# can match, and the humour is the dark truth of having heard it ten
# thousand times growing up.


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
