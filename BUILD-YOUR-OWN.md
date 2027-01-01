# Build your own predictions chart

## Quick way

Copy this prompt into your AI assistant or agent and fill in the blanks at the top. The assistant or agent will do the rest.

```text
FILL IN THESE BLANKS:
Leaders (X handles): [LIST THE X HANDLES]
Topic (optional): [ADD A TOPIC, OR LEAVE BLANK]

Then do the rest yourself. If the leaders are still blank, ask me for them first.

1. Find each person's explicit predictions about 2027 that they posted on X between December 1 and December 31, 2026. Limit the search to the topic if I gave one. Read linked threads and longer articles too. Skip jokes and advice that contains no prediction. List each prediction with the exact quote and a direct link to the post. Tell me about anyone for whom you found no predictions, or whose posts you could not access.
2. Code each prediction into themes using https://github.com/marutimax/predictions-2027/blob/main/themes.md. If needed, or if you cannot open that list, create clearly defined themes from the predictions. Add new themes when a prediction does not fit.
3. Count the different leaders mentioning each theme. Count each leader only once per theme and write the result as N of M leaders, where M is the number of leaders for whom you found predictions.
4. Flag themes driven by one person, such as a theme mentioned by only one leader or one where a single leader made many of the predictions.
5. Make a simple bar chart of these counts, labeled N of M. If you cannot create an image, use a table.
6. Write a short summary of where these leaders agree, where they split, and what few of them mention. Check the quotes before saying people agree, and note that a missing topic does not mean someone ignores it.

Verify every quote and link against the original post. Do not invent any quotes, links, predictions or counts. If you cannot search or verify something, tell me and ask me to paste the posts.
```

Check the quotes and links yourself before you share the result.

## Detailed steps

