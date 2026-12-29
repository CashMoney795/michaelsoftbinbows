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
`b` buddy parts and characters, `c` chess pieces, `d` game worlds, `i` lobby islands, `k` Plinkadilly, `m` Blob Mob, `p` pedestals, `r` Reel Cousins, `s` lobby themes (plus `-s` thumbnails for the shop), `u` icons and drifting things.
- Buddy parts share one camera and frame (viewBox -10 -30 120 140), with the body cut out behind them, so layers line up in any order. Faces stay as SVG so they can blink.
- Render something new in the same materials instead of drawing it by hand. If a picture changes but keeps its name, raise `V` in `buddy.js` and the `?1` in `index.html` and `look.css`, because pictures are cached for a week.
- Each game owns a flavour of the era: Reel Cousins is an aquarium lounge, Spellbrawl is a Frutiger Metro poster, Ballpark is DORFic white and orange, Plinkadilly is pure sunshine, Deep Cuts is Dark Aero, Blob Mob is candy plastic, Bluffoon is a velvet theatre, Check, Please is Technozen. Their materials and type are the `.g-*` rules in `public/look.css`, which loads after `style.css`.
- `air.js` draws the drifting things behind the page on one canvas at half speed. Never put a CSS filter on a canvas that redraws.
- Buddies animate only where they are large, never in chat. Respect reduced motion, and the `lite` class the page adds on slow computers.
- Check at 1360px, 700px and 375px wide.

## The rivals
Eight characters in `public/cast.js`, each with a skill from 0 to 1 and their own lines. `C.RIVALS` in `catalog.js` must list the same ids. A mode with `rival:true` opens character select, `api.bot()` returns whoever was picked, and `api.quip('good' | 'bad' | 'up')` or `api.quip('any sentence')` makes them talk. Use their skill to set how well they play.
Chess coaches are in `coach.js`: an engine finds the facts, that file words them. Chess puzzles in `mates.js` come from `tools/mates.js`, and a test proves each one has a single answer.

## Adding a game
Create `public/<game>.js` that calls `Sky.register({id,name,blurb,about,modes,start})`, add its script tag to `public/index.html`, add its reward cap to `GAMES` in `server/index.js`, and render an island (`i/<id>`) and a world (`d/<id>`). For live play, add a Match class in `server/live.js` and a `live()` function on the client.
