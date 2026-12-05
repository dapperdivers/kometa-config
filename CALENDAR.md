# Home-screen calendar

Which collection rows Plex pins to the home screen, and when. Kometa sets this with `visible_home` (the owner's home) and `visible_shared` (every other user's home). This file is the plan; `config.yml` and `custom/` are what actually runs. Change both together.

Tracking issue: #38.

## Rules

- **Plex has two audiences, not many.** A row is pinned for the owner, for all shared users, or both. Rows can't differ per person.
- **Kometa only changes a pin when it runs that collection.** A file must keep running after its window closes, or the row stays pinned. Windowed files run 3 days past their window (#37). Sub-genre files run the day before, the day of and the day after their theme day.
- **`--ignore-schedules` pins everything.** It makes every visibility window true. After such a run, unpin out-of-window rows by hand (see the PR description of #37).
- **Dates are `MM/DD`** and inclusive. A window that ends on a date is unpinned by the next nightly run (1 AM Eastern).

## In the config today

### Always on

| Rows                                                                                               | Library   | Audience         |
| -------------------------------------------------------------------------------------------------- | --------- | ---------------- |
| IMDb Popular, IMDb Top 250, IMDb Lowest Rated                                                      | Movies/TV | owner and shared |
| TMDb Popular, TMDb Top Rated, TMDb Trending                                                        | Movies/TV | owner and shared |
| Top 10 Pirated Movies of the Week, StevenLu's Popular, Common Sense Selection, Metacritic Must See | Movies/TV | owner and shared |

### Theme rows (random rotation)

The files in `custom/movie_subgenre/` do not build collections. They add a genre tag to each matching film, and the `genre` default builds a collection per genre, named `<Genre> Movies` or `<Genre> Shows` (for example `Vampire Movies`, `Heist Movies`).

Each of those rows is pinned for two-week runs at random points in the year:

| Library  | Rows at a time | Pool | Runs per row a year |
| -------- | -------------- | ---- | ------------------- |
| Movies   | 20             | 125  | 3–5                 |
| TV Shows | 5              | 18   | 7–8                 |

The slots change on different days, so one or two rows swap per day. `tools/home_rotation.py` draws the dates and writes them into `config.yml`. For a new pattern, change `SEED` in the script and run it. To add or drop a row, edit the genre list in the script and run it.

### Monthly people rotation (Movies)

| Months              | Rows               |
| ------------------- | ------------------ |
| January, May, Sept  | Actors (about 17)  |
| February, June, Oct | Directors (15)     |
| March, July, Nov    | Producers (20)     |
| April, August, Dec  | Writers (about 18) |

### Awards seasons

The ceremonies in season sit together under the fixed top rows and the holiday of the moment, in this order: nominees rows, Oscars and Emmys, Golden Globes, BAFTA / SAG / Cannes, Critics Choice / Toronto, Spirit / Sundance, People's Choice.

Winners rows (Best Picture, Best Director and the last five years), from Kometa's award defaults:

| Window        | Rows               | Library   |
| ------------- | ------------------ | --------- |
| 11/01 – 12/31 | People's Choice    | Movies/TV |
| 12/01 – 01/31 | Golden Globes      | Movies/TV |
| 01/01 – 02/15 | Critics Choice     | Movies/TV |
| 01/01 – 02/28 | BAFTA              | Movies    |
| 01/15 – 02/15 | SAG, Sundance      | Movies    |
| 02/01 – 04/15 | Oscars             | Movies    |
| 02/15 – 03/31 | Independent Spirit | Movies    |
| 05/01 – 06/15 | Cannes             | Movies    |
| 08/01 – 10/15 | Emmys              | TV        |
| 09/01 – 10/15 | Toronto (TIFF)     | Movies    |

"This Year's Nominees" rows, from `custom/awards.yml`. Each shows the nominated titles that are in the library and exists only during its window. Until a ceremony's new nominations are published, its row shows the previous year's field.

| Window        | Row                                  | Library   |
| ------------- | ------------------------------------ | --------- |
| 12/05 – 01/31 | Golden Globes: This Year's Nominees  | Movies/TV |
| 12/10 – 02/15 | Critics Choice: This Year's Nominees | Movies/TV |
| 01/08 – 03/05 | SAG Awards: This Year's Nominees     | Movies/TV |
| 01/15 – 02/28 | BAFTA: This Year's Nominees          | Movies    |
| 01/20 – 04/15 | Oscars: This Year's Nominees         | Movies    |
| 07/15 – 10/15 | Emmys: This Year's Nominees          | TV        |

### Holidays and heritage months (Kometa `seasonal` default, Movies)

| Window        | Row                   |     | Window        | Row                    |
| ------------- | --------------------- | --- | ------------- | ---------------------- |
| all year      | New Year's Day        |     | 07/01 – 07/07 | Independence Day       |
| 02/01 – 02/14 | Valentine's Day       |     | 07/01 – 07/31 | Disability Pride Month |
| 02/01 – 02/28 | Black History Month   |     | 09/01 – 09/10 | Labor Day              |
| 03/01 – 03/17 | St. Patrick's Day     |     | 09/15 – 10/15 | Latinx Heritage Month  |
| 03/01 – 03/31 | Women's History Month |     | 10/15 – 10/31 | Halloween              |
| 03/15 – 04/15 | Easter                |     | 11/01 – 11/11 | Veterans Day           |
| 05/01 – 05/15 | Mother's Day          |     | 11/15 – 11/30 | Thanksgiving           |
| 05/01 – 05/31 | AAPI Heritage Month   |     | 12/01 – 12/25 | Christmas              |
| 05/15 – 05/31 | Memorial Day          |     | 06/01 – 06/30 | LGBTQ+ Pride Month     |
| 06/01 – 06/21 | Father's Day          |     |               |                        |

## Proposed (not in the config yet)

### Event rows (`custom/events.yml`, PR #42)

Each event is its own collection. It exists only during its window, sits right under the fixed top rows (the same slot as the holidays), and is deleted afterwards. Most are built from existing genre rows or collections, in a random order on every load. To add an event, copy a block in `custom/events.yml` and add a line here.

| Window        | Row                           | Built from                             |
| ------------- | ----------------------------- | -------------------------------------- |
| 03/23 – 03/27 | Tolkien Reading Day           | Middle Earth                           |
| 03/28 – 04/02 | April Fools                   | Parody, Mockumentary, Satire           |
| 04/24 – 04/27 | Alien Day                     | Alien                                  |
| 05/01 – 05/06 | May the 4th Be With You       | Star Wars Universe                     |
| 06/08 – 06/15 | Jurassic June                 | Dinosaurs, Prehistoric                 |
| 07/16 – 07/24 | One Giant Leap                | Space, Space Opera                     |
| 07/20 – 07/31 | Shark Week                    | IMDb keyword `shark`                   |
| 07/28 – 08/02 | Harry Potter's Birthday       | Wizarding World                        |
| 08/15 – 09/05 | Back to School                | Coming of Age                          |
| 09/15 – 09/21 | Talk Like a Pirate Day        | Swashbuckler, Treasure Hunt            |
| 10/01 – 10/07 | James Bond Day                | James Bond                             |
| 10/01 – 10/10 | Halloween: Classic Monsters   | Monster, Vampire, Werewolf, Gothic     |
| 10/11 – 10/20 | Halloween: Hauntings          | Ghost, Paranormal, Found Footage       |
| 10/21 – 10/26 | Halloween: The Occult         | Demonic, Occult, Wizardry & Witchcraft |
| 10/27 – 10/31 | Halloween: Slashers & Zombies | Slasher, Zombie, Splatter              |
| 11/12 – 11/30 | Noirvember                    | Detective, Whodunit, Gangster, Heist   |
| 12/15 – 12/26 | It IS a Christmas Movie       | 12 films by IMDb ID                    |
| 12/26 – 12/31 | New Year's Eve Countdown      | Time Travel                            |

### Still open

| Event                                      | Why it waits                                         |
| ------------------------------------------ | ---------------------------------------------------- |
| Friday the 13th (2027: 08/13, 2028: 10/13) | the date moves each year                             |
| Super Bowl week (2027: 02/08 – 02/14)      | the date moves, and there is no sports genre row yet |
| "Released 25 years ago this month"         | needs a collection built from release dates          |
| TV event rows                              | none drafted yet                                     |

### Stage 4: order and feel

The goal is a Netflix-style scroll for people who don't know what to watch: the favourites at the top, then plenty of rows to browse. Many rows are fine.

- **Top rows, fixed:** Top 10 Pirated Movies of the Week first, then the trending and popular charts. Set with `hub_priority` (lower is higher). Today the order is the config order (`auto_sort_hubs: configured`), which puts award rows first and the pirated chart about 16th.
- **The event of the moment** (Christmas, Halloween wave, Oscars) right after the top rows, also by `hub_priority`.
- **Everything else shuffled (live):** `auto_sort_hubs: random` reorders the remaining rows on every run, so the scroll looks different each day.
- **Plex's own rows** (Recently Released, Recently Added) are placed in Plex under Manage Recommendations, not by Kometa. Check where they sit against the collection rows.
- **Owner only:** candidates are IMDb Lowest Rated and the exploitation rows.