If you prefer to do the analysis yourself, start with the two templates: [template-leaders.csv](template-leaders.csv) and [template-predictions.csv](template-predictions.csv). They have the same columns as the [published data](README.md#data). Copy each file and delete its example row before adding your own data. The example row in each file repeats a real prediction from the published data and is labeled EXAMPLE.

All the steps through writing your analysis can be done in Google Sheets. If you want a script to count and draw the chart for you, step 6 explains how to run it.

## 1. Pick your leaders

Write down your selection rule before you look at anyone's predictions. This stops you from picking people because you already like what they predicted. Write down:

- Who qualifies and why you chose them
- Which sources you will read, and the start date, end date and time zone
- What counts as a prediction and what you will leave out
- What you will do if a person has no qualifying prediction

For example, your rule could be: "These five engineering leaders whose work I read. I will use their public X posts from December 1 to December 31, 2026, Pacific Time. I will keep explicit predictions about 2027."

My searches surfaced more than 210 accounts. Of those, 92 had at least 10,000 followers and December 2026 posts mentioning 2027 or predictions, and I reviewed 46 in detail. After review, 24 qualified. Of those, 17 were founders, CEOs or other C-level leaders, and I initially kept the 10 with the most followers on X, with one person per company. My original searches missed Chamath Palihapitiya. I added him later as a qualifying founder, bringing the totals to 25 qualifying leaders and 18 founders, CEOs or C-level leaders. From those 18, I kept the 11 most-followed, with one person per company. Companies under the same owner counted as one company. I changed my own rule during the work by narrowing it to founders and C-level leaders. If you change your rule, say so and explain why.

Copy `template-leaders.csv` to `my-leaders.csv`. List each person once and use the same handle throughout, such as `@levie`.

## 2. Find their prediction posts

Search X for each leader. Replace `levie` with their handle, without the @ sign.

```text
from:levie 2027 OR "next year" predict
```

To make the search unambiguous, put all the alternative words inside parentheses and add a date range:

```text
from:levie (2027 OR "next year" OR predict OR predictions) since:2026-12-01 until:2027-01-01
```

To search several leaders at once:

```text
(from:levie OR from:hwchase17 OR from:ylecun) (2027 OR "next year") since:2026-12-01 until:2027-01-01
```

Write OR in capital letters. `since:` gives the starting date. Set `until:` to the day after your last day. Check the dates of posts near both boundaries, because X search dates are based on UTC and may differ from your local time. Open the Latest tab as well as Top.

Also open each leader's profile and look at their posts, replies, threads and longer articles from the same period. A search can miss predictions, especially when a post links to a longer article. If you include blogs, newsletters, podcasts or videos, use the same kinds of sources for everyone.

Keep explicit statements about what the person expects to happen during the period you chose. Keep predictions that state a likelihood, such as "I think", and mark them as hedged. In my analysis I left out jokes, advice on its own, product launch teasers and posts with no 2027 prediction.

Record who you searched and who had no qualifying prediction. If you decided in step 1 to include only people who made a prediction, remove the others from your leaders file. If you keep them, say so, because they remain part of the total.

## 3. Record each prediction

Copy `template-predictions.csv` to `my-predictions.csv`. Use one row per prediction, so a post with five predictions becomes five rows. Give each row its own `prediction_id`, such as P01 and P02.

Copy the exact words into `exact_quote`. Keep words like "maybe" and "I think". Put the direct link to the original post in `post_url`. If the quote comes from a longer article linked by the post, put that article's link in `linked_article_url` too. Open every link once more at the end and compare the quotes with the original.

### Leaders columns

| Column | What to enter |
|---|---|
| `name` | Required. The person's name. |
| `handle` | Required. The person's handle, such as `@levie`. Use the same handle in both files. |
| `role`, `company`, `role_category` | Optional. Their role, their organization and the kind of organization. |
| `role_title`, `role_source`, `c_level_or_founder` | Optional. The role you checked, where you checked it, and whether the person is a founder or C-level leader. |
| `post_url`, `post_date_utc` | Optional. One post from this person and its UTC date. Each prediction row has its own post link. |
| `predictions_coded` | Optional. The number of prediction rows for this person. |
| `rank_by_followers`, `followers`, `followers_at_collection` | Optional. Used to select leaders in my analysis. The original data keeps the number checked on Dec 31, 2026 separately from the number recorded during collection. |

### Predictions columns

| Column | What to enter |
|---|---|
| `prediction_id` | A unique ID for each prediction. Required if you compare a second coding with the script. Use P01, P02 and so on. |
| `handle` | Required. The author's handle, matching the leaders file. |
| `name` | Optional for the script. The author's name. |
| `exact_quote` | Required. The author's exact words. |
| `post_url` | Required. The direct link to the original post. |
| `theme` | Required for counting. Leave it empty while collecting, then fill it in during step 4. |
| `theme_id` | Optional. The short ID from [themes.md](themes.md). |
| `paraphrase` | Optional. A short summary in your own words. |
| `linked_article_url` | Optional. The linked article, if the prediction is in one. |
| `post_date_utc` | Optional. The date in UTC, as YYYY-MM-DD. |
| `hedged`, `hedge_note` | Optional. Write `yes` or `no`, and note the words that show uncertainty. |
| `label_evals_or_verification`, `label_model_change_or_swap`, `label_agent_governance`, `label_harness_change`, `label_spend_caps` | Optional extra labels I used for specific engineering topics. Write `yes` to track one, or leave these columns empty. |

If you write CSV by hand, put double quotes around any cell that contains a comma, a line break or double quotes, and type each double quote inside the cell twice. A spreadsheet does this for you when you download the file as CSV.

## 4. Code each prediction into themes

Coding means assigning a theme to each prediction. Use [themes.md](themes.md), which lists each theme with its definition, and add new themes if your predictions need them.

Check your coding with a second pass. Ask another person, or a fresh AI assistant conversation, to code the same quotes without seeing your choices. Give them only `prediction_id`, `exact_quote` and the theme list. If you do the second pass yourself, wait a while and hide your first choices. Ask the second coder to assign one theme to each quote from [themes.md](themes.md) and return the prediction ID with its theme.

When both codings are finished, compare them row by row. Agreement is the number of rows with the same theme divided by the number of rows coded. In my analysis, a separate AI model re-coded the original 34 predictions blind and matched the first pass on 31 of 34. I reviewed each of the three differences. Chamath's prediction was added after that check and coded by the same method. Harrison Chase's Dec 31 quote was added after that check and coded by the same method. Write down which theme you kept for each difference and why. Report the agreement before you resolve differences, since resolving them changes the result.

## 5. Count leaders per theme

Count each leader only once per theme. If one leader made four predictions about security, that leader adds one to the security count. Write each result as N of M leaders. N is the number of different leaders who mentioned the theme, and M is the number of leaders in your final list.

In my data, 4 of 11 leaders mentioned physical AI, 4 of 11 mentioned agent security, and 4 of 11 mentioned AI regulation or governance. Also list the themes that only one leader mentioned and the themes that no leader mentioned.

Then check whether one leader drives a theme. List the number of themes each leader mentioned, starting with the person who wrote the longest list. Remove that person and count again with one fewer leader in the total. Repeat with other people if one theme seems to depend on them. Without Mustafa Suleyman's long list, 8 themes in my data still had at least 2 of the remaining 10 leaders.

## 6. Make the chart

### With Google Sheets

1. Create a Google Sheets spreadsheet. Choose File, then Import, upload your predictions CSV and choose to insert it as a new sheet. Name that sheet `Predictions`. Import your leaders CSV as another new sheet and name it `Leaders`. The formulas below assume you kept the original columns in place.
2. Add a third sheet named `Counts`. In A1 write `Theme`, in B1 write `Leader count`, and in C1 write `N of M`.
3. In A2, paste this formula to list every theme used in your predictions:
   `=SORT(UNIQUE(FILTER(Predictions!E2:E, Predictions!E2:E<>"")))`
4. In B2, paste this formula and copy it down for every theme:
   `=IF(A2="", "", IFERROR(COUNTUNIQUE(FILTER(Predictions!B2:B, Predictions!E2:E=A2)), 0))`
   This counts different handles, so repeated predictions by the same leader count once. Spell each handle and theme the same way every time.
5. In C2, paste this formula and copy it down:
   `=IF(A2="", "", B2&" of "&COUNTA(Leaders!C2:C))`
6. In D2, paste this formula and copy it down to make chart labels that include the counts:
   `=IF(A2="", "", A2&" ("&C2&")")`
7. Add a sheet named `Chart data`. In A1, paste this formula:
   `=QUERY(Counts!A1:D, "select D, B where A is not null order by B desc", 1)`
8. Select columns A and B of the `Chart data` sheet. Choose Insert, then Chart, and select a bar chart. Bar charts draw the bars horizontally, which leaves room for long theme names. If the chart shows the counts as labels and the themes as bars, open Setup and check that the horizontal axis contains the theme labels.
9. Use the chart's menu to download it as a PNG image.

To check the effect of one leader, make copies of both data sheets, remove that leader's rows, and run the same formulas on the copies.

### With the script

Download this repository from GitHub with Code, then Download ZIP, and unzip it. You need Python 3.10 or newer and Pillow 10.1 or newer. No profile photos are needed. On Windows, you may need to type `python` instead of `python3`.

Open a terminal in the downloaded folder and install the requirement:

```bash
python3 -m pip install -r requirements.txt
```

Put `my-predictions.csv` and `my-leaders.csv` in that folder and run:

```bash
python3 build_chart.py my-predictions.csv my-leaders.csv -o my-chart.png --counts my-counts.csv --title "What these leaders predicted for 2027"
```

The chart includes every theme in your predictions. The counts file also includes every theme, even when you hide some themes from the chart. Add other options to the same command as needed:

- `--min-leaders 2` draws only themes mentioned by at least two leaders.
- `--include-default-themes` also shows themes from [themes.md](themes.md) that nobody mentioned, labeled 0 of M.
- `--exclude @levie` recounts without that leader. Use a different output file name so you keep the first chart.
- `--second my-second-coding.csv` compares a blind second coding. That CSV needs two columns, `prediction_id` and `theme`, with one row for every prediction.
- `--custom-themes` turns off the warning about theme names that are not in [themes.md](themes.md).

To try the script on the published data:

```bash
python3 build_chart.py predictions-public.csv leaders-public.csv -o published-chart.png --min-leaders 2
```

## 7. Write your thesis

Your thesis is the main point you want readers to take from your analysis. Write it after you have checked the counts.

1. Say which themes the most leaders mentioned, with the counts. Two leaders mentioning the same theme may disagree about what will happen, so read their quotes before saying they agree. Don't overstate small differences between counts.
2. Say which topics few or no leaders mentioned. A missing topic doesn't mean someone ignores it. They may have written about it elsewhere or at another time. Describe only what is missing from the posts you collected.
3. Add your own take and back it with a primary source, such as the original post, a paper, an engineering blog or a company's documentation. Link to the source itself.
4. State how you picked the leaders, which sources and dates you covered, and how often the second coding matched. This is a count of the posts you collected.

Before you share your chart or analysis, open every link and verify every quote and link yourself, including anything an AI assistant gave you.
