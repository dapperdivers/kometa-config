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

### Weekly theme days (sub-genres, Movies)

Each file in `custom/movie_subgenre/` pins all of its collections one day a week.

| Day       | File(s)                              | Rows |
| --------- | ------------------------------------ | ---- |
| Monday    | action_adventure                     | 16   |
| Tuesday   | comedy_satire, crime_thriller        | 23   |
| Wednesday | fantasy_supernatural, horror_occult  | 20   |
| Thursday  | historical_period, sci_fi_futuristic | 23   |
| Friday    | exploitation_niche, romance_drama    | 10   |
| Saturday  | experimental_artistic                | 17   |
| Sunday    | none                                 | 0    |

### Monthly people rotation (Movies)

| Months              | Rows               |
| ------------------- | ------------------ |
| January, May, Sept  | Actors (about 17)  |
| February, June, Oct | Directors (15)     |
| March, July, Nov    | Producers (20)     |
| April, August, Dec  | Writers (about 18) |

### Awards seasons

| Window        | Rows                          | Library   |
| ------------- | ----------------------------- | --------- |
| 11/01 – 12/31 | People's Choice               | Movies/TV |
| 12/01 – 01/31 | Golden Globes                 | Movies/TV |
| 01/01 – 02/15 | Critics Choice                | Movies/TV |
| 01/01 – 02/28 | BAFTA                         | Movies    |
| 01/15 – 02/15 | SAG, Sundance                 | Movies    |
| 02/01 – 04/15 | Oscars (highest priority row) | Movies    |
| 02/15 – 03/31 | Independent Spirit            | Movies    |
| 05/01 – 06/15 | Cannes                        | Movies    |
| 08/01 – 10/15 | Emmys                         | TV        |
| 09/01 – 10/15 | Toronto (TIFF)                | Movies    |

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

### Stage 2: existing sub-genres as event rows

No new collections. Each listed collection gets a date window in addition to its weekly theme day, for example `visible_home: weekly(wednesday), range(10/01-10/10)`. A sub-genre file runs 3 days a week, so a row can stay up to 4 days past its window.

| Window        | Event                          | Rows (existing sub-genre collections)       |
| ------------- | ------------------------------ | ------------------------------------------- |
| 02/01 – 02/14 | Valentine's Day                | Romantic Comedy, Romantic Drama, Heartbreak |
| 03/28 – 04/02 | April Fools                    | Parody, Mockumentary, Satire                |
| 04/24 – 04/27 | Alien Day (04/26)              | Alien                                       |
| 05/20 – 05/31 | Memorial Day                   | Military, World War, Naval                  |
| 06/01 – 06/30 | Pride Month                    | LGBTQ+                                      |
| 06/08 – 06/15 | Jurassic June                  | Dinosaurs, Prehistoric                      |
| 07/16 – 07/24 | Moon landing (07/20)           | Space, Space Opera                          |
| 08/15 – 09/05 | Back to school                 | Coming of Age                               |
| 09/15 – 09/21 | Talk Like a Pirate Day (09/19) | Swashbuckler, Treasure Hunt                 |
| 10/01 – 10/10 | Halloween: classic monsters    | Monster, Vampire, Werewolf, Gothic          |
| 10/11 – 10/20 | Halloween: hauntings           | Ghost, Paranormal, Found Footage            |
| 10/21 – 10/26 | Halloween: the occult          | Demonic, Occult, Wizardry & Witchcraft      |
| 10/27 – 10/31 | Halloween week                 | Slasher, Zombie, Splatter                   |
| 11/05 – 11/11 | Veterans Day                   | Military, World War                         |
| 11/12 – 11/30 | Noirvember                     | Detective, Whodunit, Gangster, Heist        |
| 12/26 – 12/31 | New Year's Eve                 | Time Travel                                 |

### Stage 3: event rows that need a new window or a new collection

| Window                             | Event                     | Row                                                             | Needs                                     |
| ---------------------------------- | ------------------------- | --------------------------------------------------------------- | ----------------------------------------- |
| 05/01 – 05/06                      | May the 4th               | Star Wars Universe (exists)                                     | a window on the `universe` default        |
| 03/23 – 03/27                      | Tolkien Reading Day       | Middle Earth (exists)                                           | a window on the `universe` default        |
| 07/28 – 08/02                      | Harry Potter's birthday   | Wizarding World (exists)                                        | a window on the `universe` default        |
| 10/01 – 10/07                      | James Bond Day (10/05)    | James Bond (exists)                                             | a window on the `franchise` default       |
| 12/15 – 12/26                      | "It IS a Christmas movie" | Die Hard (exists) and a new action-Christmas collection         | a new collection                          |
| late July (dates change each year) | Shark Week                | new Shark collection (IMDb keyword `shark`)                     | a new collection; update the dates yearly |
| the week of the Super Bowl         | Super Bowl                | new Sports collection; 2027: 02/08 – 02/14, 2028: 02/07 – 02/13 | a new collection; update the dates yearly |
| Friday the 13th                    | Friday the 13th           | Slasher; 2027: 08/13, 2028: 10/13                               | update the dates yearly                   |
| the 1st of each month              | Anniversaries             | "Released 25 years ago this month"                              | a new collection built from release dates |

### Stage 4: audience and a row budget

- **Owner only:** Top 10 Pirated Movies of the Week, IMDb Lowest Rated, the Exploitation/Grindhouse day.
- **Shared only:** none yet. Candidate: Common Sense Selection.
- **Budget:** today a normal day pins about 20 chart rows, a theme day's 10–23 rows, about 17 people rows and any award rows, so 50–80 rows. Proposed cap: 25–30. The simplest cuts are to pin 5 sub-genre rows per theme day and 6 people per month.
