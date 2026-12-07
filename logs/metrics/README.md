# Metrics drop folder
Drop Instagram Insights / Meta Business Suite exports here as CSV, named `<channel>_<YYYY-MM-DD>.csv` (e.g. `meme_2026-12-13.csv`).
Minimum columns: `post_date, permalink or caption start, reach, shares, saves, comments, likes, follows, plays (reels)`.
`/weekly` reads every file here, joins it to `logs/content_log.csv` by date + hook, and fills the metric columns.
