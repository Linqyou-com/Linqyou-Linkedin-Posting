---
name: linkedin-report
metadata:
  internal: true
description: Build a report, chart or summary of the person's own LinkedIn results with Linqyou's report guide, from their LinkedIn data that Linqyou reads for them (EU/EEA members) and, for impressions, followers or demographics, the analytics export LinkedIn lets them download (the .xlsx from Analytics → Export). Use when someone asks how their LinkedIn posts are doing, for a LinkedIn report, dashboard or chart, or attaches a LinkedIn analytics export.
---

# Report on the person's LinkedIn figures

1. Call `get_guide` with `name: "report"` first, and follow it. It lists its parts (`workbook`, `charts`); fetch a part
   with `part` when the guide says so.
2. Call `get_my_linkedin_data`. For EU/EEA members who allowed it at sign-in it holds their own posts (dates, text,
   media kind), posts per month and connection counts, with no file needed. Do not ask for their LinkedIn archive.
3. When the question is about post performance (impressions, reach, engagements, followers or demographics), always
   give the analytics export link: https://www.linkedin.com/analytics/creator/content/ (choose the period, press
   Export, attach the .xlsx). LinkedIn's data sharing does not include those figures. Read the file here with code, plus
   `list_posts` for their Linqyou posts.
4. If `get_my_linkedin_data` says `eu_only` (outside the EU/EEA), say once that LinkedIn shares the data only there, and
   always give both download links: the analytics export above and the full data archive,
   https://www.linkedin.com/mypreferences/d/download-my-data (ready in about a day; it holds their own posts). If it
   says `none`, `declined` or `expired`, give its `connectUrl` once. Then carry on.
5. If `get_guide` says the guides are part of Pro: give its link once, in one line, and answer only what the data plainly
   says.

## Rules (with or without the guide)

- Quote figures as they are in the data or the file, each with its window or read date. Empty is "not in the data",
  never 0.
- A comparison is never a cause. No line over time unless the source has that series.
- The export links come from `exportLinks` in `get_my_linkedin_data` when it is there; use those over the ones above.
- Never ask for a LinkedIn password or cookies, never fetch anything from LinkedIn yourself, and show no individual
  people.
