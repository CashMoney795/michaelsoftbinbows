# Skylobby

A Frutiger Aero browser arcade: eight games, accounts, moderated chat, and live matches.

## Try it on your own computer

1. Install Node 22 from nodejs.org.
2. Open a terminal in this folder and run `npm install`, then `npm start`.
3. Open http://localhost:3000. Use a second browser (or a private window) to be a second player.

Emails are printed in the terminal instead of being sent.

## Put it online (Railway)

1. Make a free GitHub account and a new **private** repository. Upload everything in this folder except `node_modules` and `data`.
2. In Railway, make a new project from that repository. It finds the Dockerfile by itself.
3. Add a **volume** to the service with the mount path `/data`. Without it, every update wipes all accounts.
4. Under Settings, Networking, generate a domain.
5. Under Variables, add:
   - `PUBLIC_URL`: that address, starting with https:// and with no slash at the end
   - `ADMIN_KEY`: a long secret only you know, 12 characters or more
   - `CONTACT_EMAIL`: an address people can write to. It is shown publicly, so do not use a personal one.
6. Keep it at **one** replica. Live matches are held in memory by a single server.

## Become the admin

Sign up on your own site, open **Buddy**, then **Account settings**, and type your `ADMIN_KEY` under "I run this site". A **Mod** tab appears. From there you can appoint moderators.

A **Dev** tab appears too, for the admin only. It switches between dev mode (a sandbox save with every cheat, hidden from the leaderboard) and player mode (the real save). In dev mode you can play any game or live match with cheats, change your own account, preview effects, set the Dew multiplier or an invite code for the whole site, send gifts, and see crashes from players' screens.

## Turn on email

Password resets and email confirmation need a Resend account and a domain name you own, verified in Resend. Then add `RESEND_API_KEY` and `MAIL_FROM` (for example `Skylobby <hello@yourdomain.com>`). Once email is on, people must confirm their address before they can chat.

## Before you invite people

- Turn on email. Without it, anyone who forgets a password is locked out.
- Have at least two moderators, and someone watching whenever lots of people are on. You can close chat with one button.
- Read `public/rules.html` and `public/privacy.html` and change anything that is not true for you.
- Get a parent, teacher or lawyer to look over the plan. Laws about teenagers online differ by place, and this code is not legal advice.

## Where things are

| File | What it does |
| --- | --- |
| `server/index.js` | Accounts, the shop, results, moderation |
| `server/live.js` | Chat, matchmaking, and challenges, spectating, and the referee for live matches |
| `server/filter.js` | The chat filter |
| `public/catalog.js` | Every item, price and title. Add one here and it appears in the shop. |
| `public/buddy.js` | Drawing buddies: every color, face, hat and prop |
| `public/music.js` | The lobby music |
| `public/ballpark-data.js`, `public/deep-data.js` | Questions and answers |
| `public/hub.js` | Plaza, daily goals, shop, buddy page, chat, moderator desk |
| `public/<game>.js` | One file per game |

Run the tests with `npm test`. A backup of the database is saved in `/data/backups` each day and kept for a week. The chess rules come from chess.js (BSD license, included in the file).
