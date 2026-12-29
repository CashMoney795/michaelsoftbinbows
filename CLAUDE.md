# Skylobby: notes for Claude

A Frutiger Aero browser arcade for high schoolers: a social hub (plaza, shop, buddies, chat) with eight games. See README.md for setup and hosting.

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
Themes swap the CSS variables at the top of `public/style.css`; theme-only scenery in `index.html` uses the `t-reef`, `t-snow`, `t-metro` and `t-space` classes. Buddies animate only where they are large (`.res`, `.mirror`, `.item`, `.vs`), never in chat. Respect reduced motion, and the `lite` class the page adds on slow computers.

Glossy glass, sky, water, grass, bubbles. Reuse the classes in `public/style.css`. Buddies appear in every game. Check at 1360px, 700px and 375px wide.

## Adding a game
Create `public/<game>.js` that calls `Sky.register({id,name,blurb,about,art,modes,start})`, add its script tag to `public/index.html`, and add its reward cap to `GAMES` in `server/index.js`. For live play, add a Match class in `server/live.js` and a `live()` function on the client.
