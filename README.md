# nucleus-match-list

One file, `matches.json`, is the list of major matches that the Nucleus app's **Find Major Matches** screen shows. The app downloads it from GitHub Pages (`https://12kelleyd.github.io/nucleus-match-list/matches.json`), at most every 6 hours, and sends nothing about the person. This repo is **public**: put only public match facts in it.

## For Claude (Desktop or Code): how to update the list

1. Pull the latest: `git pull`. Edit only `matches.json`.
2. Follow the routine in "Finding matches" below. Add or correct matches.
3. Run `python3 validate.py`. Fix anything it reports.
4. Commit with a clear message (for example `Add 2027 Michigan Sectional`) and push to `main`. GitHub Pages republishes in about a minute; check that the address above shows your change.
5. Tell Drew what changed, what is confirmed and what is an estimate.

### Rules (the app depends on these)

- **Never guess a date and present it as fact.** If a match's 2027 dates are not posted, leave out `start` and `end`, put last year's line in `hint` (`"2026: Sep 18, Dorr, MI"`) and set `"note": "Dates unconfirmed"`. The app shows "2027 dates not set" with that line. If you estimate dates, still say so in `note`.
- `name` is required and must be unique. Everything else is optional.
- Dates are `yyyy-mm-dd`. `end` is on or after `start`. A one-day match has the same `start` and `end`.
- `sport` is `USPSA` or `PCSL` (USPSA when left out). Other sports are shown as "coming soon" in the app and are not read yet.
- `section`: National, Area, Sectional, State, Level III, Level II, Major.
- `club`, `loc` (town and state), `url` (the match's page; must start with http:// or https://), `note` (short), `hint` (see above), `al` (nicknames people search by, lower case, for example `["cardinal", "area5"]`).
- Keep the top-level `updated` (today's date) and `source` (where the dates came from) current.
- Do not add built-in or sample matches, buy or shop links, or anything about people.

### Format

```json
{
  "updated": "2026-12-07",
  "live": true,
  "source": "where the dates came from",
  "matches": [
    {
      "name": "Cardinal Cup",
      "start": "2027-08-03",
      "end": "2027-08-08",
      "club": "Cardinal Practical Shooters",
      "loc": "Marengo, Ohio",
      "section": "Level III",
      "sport": "USPSA",
      "note": "USPSA lists Aug 3-8; PractiScore lists Aug 3-7",
      "url": "https://practiscore.com/2027-cardinal-cup",
      "al": ["cardinal", "cup"]
    },
    {
      "name": "Michigan Sectional",
      "hint": "2026: Sep 18, Dorr, MI",
      "section": "Sectional",
      "sport": "USPSA",
      "note": "Dates unconfirmed",
      "al": ["mi sectional"]
    }
  ]
}
```

## Finding matches (monthly routine)

uspsa.org blocks automatic readers (HTTP 403), so use a normal browser, or web search and its result snippets.

1. **USPSA Area page**, for example https://uspsa.org/area5 (Area 5 is Illinois, Indiana, Kentucky, Michigan, Ohio, West Virginia and Wisconsin; areas 1 to 8 use `uspsa.org/area1` to `area8`): upcoming majors by start date, with town and host club.
2. **USPSA major matches list**, https://uspsa.org/matches/major: every approved Level II and III match, by start date only, usually 6 to 9 months out.
3. **Nationals announcement**, https://uspsa.org/announcement/1051, and https://www.uspsanationals.com/ for later registration details.
4. **Longer USPSA listing** (`uspsa.org/matches/get_match_list_for_fs`): start and end dates, address and the PractiScore link. It opens in a normal browser and often appears in web-search snippets.
5. **PractiScore** match search (Type = USPSA): the match's own posted window and its registration page. When a match's page exists, follow it for an alert.
6. **PCSL majors**: https://majors.pcsleague.com
7. Searches that work: `2027 USPSA Area 5 Championship`, `2027 Cardinal Cup USPSA Marengo`, `[year] [match name] practiscore register`.
8. When a match is not posted yet, use last year's listing as the `hint` and mark `"Dates unconfirmed"`. Replace it when the real listing appears.
9. Fees, round counts and registration-open dates are rarely on these lists; the app gets them from the person's own PractiScore paste. Do not add them here.
10. Cross-check the dates between USPSA and PractiScore. If they differ by a staff day (USPSA Aug 3-8 against PractiScore Aug 3-7), use the longer window and say so in `note`.

## Checks

`python3 validate.py` reads `matches.json` the way the app does: it fails on bad JSON, a missing or repeated name, a date that is not `yyyy-mm-dd`, an `end` before `start`, a link that is not http(s), or a sport other than USPSA or PCSL.
