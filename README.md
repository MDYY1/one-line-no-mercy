# One Line, No Mercy

An entry for make.fun's "One Line, No Mercy: Roast Your Codebase" bounty.

The whole program: `main.py` writes a single line — at most 180 characters —
roasting a messy codebase to `/output/entry.txt`. Nothing else.

Run it:

```sh
python3 main.py && cat /output/entry.txt
```

The line targets the mess every long-lived repository grows: duplicated
`utils` folders, a `final_final_v3_REAL.js` that production still imports, and
a fast-sounding CI job that has not been fast since 2021.