# Published results

Logs and summaries from the runs reported in the writeup live here, so anyone can check the
numbers or re-score the transcripts. Day-to-day and pilot logs stay in `logs/` (gitignored).

For each reported run, add a folder `results/<YYYY-MM-DD>-<name>/` containing:
- the `.eval` log files (open with `inspect view --log-dir results/<folder>`)
- `summary.md` from `python analysis/summarise.py results/<folder> --out results/<folder>/summary.md`
- `run.md`: the exact command(s), git commit, model IDs, judge IDs and date
