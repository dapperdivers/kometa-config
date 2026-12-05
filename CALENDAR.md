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

### Sub-genres (not on the home screen today)

The files in `custom/movie_subgenre/` do not build collections. They add a genre tag to each matching film (`item_genre`, `build_collection: false`), and the `genre` default then builds a collection per tag, named `<Sub-genre> Movies` (for example `Vampire Movies`, `Heist Movies`; 142 in all).

Each sub-genre file also sets `visible_home: weekly(<day>)`, which was meant to give every weekday a theme. It has no effect, because those files create no collection to pin. The `genre` default sets no visibility, so no sub-genre row has ever been pinned.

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

### Stage 2: sub-genres as rows

Pin the `<Sub-genre> Movies` collections that the `genre` default already builds. The names below are the sub-genres; the row is `<name> Movies`. Two parts:

- **Theme days:** make the weekday rotation real (Monday action, Tuesday comedy and crime, Wednesday fantasy and horror, Thursday history and sci-fi, Friday romance and exploitation, Saturday experimental), by moving the visibility from the sub-genre files to the `genre` default.
- **Event windows:** the table below, on top of the theme days.

To check first: how the `genre` default takes per-collection visibility (`visible_home_<key>` template variables).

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

### Stage 4: order and feel

The goal is a Netflix-style scroll for people who don't know what to watch: the favourites at the top, then plenty of rows to browse. Many rows are fine.

- **Top rows, fixed:** Top 10 Pirated Movies of the Week first, then the trending and popular charts. Set with `hub_priority` (lower is higher). Today the order is the config order (`auto_sort_hubs: configured`), which puts award rows first and the pirated chart about 16th.
- **The event of the moment** (Christmas, Halloween wave, Oscars) right after the top rows, also by `hub_priority`.
- **Everything else shuffled:** `auto_sort_hubs: random` reorders the remaining rows on every run, so the scroll looks different each day.
- **Plex's own rows** (Recently Released, Recently Added) are placed in Plex under Manage Recommendations, not by Kometa. Check where they sit against the collection rows.
- **Owner only:** candidates are IMDb Lowest Rated and the exploitation rows.
