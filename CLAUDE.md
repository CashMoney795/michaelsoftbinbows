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
Everything you see is a 3D render, not drawn shapes. The Blender scripts are in `tools/art/` (`pip install bpy pillow`, Python 3.13) and the results live in `public/art/`:
`b` buddy parts and characters, `c` chess pieces, `d` game worlds, `i` islands on the game menus, `k` Plinkadilly, `m` Blob Mob, `p` pedestals, `r` Reel Cousins, `s` lobby themes (plus `-s` thumbnails), `u` icons, `w` stage scenery and the lobby deck. A name ending `-a` is the animated version of the same picture.
- **Nobody has a face.** Not buddies, rivals, suns, blobs or chess pieces. Mood is shown by how they stand and move. The `face` slot is eyewear; its item ids are old and must stay.
- Buddies: `b/t-<finish>` is the body, `b/o-<finish>` the head, `b/t-<finish>-yay` arms up. They share one frame (viewBox -10 -30 120 140) with cut-outs, so layers line up. Eyewear and hats move with the head. Wings, cape and jetpack sit behind.
- `buddy(p, mood, 'class="bod"')` gives the big moving version. Without `bod` (chat, small lists) it uses stills. Animated pieces are listed in `MOVING` in `catalog.js`.
- Cosmetics: rank comes from the price (`CATALOG.rank`). `SETS` are outfits; owning all of one earns its title. Nothing is ever limited in time or random: a price is always shown before buying.
- CSS order: `style.css` (base), `look.css` (materials per game), `aero.css` (layout and the current look). Leaf corners (`--leaf`) are the signature shape: two soft corners, two crisp ones. Type is Hind, plus one display face per game (`--gf`).
- Playing hides the dock and folds chat behind a button. `stage.js` holds the moving scenery for each game (`SETS`) and `Stage.fly`, `Stage.hit`, `Stage.shake`, which games reach as `api.stage`. You stand on the left, your rival or helper on the right; both hide below 1081px.
- Render something new in the same materials instead of drawing it by hand. If a picture changes but keeps its name, raise `V` in `buddy.js` and the `?2` in `index.html` and `look.css`, because pictures are cached for a week.
- `air.js` draws the drifting things on one canvas at half speed. Never put a CSS filter on a canvas that redraws. Scenery only animates `transform` and `opacity`. Respect reduced motion, and the `lite` class the page adds on slow computers.
- Check at 1360px, 700px and 375px wide.

## The rivals
Eight characters in `public/cast.js`, each with a skill from 0 to 1 and their own lines. `C.RIVALS` in `catalog.js` must list the same ids. A mode with `rival:true` opens character select, `api.bot()` returns whoever was picked, and `api.quip('good' | 'bad' | 'up')` or `api.quip('any sentence')` makes them talk. Use their skill to set how well they play.
Chess coaches are in `coach.js`: an engine finds the facts, that file words them. Chess puzzles in `mates.js` come from `tools/mates.js`, and a test proves each one has a single answer.

## Adding a game
Create `public/<game>.js` that calls `Sky.register({id,name,blurb,about,modes,start})`, add its script tag to `public/index.html`, add its reward cap to `GAMES` in `server/index.js`, and render an island (`i/<id>`) and a world (`d/<id>`). For live play, add a Match class in `server/live.js` and a `live()` function on the client.
