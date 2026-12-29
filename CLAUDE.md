# Skylobby: notes for Claude

A Frutiger Aero browser arcade for high schoolers: a social hub (plaza, shop, buddies, chat) with eight games. See README.md for setup and hosting.

## How updates ship
- Never push straight to `main`: Railway puts `main` live. Work on a branch, run `npm test`, open a pull request, and explain the change in plain words. The owner merges it.
- Add or update a test in `test/` when server behavior changes.

## Rules to keep
- No new dependencies unless there is no sensible way around it. Plain scripts, no build step.
- The server decides Dew, prices, rewards and match results. Never trust a number from the browser.
- Player data in `/data/skylobby.db` is live. Database changes must keep old rows working (add columns with defaults, never drop or rename), and `CATALOG.fresh()` must supply defaults for new state fields.
- Keep item ids in `public/catalog.js` forever once released; people own them.
- Players are teenagers: keep the age check, chat filter, reports, and no private messages. Games never cost Dew to play.
- Other players' names and messages are untrusted: escape them or use textContent.
- No secrets in the repository. They live in Railway's Variables.

## Look
Glossy glass, sky, water, grass, bubbles. Reuse the classes in `public/style.css`. Buddies appear in every game. Check at 1360px, 700px and 375px wide.

## Adding a game
Create `public/<game>.js` that calls `Sky.register({id,name,blurb,about,art,modes,start})`, add its script tag to `public/index.html`, and add its reward cap to `GAMES` in `server/index.js`. For live play, add a Match class in `server/live.js` and a `live()` function on the client.
