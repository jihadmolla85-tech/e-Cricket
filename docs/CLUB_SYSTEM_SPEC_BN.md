# e Cricket Club System — Feature Specification

**Status:** Approved product requirement / implementation backlog  
**Project:** e Cricket  
**Branch:** `development/android-scaffold`  
**Requirement added:** 2026-12-30

## 1. Product goal

Add a first-party in-game Club system inspired by clans and competitive arenas. Players can create or join clubs, build a shared identity, and compete in official e Cricket club tournaments.

The Club system is separate from National Team Management, Player Cards, and Franchise Auction.

## 2. Career-player-only eligibility

- Every club member participates in club matches using only their own **My Career** player profile.
- Club fixtures must not allow a user to select a national-team squad player, a Player Card, or another member's Career player as their controlled player.
- The match lineup is assembled from eligible club members' Career profiles.
- Career attributes (for example OVR, batting, bowling, fielding, fitness and role) are read from the member's saved Career profile and validated by the game service before an online fixture.
- Career progression earned in a club match is credited to the participating member's own Career profile, subject to tournament rules and server validation.
- A member without a completed Career profile cannot enter a player slot until they create one.

## 3. Club identity and membership

Proposed club profile fields:
- Unique club name and short tag.
- Club logo/emblem and banner.
- Club description and region/time-zone display.
- Founder/owner, captain, vice-captain and member roster.
- Club level/XP, match record, tournament record, ranking and trophy cabinet.

Proposed membership roles:
- Owner / Founder
- Captain
- Vice-Captain / Officer
- Member

Proposed membership actions:
- Create a club.
- Search and view club profiles.
- Join an open club or request to join an approval-only club.
- Invite players, accept/decline requests, promote/demote members and remove members according to permissions.
- Leave a club; transfer ownership safely before an owner leaves.
- Set a reasonable member limit and prevent duplicate membership where tournament rules require one active club per player.

## 4. Club match rules

- Club matches use Career players only.
- A club's match squad is drawn from its eligible registered members; the exact XI and substitute rules will be configurable per competition.
- The match lobby shows confirmed members, Career-player OVR/role, readiness and fixture status.
- Eligibility is locked at the competition's roster deadline or fixture check-in, preventing last-minute profile swapping or rating manipulation.
- If a member disconnects, the competition rules define reconnect, replacement and forfeit handling.
- Match results, scorecards and individual Career statistics are recorded separately from national-team and franchise records.

## 5. e Cricket Club tournaments

The platform will host dedicated competitions in which clubs, not national teams, are the competing entries.

Supported tournament formats planned:
- League / round-robin.
- Group stage followed by knockout.
- Direct knockout.
- Semi-final and final.
- Seasonal championship with promotion/relegation as a later extension.

Tournament pages should show:
- Registration and eligibility rules.
- Participating clubs and locked rosters.
- Fixtures, match lobby and results.
- Points table, net run rate and tie-break rules where applicable.
- Bracket, semi-finals, final and champion.
- Club and player awards, tournament statistics and trophy history.

## 6. Rankings, rewards and records

Club ranking can use a transparent points/rating model based on verified competitive results. Avoid ranking clubs only by member OVR or paid items.

Track:
- Wins, losses, ties/no-results and win percentage.
- Runs for/against, wickets and net run rate where relevant.
- Tournament placements and titles.
- Member appearances and verified individual performances.
- Club XP/level and seasonal ranking.

Potential rewards:
- Club badges, profile cosmetics, banners and trophy displays.
- Career XP or non-pay-to-win progression rewards for participating members.
- Tournament-specific titles and achievement badges.

Rewards, ranking points and tournament records must be server-authoritative in online play; do not trust client-submitted results.

## 7. Fair play, moderation and account safety

- One account must not impersonate or control another player's Career profile.
- Validate club membership and match eligibility on the server.
- Add reporting, blocking, club moderation and owner/captain permission checks.
- Prevent duplicate fixture submissions, replayed results, collusion and unauthorized roster changes.
- Define inactivity, abandoned-club and ownership-transfer policies.
- Publish clear rules for abusive names, logos, chat and tournament conduct.

## 8. Suggested UI entry points

Add **CLUBS** to the main menu. The Club area should contain:
1. My Club / Create Club
2. Find Clubs
3. Club Profile and Members
4. Club Fixtures / Match Lobby
5. Club Tournaments
6. Club Rankings
7. Club Records and Trophy Cabinet

## 9. Delivery phases

**Phase A — Offline/local prototype**
- Club profile data model and local persistence.
- Create club, join simulated club, membership roles and member list.
- Career-only player eligibility checks in a local club match setup.
- Local tournament fixture, standings and trophy UI prototype.

**Phase B — Online foundation**
- Account identity, backend club records and membership permissions.
- Server-side Career profile and roster eligibility validation.
- Invitations/join requests, matchmaking/lobbies and authoritative results.

**Phase C — Competitive platform**
- Scheduled e Cricket Club tournaments.
- Ranking seasons, anti-cheat/abuse controls, moderation and rewards.
- Tournament operations dashboard and dispute handling.

## 10. Current implementation status

### Phase A — local prototype implemented
- Club Arena entry point, active Career-profile eligibility gate, create/join flows, one-club-per-Career restriction and local member roster.
- Invite-code joining, a 20-member local prototype capacity, Owner/Officer/Member role display and basic owner moderation controls.
- Club Championship registration preview requires at least **15 members**. A registered club that later drops below 15 is marked ineligible until its roster reaches the threshold again.
- Bilateral challenge preview supports a single match or 3-/5-match series. The receiving club's Owner or Officer can accept or decline.
- Club data and challenges are stored locally on the device using browser localStorage keys; they are not shared between accounts or devices.

### Important limitations
- Accepted challenges currently record an accepted status only. They do not yet create playable fixtures, match lobbies, a series scorecard, or verified match results.
- Tournament registration is a local preview; no online fixtures, standings, bracket progression, rankings or rewards are live.
- Local role checks are prototype UI logic, not secure authorization. Production permissions, membership, Career-profile validation and results must be enforced by a backend.
- Online cross-device club play requires account identity, backend persistence, matchmaking and server-authoritative match services.

The current implementation is therefore a **local Phase A prototype**, not a completed online Club platform.
