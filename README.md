# What 11 AI leaders predicted for 2027

An interactive chart of public X posts in which 11 AI founders and CEOs made predictions for 2027, with each leader linked to the original post and the full quotes available as CSV files.

Live chart: https://marutimax.github.io/predictions-2027/

## Method

I collected explicit predictions about 2027 from public X posts published between Dec 1, 2026 and Dec 31, 2026, 1:20 PM PT, by AI leaders, builders and investors with at least 50,000 followers on X. After excluding jokes, advice, product launch teasers and posts without a 2027 prediction, and reviewing the remaining posts, 24 qualifying leaders were left. From these, I kept only founders, CEOs and C-level leaders, which left 17. My original searches missed Chamath Palihapitiya. I added him later as a qualifying founder, bringing the totals to 25 qualifying leaders and 18 founders, CEOs or C-level leaders. From those 18, I selected the 11 with the most followers, allowing at most one person per company and counting companies under the same owner as one company, which gave 36 predictions from 14 posts. I grouped the predictions into themes and counted each leader only once per theme; the chart shows themes mentioned by at least two leaders. A separate AI model re-coded the original 34 predictions blind and matched on 31 of 34. Chamath's prediction was added after that check and coded by the same method. Harrison Chase's Dec 31 quote was added after that check and coded by the same method.

This is based on X posts and is not a survey.

## Data

Updated Dec 31, 2026: added Harrison Chase's Dec 31 quote on persistent agents, so the page counts 36 predictions.
- [predictions-public.csv](predictions-public.csv): each prediction, its theme, the exact quote and a link to the original post.
- [leaders-public.csv](leaders-public.csv): the 11 leaders included in the chart.
- [leaders-roles-public.csv](leaders-roles-public.csv): the 18 founders, CEOs and C-level leaders who qualified, with their roles, role sources and follower counts checked on Dec 31, 2026, and whether each is in the final 11. Michael Truell qualified but was left out because SpaceXSI is under the same owner as Elon Musk, and companies under the same owner count as one company.

## Build your own

To make your own chart and analysis for the leaders you follow, follow [BUILD-YOUR-OWN.md](BUILD-YOUR-OWN.md). It uses [template-leaders.csv](template-leaders.csv), [template-predictions.csv](template-predictions.csv), [themes.md](themes.md) and [prompt.md](prompt.md). The script [build_chart.py](build_chart.py) draws a bar chart from your two files and needs Python 3.10 or newer and Pillow ([requirements.txt](requirements.txt)).
