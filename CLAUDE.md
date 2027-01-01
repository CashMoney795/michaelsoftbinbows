# Skylobby: notes for Claude

A Frutiger Aero browser arcade for high schoolers: a social hub (plaza, shop, buddies, chat) with eight games and eight computer rivals. See README.md for setup and hosting.

## How updates ship
- Never push straight to `main`: Railway puts `main` live. Work on a branch, run `npm test`, open a pull request, and explain the change in plain words.
- The owner asked Claude to merge finished updates (28 December 2026). Merge only updates the owner asked for, only when the `test` check has passed on the latest commit and the live `/healthz` says `permanent`. Afterwards check that the live site came back up, and tell the owner what changed.
- Ask the owner before merging anything that deletes or resets player data, or loosens sign-in, the age check, the chat filter or reports.
- Add or update a test in `test/` when server behavior changes.

## Rules to keep
- No new dependencies unless there is no sensible way around it. Plain scripts, no build step.
- The server decides Dew, prices, rewards and match results. Never trust a number from the browser.
- Player data in `/data/skylobby.db` is live. Database changes must keep old rows working (add columns with defaults, never drop or rename), and `CATALOG.fresh()` must supply defaults for new state fields.
- Keep item ids in `public/catalog.js` forever once released; people own them.
- Players are teenagers: keep the age check, chat filter, reports, and no private messages. Games never cost Dew to play.
- Other players' names and messages are untrusted: escape them or use textContent.
- No secrets in the repository. They live in Railway's Variables.

- `/healthz` reports `storage`: it must say `permanent` on the live site. If it says `temporary`, accounts are lost at every restart, so fix that before merging anything.
- Old saves go through `CATALOG.upgrade()`. A new equip slot needs a free default in `ON0` and an entry in `SLOTS`.
- Daily goals and stamps never punish a missed day. Keep it that way.
- Anything a spectator can see must not help a player (`view()` in `server/live.js`).

## Developer tools
- `server/dev.js` (admin only, `/api/dev/*`) and `public/dev.js` (downloaded only by the admin). Hiding a button is never the protection: the server checks the role.
- A new game should offer cheats with `api.tools?.({'Button name':fn})`, and a brain in `testbot()` in `server/live.js` if it has live play.
- Cheated wins must not touch the faction war, puzzle boards or the match history.
- Site settings (Dew multiplier, daily cap, starting Dew, invite code) live in the `cfg` setting. Read them with `dev.cfg()`.

- The admin has two saves. Dev mode (`users.dev=1`) is a sandbox: cheats work, and it never reaches a leaderboard, the faction war, puzzle boards or match history. Player mode is the real save with no cheats. The other save waits in `users.alt`.
- No bots in the lobby, chat or leaderboard, ever. Computer rivals exist only inside single player games.

## Look
**One calm scene, one accent colour, one hero on every screen.** Simple to look at, detailed up close. The owner asked for this after an earlier version was too busy, so check new work against it: empty middle, detail low and to the sides, no boxes inside boxes, colour only on the thing you most likely want.
- Everything is a 3D render, except Spellbrawl's flat ink scene, which is SVG in `stage.js`. The Blender scripts are in `tools/art/` (`pip install bpy pillow`, Python 3.13) and the results in `public/art/`: `b` buddy parts and characters, `c` chess pieces, `e` game backdrops, `k` Plinkadilly, `m` Blob Mob, `o` the game orbs, `p` pedestals, `r` Reel Cousins, `s` lobby themes (plus `-s` thumbnails), `u` icons, `w` stage scenery and the deck. `-a` is the animated version of a picture.
- **Orbs**: every game is a small moving world in a glass orb (`orbs.py`). `o/<id>` is the big one, `-s` the lobby size, `-0` a still for slow computers and reduced motion.
- **Backdrops** (`calmw.py`): one hue each, open centre. Reel Cousins is Frutiger Aero underwater, Spellbrawl is Frutiger Metro ink on white, Ballpark is DORFic white and orange, Plinkadilly is Aero sunshine, Deep Cuts is Dark Aero, Blob Mob is candy gel, Bluffoon is a velvet theatre, Check, Please is Technozen.
- **Colours**: each game sets only `--ac`, `--ac2` and `--on` in `calm.css` under `[data-g=...]`. The main button always uses the accent.
- **Type**: Hind everywhere, in three weights. No other typefaces.
- **Layout**: a side rail (bottom bar on phones), the lobby with everyone on the deck and the orbs on the glass curve, one full page per game (`VIEWS.game`), and the same frame around every game: back, name, chat on the left, your status on the right, you and your rival either side.
- **Nobody has a face.** Not buddies, rivals, suns, blobs or chess pieces. Mood is shown by how they stand and move. The `face` slot is eyewear; its item ids are old and must stay.
- Buddies: `b/t-<finish>` is the body, `b/o-<finish>` the head, `b/t-<finish>-yay` arms up. They share one frame (viewBox -10 -30 120 140) with cut-outs, so layers line up. Wings, cape and jetpack sit behind. `buddy(p, mood, 'class="bod"')` gives the big moving version; without `bod` it uses stills. Animated pieces are listed in `MOVING` in `catalog.js`.
- Cosmetics: rank comes from the price (`CATALOG.rank`). `SETS` are outfits; owning all of one earns its title. Nothing is ever limited in time or random: a price is always shown before buying.
- CSS order: `style.css` (base), `look.css` (game parts), `aero.css` (buddy motion, shop structure), `calm.css` (layout, colours and the current look; put new rules here).
- `stage.js` holds each game's one or two moving things (`SETS`) and `Stage.fly`, `Stage.hit`, `Stage.shake`, which games reach as `api.stage`.
- If a picture changes but keeps its name, raise `V` in `buddy.js` and the `?3` in `index.html` and the CSS, because pictures are cached for a week.
- `air.js` draws a few drifting things on one canvas at half speed. Never put a CSS filter on a canvas that redraws. Scenery only animates `transform` and `opacity`. Respect reduced motion, and the `lite` class the page adds on slow computers.
- Check at 1360px, 700px and 375px wide.

## The rivals
Eight characters in `public/cast.js`, each with a skill from 0 to 1 and their own lines. `C.RIVALS` in `catalog.js` must list the same ids. A mode with `rival:true` opens character select, `api.bot()` returns whoever was picked, and `api.quip('good' | 'bad' | 'up')` or `api.quip('any sentence')` makes them talk. Use their skill to set how well they play.
Chess coaches are in `coach.js`: an engine finds the facts, that file words them. Chess puzzles in `mates.js` come from `tools/mates.js`, and a test proves each one has a single answer.

## Depth: long modes and records
Every game has a main long mode, a couple of quick ones, and (for five of them) live play. Design rule: each decision should trade one good thing for another, threats are shown before they happen, and nothing is explained that can be learned by doing.
- `C.RUNS` in `catalog.js` lists the long modes with their pay and shortest winning time. A mode with `run:true` can be left and resumed: the page keeps it with `api.keep(data)` / `api.kept()`, and the server remembers how long was already played (`state.runs`).
- `api.rec('key', n)` saves a personal best (`state.prog['game.key']`, only ever goes up, never pays Dew). `best:S=>'...'` on a mode shows it on the game's page. `api.finish({next:{ch,label},again})` sets the buttons at the end.
- Rules that need balancing live apart from the drawing so Node can run them: `bluff-data.js`, `plink-levels.js`, `spell-run.js` (class Fight), `chess-walk.js` (`fen`), `blob-school.js` (made by `tools/blob-school.js`). When changing numbers, simulate a few hundred runs first.
- Bluffoon: guests act left to right; scoring returns a list of steps that the page plays back. Critics never make a hand unplayable, they make it score nothing.
- `blob.js`: `plain` turns off sugar rush, used in live matches so both sides follow the same rules.
- Extra modes for Spellbrawl, Ballpark, Deep Cuts and chess are separate files that add themselves to the game (`spell-run.js`, `ballpark-table.js`, `deep-trip.js`, `deep-urchin.js`, `chess-walk.js`).

## Deep Cuts
Modelled on Krillion's rules, with our own names, prompts and lists. Never copy another game's answer sheets, characters or art.
- The answers stay on the server. `server/deep.js` holds the lists, matching, tiers and how dives are dealt; `server/dives.js` opens dives, checks answers and runs the daily. `server/deep-db.json` is made by `tools/deep/build.py` and then `tools/deep/finish.js`; run both, in that order, and see `tools/deep/SOURCES.md`.
- Two kinds of list. Ranked by hand (`lists.txt`, `lists2.txt`, `lists3.txt`, points written down), and big ones from open data (`big.py`, `more.py`), which are only an order, best known first: the points come from the place in that order. `known.txt`, `tops.txt` and the names inside `big.py` put the famous answers in front; edit those when a famous answer pays too much.
- Lists are unpacked when opened and dropped again (`CAP`), which keeps memory near 200 MB. Do not loop over every list at startup.
- Tiers: Surface 10, Decoy 15, Shallow 30, Uncommon 60, Deep cut 85, The pearl 100. One point is 10 m. Every prompt has exactly one pearl; a test checks it.
- The daily dive is timed and marked on the server, one try, and leaving does not stop the clock. Today's prompts are refused everywhere else until you have finished.
- Prompt ids (`animal`, `animal.bb`, `w-b-q`, `movie1990`) and `EPOCH` must not change. `server/deep-frozen.json` writes down every daily dive for more than a year ahead and every theme chapter, so new lists never change a dive somebody has played. `finish.js` only adds to it. To let new lists into coming dailies, pass the first day number it may deal again, never today or earlier. At most 48 chapters to a theme, because progress is one bit each.
- Daily answers are saved by name, not by place on the list.
- Answers nobody has listed are counted in the `misses` table with no names, and shown to the admin under Dev, Status.
- Pass the urchin: rules in `public/deep-pass.js`, run by the server for rooms and by the page against rivals. When it pops is never sent to anyone.

## Adding a game
Create `public/<game>.js` that calls `Sky.register({id,name,blurb,about,modes,start})`, add its script tag to `public/index.html`, add its reward cap to `GAMES` in `server/index.js`, and render an orb (`o/<id>`) and a backdrop (`e/<id>`), with its three colours in `calm.css`. For live play, add a Match class in `server/live.js` and a `live()` function on the client.
