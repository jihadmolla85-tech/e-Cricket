# e Cricket — Android Studio starter project

এই ZIP-এ Android WebView app shell এবং 3D cricket HTML prototype অন্তর্ভুক্ত।

## Build
1. Android Studio ও JDK 17 ইনস্টল করুন।
2. এই ফোল্ডার Android Studio-তে Open করে Gradle Sync করুন।
3. Build > Generate Signed Bundle / APK নির্বাচন করুন।
4. Google Play প্রকাশের জন্য Android App Bundle (AAB) তৈরি করুন এবং নিজের upload keystore দিয়ে sign করুন।

## বর্তমান সীমাবদ্ধতা
- বর্তমান গেমটি prototype; সম্পূর্ণ ১১-জনের ফিল্ডিং, বাস্তব animation, career/manager system, ২০টি দলের ২৫-জনের squad database, online multiplayer/server এখনো তৈরি হয়নি।
- Three.js CDN থেকে লোড হয়, তাই এই prototype-এর 3D অংশে ইন্টারনেট লাগে। Offline mode সম্পূর্ণ করতে Three.js ও সব asset app-এর ভেতরে bundle করতে হবে এবং game state local storage/database-এ রাখতে হবে।
- এই source project থেকে signed APK/AAB তৈরি বা Play Store-এ upload করা হয়নি। Play Store submission-এর আগে testing, privacy policy, data safety, icon, screenshots, signing, target API compliance এবং content/licensing review প্রয়োজন।

## App metadata
- Name: e Cricket
- Application ID: com.worldcricket.game
- Version: 1.0.0 (versionCode 1)
- Orientation: Landscape


## Progress save — Team Management prototype
- Added a Team Manager screen to the game.
- Includes 20 national-team choices and a 25-player fictional sample roster per team.
- Manager, head coach and captain can be entered/selected.
- Team selections are saved locally in the device WebView storage.
- This is a UI/data prototype, not yet a full transfer market, career engine, or real licensed roster.
- Online multiplayer is not implemented yet; it requires backend services, accounts, matchmaking, anti-cheat and server-authoritative match state.


## Progress save — Squad selection update
- Team Management now supports editing the 25 sample player names and player roles.
- Added Playing XI selection with an 11-player limit and a visible selection counter.
- Added separate Captain and Vice-Captain selection with a validation check.
- Manager and Head Coach fields remain editable.
- Team data is saved in local WebView storage per selected country.
- Roster data is fictional sample data shared as a template across teams; country-specific authentic squads and player likenesses are not included.
- Match engine does not yet consume the selected XI; this is a management UI milestone only.

## Progress save — Player profile attributes
- প্রতিটি squad player-এর expandable Player Profile যোগ করা হয়েছে।
- Batting, Bowling, Fielding, Fitness এবং Potential (১–১০০) slider দিয়ে edit করা যায়।
- পুরোনো local save থাকলেও নতুন attribute অনুপস্থিত হলে default value দিয়ে data migration করা হয়; আগের নাম/role/selection অক্ষত থাকে।
- Save Team চাপলে এই profile attribute-গুলোও সংশ্লিষ্ট দলের local storage-এ সংরক্ষিত হয়।
- এই rating-গুলো এখনো match engine-এর shot, bowling বা fielding ফলাফলে প্রভাব ফেলে না; পরবর্তী ধাপে gameplay-এর সঙ্গে যুক্ত করতে হবে।

## Progress save — Playing XI linked to match prototype
- ম্যাচ চালুর সময় নির্বাচিত জাতীয় দলের local save থেকে Playing XI লোড হয়।
- বর্তমান ব্যাটার হিসেবে XI-এর Batter, Wicketkeeper বা All-rounder role-এর খেলোয়াড়দের ক্রম অনুসরণ করা হয়; উইকেট পড়লে পরের ব্যাটার আসে।
- ব্যাটারের Batting ও Fitness rating shot timing-এর কার্যকর মানে প্রভাব ফেলে; ভালো rating-এ ভালো contact এবং বড় রান পাওয়ার সম্ভাবনা বাড়ে।
- HUD-এ বর্তমান ব্যাটারের নাম, Batting rating ও Fitness দেখানো হয়।
- এটি এখনো সীমিত এক-ওভারের batting practice prototype; পূর্ণ innings, strike rotation, opponent team AI এবং bowling/fielding rating-এর পূর্ণ gameplay integration পরবর্তী কাজ।

## Progress save — Player Card Store & Economy prototype
- Player Card Store screen যোগ হয়েছে; Current, Legendary, Iconic এবং My Collection tab রয়েছে।
- নতুন প্রোফাইলে ৫০০ Game Points ও ১০০ Coins দিয়ে শুরু হয়।
- Current ও Legendary card Game Points দিয়ে কেনা যায়; Iconic card Coins দিয়ে কেনা যায়।
- Iconic card-এ সংশ্লিষ্ট fictional match moment/performance description দেখানো হয়; production release-এ বাস্তব ম্যাচ/খেলোয়াড় ব্যবহারের আগে licensing ও data verification লাগবে।
- কার্ড কেনার পর My Collection-এ থাকে; card level upgrade করা যায়। Current/Legendary-এর upgrade cap ৫/১০ এবং Iconic-এর cap ১৫।
- Upgrade currency: Current/Legendary = Game Points; Iconic = Coins। Upgrade cost level অনুযায়ী বাড়ে।
- Practice match শেষ হলে একবার Game Points ও Coins reward দেওয়া হয়; balance ও collection localStorage-এ থাকে।
- এটি local single-device economy prototype; secure online wallet, server validation, multiplayer reward reconciliation, card-to-playing-XI substitution এবং real player licensing এখনো করা হয়নি।


## Progress save — Official e Cricket logo
- ব্যবহারকারীর দেওয়া সোনালি-কালো ক্রিকেটার, ব্যাট, বল, উইংস ও মুকুটের লোগোটি `app/src/main/assets/e_cricket_logo.jpg` হিসেবে যুক্ত হয়েছে।
- গেম চালুর Splash screen-এ লোগোটি দেখানো হয়।
- একই লোগো থেকে Android launcher icon-এর mdpi থেকে xxxhdpi PNG resource তৈরি করে Manifest-এ যুক্ত করা হয়েছে।
- লোগোটি ব্যবহারকারীর সরবরাহ করা আর্টওয়ার্ক; ভবিষ্যতে Play Store-এর জন্য adaptive icon/feature graphic আলাদাভাবে polish ও পরীক্ষা করা যেতে পারে।


## Logo PNG update (2026-12-12)
- ব্যবহারকারীর দেওয়া মূল e Cricket লোগো JPEG থেকে PNG-তে রূপান্তর করা হয়েছে: `app/src/main/assets/e_cricket_logo.png`।
- Splash screen এখন PNG ফাইল ব্যবহার করে।
- একই artwork থেকে Android launcher icon-এর পাঁচটি density size পুনরায় তৈরি করা হয়েছে।

## Progress save — Real player card catalogue
- Player Card Store-এর placeholder নাম সরিয়ে বাস্তব ক্রিকেটার যুক্ত করা হয়েছে: Current (Virat Kohli, Jasprit Bumrah, Babar Azam, Joe Root), Legendary (Sachin Tendulkar, Wasim Akram, Muttiah Muralitharan), Iconic (Carlos Brathwaite, MS Dhoni, Marlon Samuels)।
- Iconic কার্ডে নির্দিষ্ট বাস্তব ম্যাচ ও পারফরম্যান্স উল্লেখ আছে: Brathwaite ও Samuels — 2016 ICC World T20 Final; Dhoni — 2011 ICC Cricket World Cup Final।
- Iconic match details যাচাইয়ের জন্য BCCI/ICC ও scorecard সূত্র: https://www.bcci.tv/news/article/match-report-ind-v-sl-2011-cwc-final ; https://www.icc-cricket.com/news/postpe-greatest-moments-the-final-4-disclosed ; https://www.cricbuzz.com/live-cricket-scorecard/15804/eng-vs-wi-final-icc-world-t20-2016
- Card OVR ও skill ratings গেমের নিজস্ব gameplay balancing values; এগুলো official statistics বা ranking নয়।
- বাস্তব নাম/পরিসংখ্যানের পাশাপাশি player likeness, photo, team marks ও commercial use-এর rights/licensing যাচাই প্রয়োজন।
- গুরুত্বপূর্ণ সীমাবদ্ধতা: Team Management-এর 25-player squad template এখনও placeholder roster; এই আপডেটে শুধু Store catalogue বাস্তব খেলোয়াড়ে বদলানো হয়েছে। পূর্ণ 20 দলের verified real roster আলাদা data project হিসেবে তৈরি করতে হবে।

## Progress save — Owned cards can join the team squad
- My Collection-এ থাকা কেনা Player Card-এর জন্য `ADD TO TEAM SQUAD` action যোগ করা হয়েছে।
- বর্তমানে নির্বাচিত National Team-এর local squad-এ কার্ডের বাস্তব খেলোয়াড়ের নাম, role ও card rating যুক্ত হয়; একই কার্ড একই squad-এ দ্বিতীয়বার যোগ করা যায় না।
- Squad এখন ২৫ জনের বেশি player সংরক্ষণ করতে পারে; পুরোনো ২৫-player save load করার compatibility রাখা হয়েছে।
- নতুন card player শুরুতে Playing XI-এর বাইরে থাকে; Team Management-এ গিয়ে XI নির্বাচন করে Save Team করলে ম্যাচে ব্যবহার করা যাবে।
- Card upgrade level-এর প্রতিটি ধাপ game rating/skill-এ সীমিত boost দেয় (সর্বোচ্চ ১০০); এটি prototype gameplay balancing, বাস্তব পরিসংখ্যান নয়।
- এটি local-device integration; online account/wallet synchronization ও server-side validation এখনো নেই।


## Progress save — Transfer Market & Training Centre
- Player Card Store-এ Transfer Market tab যোগ হয়েছে; owned নয় এমন বাস্তব card catalogue players সাইন করা যায়। Current/Legendary-এর জন্য Game Points এবং Iconic-এর জন্য Coins ব্যবহৃত হয়।
- Training tab-এ নির্বাচিত জাতীয় দলের saved squad থেকে player নির্বাচন করা যায়। Batting, Bowling, Fielding drill-এ ৮০ Game Points খরচ করে skill +2 (সর্বোচ্চ 100) এবং OVR +1 (সর্বোচ্চ 100) হয়। Fitness & Recovery-তে ৮০ points খরচে fitness +10 (সর্বোচ্চ 100)।
- Training changes দলভিত্তিক localStorage-এ save হয়; wallet balance-ও সংরক্ষিত হয়।
- JavaScript module passes `node --check`.
- সীমাবদ্ধতা: এটি offline/local prototype; online auction, server-side validation, live bidding, আর ২০ দলের পূর্ণ যাচাইকৃত ২৫-জনের বাস্তব roster এখনো নেই।


## Progress — Over-100 Ratings for Legendary/Iconic Cards
- Current-player cards retain a maximum OVR/skill rating of 100.
- Legendary and Iconic cards can exceed 100, up to 110 OVR and skill ratings in the current balancing prototype.
- Carlos Brathwaite Iconic card base OVR and batting rating changed to 84. Skill training increases the selected skill by +2 and OVR by +1 per 80-point training session, up to the rarity cap; fitness remains capped at 100.
- When a card is added to a squad, its rarity and card identity are retained so Training Centre applies the correct rating ceiling.
- These are game-balance values, not official player statistics. Training currently works locally on the selected squad player.

## Progress save — Player-specific international impact rating caps
- আগের একক rarity-based 100/110 cap বদলে প্রতিটি card-এর জন্য আলাদা `maxRating` যোগ করা হয়েছে; আন্তর্জাতিক পর্যায়ের পারফরম্যান্স/প্রভাব অনুযায়ী বেস ও সর্বোচ্চ রেটিং নির্ধারণ করা হবে।
- উদাহরণ: Nepal-এর Sandeep Lamichhane (prototype game balance) base OVR 72, max 88; Carlos Brathwaite Iconic base OVR 84, max 101।
- অন্যান্য উদাহরণ: Virat Kohli 95→100, Babar Azam 92→98, Wasim Akram 98→108, Sachin Tendulkar 99→110, MS Dhoni Iconic 99→108, Marlon Samuels Iconic 98→106।
- Training Centre-এর OVR ও skill cap এখন সংশ্লিষ্ট player card-এর `maxRating` অনুসরণ করে; কার্ড squad-এ যোগ করার সময় maxRating সংরক্ষিত হয়। Fitness cap 100 অপরিবর্তিত।
- এগুলো গেমের balancing values, আনুষ্ঠানিক ক্রিকেট রেটিং নয়; পূর্ণ 500-player roster-এ প্রতিটি খেলোয়াড়ের base/max rating আলাদাভাবে যাচাই ও tune করতে হবে।

## Base OVR ceiling update
- সব Player Card-এর Base OVR সর্বোচ্চ 90 করা হয়েছে; কোনো কার্ডের Base OVR 90-এর বেশি নয়।
- খেলোয়াড়ভেদে আগে নির্ধারিত `maxRating` অপরিবর্তিত আছে, তাই Training-এর মাধ্যমে আন্তর্জাতিক অবদান অনুযায়ী নির্ধারিত ceiling পর্যন্ত উন্নতি করা যাবে।
- উদাহরণ: Carlos Brathwaite Base OVR 84 এবং Maximum OVR 101; অন্য উচ্চ-প্রভাবের Legendary/Iconic খেলোয়াড়দের Base OVR 90, কিন্তু তাদের individual maximum আলাদা থাকতে পারে।
- Base OVR এবং Maximum OVR গেমের balancing value, official cricket rating নয়।

## My Career — first playable foundation
- Added a separate MY CAREER entry point and Career screen.
- User can create a player with name, country, role, and batting hand.
- New career player starts at Base OVR 55 with starter skills and personal career statistics.
- Career player can be added to their chosen national squad; they are added outside the Playing XI until selected in Team Management.
- PLAY CAREER MATCH starts a dedicated batting career practice with the created player as the batter.
- On completion, matches/runs and player progression are saved locally; OVR and batting progression are capped at 85 for this starter career prototype, and fitness decreases slightly after a match.
- Career data is stored locally on the device. This is an initial career foundation, not yet a full multi-season career, selection ladder, domestic league, contract, or online career system.

## Career Mode — XP, Levels & Squad Sync
- Career Profile-এ Career XP, Career Level এবং Best Score যোগ করা হয়েছে।
- প্রতিটি Career Match শেষে XP পাওয়া যায়: 25 + (রান × 3) + (উইকেট × 5)।
- প্রতি 250 XP-তে Career Level এক ধাপ বাড়ে।
- Career Player জাতীয় স্কোয়াডে যুক্ত থাকলে Career Match-এর পর OVR, Batting ও Fitness অগ্রগতি স্কোয়াডের saved player entry-তেও sync হয়।
- Career OVR/Batting-এর বর্তমান prototype ceiling 85 অপরিবর্তিত।


## MY CAREER — Achievement System
- Career Profile-এ পাঁচটি achievement badge যোগ হয়েছে: First Appearance (প্রথম ম্যাচ), Run Getter (২৫ career runs), Century Club (১০০ career runs), Regular Starter (১০ career matches), Rising Star (Career Level 5) ।
- Career matches/runs/level-এর saved statistics থেকে badge unlock status স্বয়ংক্রিয়ভাবে হিসাব হয়; আলাদা করে claim করার প্রয়োজন নেই।
- Achievement UI locked/unlocked অবস্থা এবং মোট unlocked সংখ্যা দেখায়।
- এটি local achievement display; online leaderboard বা server-side achievement validation এখনো নেই।

## MY CAREER — Franchise Player Auction
- Career Player-এর OVR কমপক্ষে ৮০ এবং অন্তত ৩টি Career Match সম্পন্ন থাকতে হবে; দুটি শর্ত পূরণ হলেই Franchise Player Auction-এ অংশ নিতে পারবে।
- Auction-এ একাধিক fictional franchise bidder অংশ নেয়; player-এর OVR, Career Level এবং মোট career runs-এর ভিত্তিতে estimated base price ও simulated bids তৈরি হয়। সর্বোচ্চ bid দেওয়া franchise খেলোয়াড়কে ১ সিজনের contract দেয়।
- Auction result, winning franchise, bid amount, season এবং auction-time OVR Career save data-তে localStorage-এ থাকে; Career Profile-এ eligibility, contract countdown ও সর্বশেষ auction result দেখা যায়।
- প্রতিটি auction-এর পর পরবর্তী auction-এ অংশ নিতে আরও ৫টি Career Match খেলতে হবে।
- এটি offline single-device auction simulation; বাস্তব franchise/league affiliation, real-money payment, live multiplayer bidding, server-side fairness বা official tournament licensing এখনো নেই। Franchise নাম ও Auction Credits-এর অঙ্ক গেমের prototype data।


## MY CAREER — Auction Bid Transparency
- প্রতিটি Franchise Auction-এর সব bidder-এর নাম ও bid amount ফলাফলের সঙ্গে save হয়।
- Career Profile-এর Auction History-তে প্রতিটি season-এর winning franchise ও winning price দেখা যায়; expandable অংশে সব franchise-এর bid ranking দেখা যায় এবং বিজয়ীকে চিহ্নিত করা হয়।
- পুরোনো auction record-এ bid breakdown না থাকলে সেটি স্বাভাবিকভাবেই শুধু সংরক্ষিত winner/price দেখাবে।
- Auction এখনও local simulation; bid generation server-authoritative বা online multiplayer নয়।

## MY CAREER — Franchise Contract, Salary & Season Stats
- Franchise Auction জিতলে ১০টি Career Match-এর active contract তৈরি হয়; winning bid-কে মোট contract value হিসেবে রাখা হয়।
- মোট contract value/১০ থেকে প্রতি ম্যাচের salary নির্ধারিত হয় (সর্বনিম্ন ১ লাখ Auction Credits); প্রতিটি Career Match শেষে salary career earnings-এ যোগ হয়।
- Contract চলাকালে প্রতিটি ম্যাচের runs, wickets ও played-match count আলাদাভাবে track হয়; Career Profile-এ active team, season, remaining matches, season stats, salary এবং career earnings দেখা যায়।
- ১০টি contract match শেষ হলে contract স্বয়ংক্রিয়ভাবে complete হয় এবং পরবর্তী Auction eligibility cooldown-এর নিয়মে ফিরে যায়।
- এটি local/offline simulation; salary বা contract value বাস্তব অর্থ নয় এবং server-side payment/online franchise contract নয়।


## MY CAREER — Contract Renewal, Transfer & Release
- Active ১০-ম্যাচ Franchise Contract চলাকালে REQUEST TRANSFER দিয়ে তিনটি simulated franchise offer দেখা যায়; একটি offer বেছে নিলে team এবং per-match salary update হয়।
- RELEASE CONTRACT নিশ্চিত করলে চুক্তি আগেই শেষ হয়; player free agent হয় এবং নতুন Auction-এর আগে ৫ Career Match cooldown প্রযোজ্য হয়।
- Contract সম্পন্ন হলে Career Profile থেকে RENEW WITH LAST FRANCHISE দিয়ে আগের দলের সঙ্গে নতুন ১০-ম্যাচ contract করা যায়; renewal salary আগের per-match salary-এর ১১০% (rounded) হিসেবে নির্ধারিত হয়।
- Transfer, release ও renewal state local Career save-এ থাকে। এটি offline prototype; real franchise negotiation, online transfer market বা server validation নয়।


## Domestic League — 3-match season
- MY CAREER থেকে Domestic League-এ প্রবেশ করে ৩টি প্রতিপক্ষের বিরুদ্ধে ম্যাচ খেলা যায়।
- জয় ২ পয়েন্ট, টাই ১ পয়েন্ট; পরাজয়ে পয়েন্ট নেই।
- Played, Wins, Losses, Points এবং রান ব্যবধানসহ Points Table দেখায়।
- তিনটি ম্যাচ শেষে Season সম্পন্ন হয়, Player of the Tournament ঘোষণা হয় এবং ১০০ Career XP বোনাস দেওয়া হয়।
- League season ও ফলাফল localStorage-এ Career Data-র সঙ্গে সংরক্ষিত থাকে। এটি বর্তমানে offline prototype; প্রতিপক্ষের স্কোর simulated।

## Domestic League — Knockout & Trophy Cabinet (নতুন)
- ৩টি লিগ ম্যাচের পর পয়েন্ট ও রান ব্যবধান অনুযায়ী টেবিল সাজানো হয়।
- লিগ পর্ব শেষে খেলোয়াড়ের দল Semi-final খেলবে; জিতলে Final-এ উঠবে।
- Final জিতলে Championship Trophy পাওয়া যাবে এবং Career Trophy Cabinet-এ সিজন, চ্যাম্পিয়ন দল ও পুরস্কারের তথ্য সংরক্ষিত হবে।
- Knockout-এর প্রতিপক্ষের স্কোর বর্তমানে Offline Simulation; বাস্তব অনলাইন প্রতিপক্ষ নয়।


## International Tournament Mode — Group Stage to Final
- MY CAREER-এ জাতীয় দলের হয়ে ICC Cricket World Cup, ICC Men's T20 World Cup অথবা ICC Champions Trophy নির্বাচন করে প্রবেশ করা যায়।
- World Cup ও T20 World Cup প্রোটোটাইপে ২০টি দলকে চারটি পাঁচ-দলের গ্রুপে ভাগ করা হয়; Champions Trophy-তে আটটি দল, দুইটি চার-দলের গ্রুপে থাকে।
- নিজের গ্রুপের চারটি (Champions Trophy-তে তিনটি) ম্যাচ গেমপ্লে দিয়ে খেলতে হয়; গ্রুপের অন্য ম্যাচগুলোর ফলাফল স্থানীয়ভাবে সিমুলেট হয়। জয় ২, টাই ১ পয়েন্ট।
- গ্রুপের শীর্ষ দুই দল কোয়ার্টার-ফাইনালে যায়; এরপর সেমিফাইনাল ও ফাইনাল। প্রতিটি ধাপে খেলোয়াড়ের ম্যাচের ফলাফল দিয়ে অগ্রগতি নির্ধারিত হয়।
- আন্তর্জাতিক টুর্নামেন্টের ম্যাচ Career stats-এ যোগ হয়, কিন্তু Domestic League-এর fixture-এ ভুল করে যোগ হয় না। চ্যাম্পিয়ন হলে Trophy Cabinet-এ ট্রফি এবং ২০০ Career XP যোগ হয়।
- টুর্নামেন্টের অগ্রগতি localStorage-এ সংরক্ষিত। প্রতিপক্ষের স্কোর/ফলাফল simulated; এটি এখনো offline prototype, বাস্তব ICC লাইসেন্সপ্রাপ্ত প্রতিযোগিতা বা online multiplayer নয়।

## International Tournament — Net Run Rate (NRR) (নতুন)
- আন্তর্জাতিক টুর্নামেন্টের Group Points Table-এ এখন NRR কলাম দেখায় (তিন দশমিক ঘর পর্যন্ত)।
- সমান পয়েন্ট হলে Group ranking নির্ধারণে রান ব্যবধানের বদলে NRR tie-breaker ব্যবহার করা হয়।
- নিজের খেলা ম্যাচে বাস্তব খেলা বলের সংখ্যা থেকে ওভার গণনা হয়; প্রতিপক্ষের simulated innings-কে ১ ওভার ধরা হয়। অন্য দলের pre-simulated গ্রুপ ম্যাচও এক ওভার করে গণনা করা হয়।
- এটি বর্তমান ১-ওভারের প্রোটোটাইপের সরলীকৃত NRR; পূর্ণ দৈর্ঘ্যের ODI/T20 innings, all-out quota এবং DLS নিয়ম এখনো অন্তর্ভুক্ত নয়।

## International Tournament — Match Schedule, Results & Awards

- International Tournament panel now includes a persistent match schedule for the player's fixtures, showing stage, opponent, score, result, and upcoming matches.
- Completed group and knockout fixtures store the player's score, opponent's simulated score, wickets, balls faced, and match result in `matchHistory` and the corresponding fixture record.
- Completed tournaments display prototype Golden Bat, Golden Ball, and Player of the Tournament awards based on the player's recorded match performances. These are individual-match-based estimates in this prototype, not official tournament-wide statistics.
- Existing saves without `matchHistory` remain compatible; history is initialized when the next tournament match is recorded.
- Opponent scores and other groups remain simulated. The current match engine is a six-ball practice prototype, so schedule/award statistics are not full ODI/T20 tournament simulation.

## Progress save — International Tournament Playing XI validation
- International Tournament matches now require a saved national Playing XI of exactly 11 players.
- The user's MY CAREER player must be included in that saved XI before the next tournament match can start.
- Tournament panel displays whether the XI is ready and explains the missing requirement; the PLAY NEXT MATCH control is disabled until valid.
- The match-start handler repeats the validation to prevent bypassing the UI state.
- To prepare: join the national squad, open Team Management, select exactly 11 players including the career player, then press SAVE TEAM.
- This connects tournament entry to the existing local squad/Playing XI data. Opponent and match simulation remain prototype-level; full 11-player individual batting/bowling simulation is not yet implemented.

## Team Management — Batting/Bowling Order & Leadership Match Effects (নতুন)
- Playing XI-তে নির্বাচিত প্রতিটি খেলোয়াড়ের জন্য Batting Order (১–১১) এবং Bowling Order (১–৫ বা Not a bowler) সেট করা যায়। একই order slot বেছে নিলে আগের খেলোয়াড়ের সঙ্গে slot swap হয়।
- Match batting lineup এখন saved Batting Order অনুযায়ী সাজানো হয়; wicket পড়লে পরের batting-order player আসে।
- Bowling Order অনুযায়ী জাতীয় দলের quick/practice match-এ bowler rotation হয়; নির্বাচিত bowler-এর bowling rating অনুযায়ী fast/spin/normal delivery type বেছে নেওয়া হয় এবং HUD-এ bowler-এর নাম দেখায়।
- Captain ও Vice-Captain দুজনকেই Playing XI-তে থাকতে হবে এবং তারা আলাদা খেলোয়াড় হতে হবে। Captain batting-এ সামান্য ২.৫% এবং Vice-Captain ১% timing/contact bonus পায়।
- পুরোনো squad save-এ battingOrder/bowlingOrder না থাকলে Team Management-এ default order বসানো হয়।
- এই tactical setup local prototype-এ কাজ করে; এখনো পূর্ণ ১১-জনের field placement, bowling spell limits, over-by-over innings বা international match-এ career player-এর বাইরে আলাদা bowler-vs-batter engine নেই।

## Team Management — Field Placement Tactics (নতুন)
- National squad settings now include a saved Field Placement: Balanced Field, Attacking Field, or Defensive Ring.
- The FIELD action confirms the selected setup during the match.
- Defensive Ring can reduce some boundary outcomes to two runs; Attacking Field slightly increases wicket probability on missed shots. Balanced retains the standard prototype probabilities.
- The setting is stored per national team in localStorage and older saves default to Balanced Field.
- সীমাবদ্ধতা: এটি সরল gameplay modifier; মাঠে ১১ জন ফিল্ডারের বাস্তব 3D অবস্থান/অ্যানিমেশন এখনও তৈরি হয়নি।

## 3D Fielders — Formation & Ball Chase (নতুন)
- The stadium now renders 11 visible fielders instead of 8.
- Balanced, Attacking and Defensive field placements each move all 11 fielders into distinct saved tactical formations when FIELD is pressed.
- After a shot, the nearest fielder visibly moves toward the ball; nearby fielders can reduce the completed run outcome (for example, a boundary attempt may be held to two, or a multi-run attempt reduced to one).
- Fielders return to their assigned formation after the ball is dead.
- This is an early visual/arcade fielding implementation: catching, throwing, wicketkeeper animation, and a full run-out decision sequence are not implemented yet.


## 3D Fielding — Wicketkeeper, Catches & Run-outs (নতুন)
- The 11-player fielding setup now assigns the 11th visible fielder as a wicketkeeper behind the striker's stumps; the other ten are outfielders.
- Missed/edged deliveries can trigger a visible wicketkeeper movement and a Caught Behind wicket outcome.
- Aerial shot outcomes can be caught by a nearby outfielder; the prototype catch chance is influenced by a fielding rating estimate.
- When a batter attempts multiple runs and a fielder reaches the ball quickly, a direct throw animation toward the striker's stumps can produce a Run Out.
- Successful stops can still reduce the number of completed runs. Fielders return to formation after the play.
- সীমাবদ্ধতা: catcher identity/ratings are simplified, there is no full two-batter running animation or non-striker-end run-out logic, and throws/catches use arcade-style probability rather than a complete cricket rules engine.


## 3D Batters Running & Stumping (নতুন)
- Added a visible non-striker at the opposite crease. When the shot outcome awards one or more runs, striker and non-striker animate between the two creases; score is applied after the running animation completes.
- A run-out attempt now shows the batters crossing before the direct throw animation targets the striker's end.
- Missed deliveries can produce a stumping, with a higher prototype chance on spin deliveries; the wicketkeeper visibly moves toward the striker's stumps before the wicket is recorded.
- সীমাবদ্ধতা: this is a simplified arcade animation. It does not yet model both batters' exact ground-in timing, crease safety, bails, keeper gathers, wide/no-ball rules, or the correct non-striker-end run-out decision.


## Match Extras & LBW Rules — 2026-12-12
- Added occasional Wide and No-ball extras; each adds one run without consuming a legal ball.
- A No-ball arms a Free Hit for the next legal delivery; caught, bowled, LBW and stumping dismissals are suppressed on that delivery (run-out remains possible).
- Added a simplified LBW dismissal chance on missed legal deliveries, adjusted for spin/pace and batter skill.
- These are arcade-prototype probabilities, not a full Laws of Cricket implementation (no ball-pitch/impact geometry or umpire review yet).


## Batting Strike Rotation — latest update
- Completed odd-numbered runs swap striker and non-striker ends; even runs keep the same ends.
- At the end of an odd-length running sequence, the two 3D batter models exchange crease positions.
- The striker identity shown in the HUD follows the strike-swapped state, including the next batter after a wicket.
- Starting a fresh match resets both batter positions and strike state.
- The practice engine is still a six-legal-ball prototype; full multi-over innings, over-end bowler changes and complete batting partnership rules remain future work.


## Bowling Rotation — latest update (2026-12-12)
- Bowling order এখন legal balls-এর ভিত্তিতে over অনুযায়ী নির্ধারিত হয় (`Math.floor(balls/6)`)।
- ফলে একই ওভারের ছয়টি legal delivery-তে একই bowler থাকবে; পরের ওভারে bowling order অনুযায়ী পরবর্তী bowler আসবে।
- Wide ও No-ball legal ball নয়, তাই এগুলোতে bowler পরিবর্তন হবে না।
- বর্তমান ম্যাচ প্রোটোটাইপ এখনও এক ওভারের; বহু ওভারের ম্যাচ চালু হলে এই rotation কার্যকর হবে।


## Progress save — Bowling HUD update (2026-12-12)
- ম্যাচ HUD-এ নির্বাচিত বোলারের নাম ও Bowling rating দেখানো হয়।
- Bowling Order অনুযায়ী ওভার বদলালে HUD-তে পরবর্তী বোলার দেখা যায়; Wide/No-ball-এ legal ball না বাড়ায় একই বোলার থাকে।
- Career ও International ম্যাচে আপাতত `OPPOSITION` বোলার দেখায়, কারণ ওই ম্যাচগুলোর প্রতিপক্ষ বোলার-রোস্টার এখনো যুক্ত হয়নি।
- JavaScript syntax check এবং ZIP integrity check সম্পন্ন।


## Bowling Figures — latest update (2026-12-12)
- জাতীয় দলের practice match HUD-এ বর্তমান বোলারের figures দেখায়: Overs, Runs conceded, Wickets এবং Economy.
- Legal delivery-তে বল গণনা হয়; Wide/No-ball-এ রান বোলারের conceded runs-এ যোগ হয়, কিন্তু over-এর বল বাড়ে না।
- Catch, Bowled, LBW ও Stumping বোলারের wicket হিসাবে গণনা হয়; Run Out বোলারের wicket নয়।
- নতুন ম্যাচ শুরু হলে figures শূন্য থেকে শুরু হয়।
- Career/International ম্যাচে প্রতিপক্ষের bowler roster/stat source না থাকায় সেখানে opposition figures দেখানো হয় না।
- সীমাবদ্ধতা: এক ওভারের prototype; maidens, multi-over career totals, innings scorecard এবং persistent season bowling records এখনো নেই।


## Batter Figures — latest update (2026-12-12)
- HUD-এ striker batter-এর individual runs ও balls faced দেখানোর জন্য batting figures যোগ হয়েছে (`RUNS (BALLS)`)।
- প্রতিটি delivery শুরুতে striker identity capture হয়, তাই delivery শেষ হওয়ার সময় strike rotate হলেও রান সঠিক batter-এর হিসাবে যায়।
- Legal delivery এবং No-ball batter-এর ball faced বাড়ায়; Wide batter-এর ball faced বা runs বাড়ায় না। Extra run bowler-এর conceded runs-এ যোগ হয়।
- নতুন Career, International ও practice match শুরু হলে batting figures reset হয়।
- সীমাবদ্ধতা: এখনো পূর্ণ innings scorecard, fours/sixes, dismissal text, partnership ও extras breakdown নেই; এটি শুধু বর্তমান striker-এর HUD figures।
- JavaScript syntax check এবং ZIP integrity check সম্পন্ন।

## Batting Scorecard — 2026-12-12 latest update
- Added a SCORECARD button and a dedicated batting scorecard overlay.
- The scorecard lists batters recorded in the innings with Runs, Balls, Fours, Sixes and Strike Rate.
- Batter figures now track fours and sixes from completed scoring outcomes; strike rate is calculated from runs and balls faced.
- Scorecard summary shows team total, wickets and overs; it can be opened during or after the practice innings.
- This remains a compact prototype scorecard: dismissal descriptions, extras breakdown, fall of wickets, partnerships and full opposition innings scorecards are not yet implemented.


## Batting Scorecard — Dismissal & Extras Update (2026-12-12)
- Batting scorecard-এ ব্যাটসম্যানের dismissal label দেখানো হয়: caught, caught behind, bowled, LBW, stumped এবং run out।
- যে delivery-তে batter আউট হন, সেই delivery-র batter identity-তেই dismissal যুক্ত হয়।
- Innings extras-এ Wide ও No-ball আলাদা করে track হয় এবং scorecard summary-তে মোট extras, Wd ও Nb দেখায়।
- নতুন National Practice, Career ও International match শুরু হলে extras counter reset হয়।
- সীমাবদ্ধতা: Bye/Leg-bye, penalty runs, fall-of-wickets timeline, partnerships এবং full innings bowling card এখনো নেই। এটি এখনো ছয় বৈধ বলের prototype innings।

## Innings Scorecard Expansion — 2026-12-12
- Scorecard-এ আলাদা Bowling table যোগ হয়েছে: Bowler, Overs, Runs, Wickets এবং Economy.
- প্রতিটি dismissal-এর সময় Fall of Wickets entry সংরক্ষণ হয়: wicket number, team score, over/ball, dismissed batter এবং dismissal type.
- প্রতিটি wicket-এর আগে শেষ হওয়া partnership-এর runs ও balls সংরক্ষণ হয়; scorecard-এ completed partnerships এবং চলমান partnership দেখায়।
- Legal delivery-র runs/balls partnership-এ যোগ হয়; Wide extra partnership runs বাড়ায় কিন্তু ball নয়; No-ball extra partnership runs ও ball-faced count বাড়ায়।
- নতুন Practice, Career ও International innings শুরু হলে fall-of-wickets ও partnership data reset হয়।
- Bowling figures জাতীয় দলের practice match-এর জন্য; Career/International opposition bowling roster এখনো নেই। এটি এক ওভারের prototype, তাই পূর্ণাঙ্গ multi-innings scorebook নয়।
- JavaScript syntax check, feature assertions এবং ZIP integrity check সম্পন্ন।

## Match Result & Target HUD — latest update (2026-12-12)
- Added a dedicated Match Result overlay after the player's six-ball/2-wicket innings ends.
- The prototype now sets a target of the player's score + 1 and simulates the opposition chase score and wickets locally, then declares a win by runs, loss by wickets, or tie.
- Target and a simplified required-run-rate indicator are shown in the HUD; the Scorecard summary also includes the simulated opposition result.
- Starting a fresh practice, Career, or International match clears the previous target/result.
- Important limitation: the opposition's second innings is simulated, not played ball-by-ball; the user's innings remains a one-over prototype. This is not yet a fully playable two-innings cricket match, and tournament/league opponent simulation remains separate.

## Recent Match History — latest update (2026-12-12)
- Added a Recent Match History section to the Scorecard screen.
- Completed local matches are saved in device `localStorage` with mode (Practice / MY CAREER / International), team, both innings' simplified scores, result, and date.
- Keeps the latest 10 results and displays them in reverse chronological order.
- A per-match guard prevents duplicate history entries if result rendering is triggered more than once; starting a new match resets the guard.
- This history is device-local and is not cloud-synced. Clearing app/site data removes it. The opposition innings remains simulated and the playable innings remains the current one-over prototype.


## Match History Statistics — latest update (2026-12-12)
- SCORECARD-এ Recent Match History-এর আগে Career Match Stats প্যানেল যোগ হয়েছে।
- সর্বশেষ ১০টি সংরক্ষিত ম্যাচ থেকে Matches, Wins, Losses, Ties, Total Runs, Highest Score এবং Win Rate হিসাব করে দেখায়।
- Win Rate = Wins / saved matches × 100; এটি শুধু ডিভাইসে থাকা সর্বশেষ ১০টি রেকর্ডের ওপর ভিত্তি করে, পূর্ণ ক্যারিয়ার ডেটাবেস নয়।
- কোনো ম্যাচ সংরক্ষিত না থাকলেও পরিসংখ্যান শূন্য দেখায়।

## Lifetime Career Statistics & Player Performance History — latest update (2026-12-12)
- SCORECARD-এ আলাদা Lifetime Career Stats panel যোগ হয়েছে; এটি ডিভাইসের `ecricket_lifetime_stats` localStorage record থেকে মোট ম্যাচ, জয়, হার, টাই, মোট রান, সর্বোচ্চ স্কোর এবং Win Rate দেখায়।
- Lifetime aggregate সর্বশেষ ১০ ম্যাচের সীমার বাইরে আলাদাভাবে সংরক্ষিত হয়; Recent Match History আগের মতোই সর্বশেষ ১০টি ম্যাচ দেখায়।
- প্রতিটি ম্যাচ শেষ হলে batting scorecard-এ থাকা খেলোয়াড়দের Runs, Balls, Fours, Sixes, Best Score ও innings count aggregate player history-তে যোগ হয়; সর্বোচ্চ রান করা ১২ জনকে Player Performance History-তে দেখায়।
- নতুন ম্যাচের player performance snapshot-ও Recent Match History record-এ থাকে।
- আগের ১০টির বেশি ম্যাচের কোনো হারানো record থেকে lifetime totals পুনর্গঠন করা হয় না; এই feature চালুর পর থেকে নতুনভাবে সম্পন্ন ম্যাচগুলো lifetime aggregate-এ জমা হবে। পুরোনো সাম্প্রতিক রেকর্ডগুলো স্বয়ংক্রিয়ভাবে backfill হয় না।
- সব তথ্য device-local; app/site data clear করলে মুছে যেতে পারে। Cloud sync নেই।

## Player Career Records & Player of the Match — latest update
- Player Performance History now tracks dismissals as well as innings, runs, balls, fours, sixes and best score.
- Per-player Batting Average is calculated as runs divided by dismissals; not-out innings are excluded from the denominator. Strike Rate is runs per 100 balls faced.
- A Player of the Match award is selected and saved with each completed match. The prototype uses a transparent simplified impact score: batting runs plus boundary weighting, and (where bowling figures exist) wickets weighted more heavily. In Career/International modes opponent bowling figures are not yet available, so the award may be batting-led.
- The latest saved award is displayed in the Scorecard.
- These aggregates begin accumulating from matches completed after this update; older local history is not backfilled.


## Bowling Career Records — latest update (2026-12-12)
- Lifetime player records now aggregate bowling runs conceded, legal balls bowled, wickets and bowling appearances from completed matches where bowling figures are available.
- Player Performance History now displays Bowling Average (runs conceded per wicket), Bowling Strike Rate (legal balls per wicket), total wickets and Best Bowling Figures (wickets/runs).
- Best bowling is selected by most wickets, then fewest runs conceded as tie-breaker. Players with no credited wickets show an em dash for average and strike rate.
- Existing batting records remain compatible; bowling aggregates begin with matches completed after this update and are not backfilled from old history. Data remains device-local.

## Player Records Leaderboard — 2026-12-13
- SCORECARD-এ Player Records Leaderboard যোগ হয়েছে; এটি Lifetime Career Stats-এর player aggregates ব্যবহার করে।
- চারটি category নির্বাচন করা যায়: Most Runs, Most Wickets, Highest Individual Score এবং Best Bowling.
- প্রতিটি category-তে সর্বোচ্চ ১০ জনের ranking দেখায়; সমান উইকেটে কম conceded runs এবং সমান highest score-এ বেশি career runs tie-breaker হিসেবে ব্যবহৃত হয়।
- কোনো category-তে record না থাকলে স্পষ্ট empty-state message দেখায়। Dropdown পরিবর্তন করলে leaderboard সঙ্গে সঙ্গে update হয়।
- Ranking কেবল এই feature চালুর পর থেকে local device-এ জমা player aggregates-এর ওপর নির্ভরশীল; এটি official/global leaderboard নয় এবং cloud sync নেই।

## Player Career Profile — 2026-12-13
- SCORECARD-এ Player Career Profile panel যোগ হয়েছে; dropdown থেকে local lifetime player records-এ থাকা যেকোনো খেলোয়াড় নির্বাচন করা যায়।
- Profile-এ batting innings, runs, highest score, batting average, strike rate, fours, sixes এবং dismissals দেখায়।
- Bowling profile-এ appearances, wickets, runs conceded, bowling average, bowling strike rate, economy এবং best bowling figures দেখায়।
- কোনো player record না থাকলে empty-state message দেখায়; profile data একই device-এর `ecricket_lifetime_stats` localStorage aggregate থেকে আসে।
- এটি পরিসংখ্যানভিত্তিক profile, biography বা verified real-world player data নয়; পুরোনো ম্যাচের aggregate backfill করা হয় না এবং cloud sync নেই।


## Player Form & Match-by-Match History — 2026-12-13
- Player Career Profile now includes a Recent Player Form panel using the latest five saved match records in which the selected player batted or bowled.
- The form panel summarizes batting runs and wickets, and shows newest-first batting outcomes / bowling figures.
- Added Player Match-by-Match History with match mode, team, date, batting score/balls/dismissal and bowling wickets/runs/balls.
- This view uses the device's existing recent-match log (maximum 10 matches); it is not a full lifetime ball-by-ball archive.
- Player form and match history refresh when a different profile player is selected.

## Lifetime Match Archive & Season Statistics — 2026-12-13
- Added a separate device-local `ecricket_match_archive` store that keeps completed match records beyond the 10-entry Recent Match History limit.
- On first use, existing recent-match entries are copied into the archive as a one-time migration; future completed matches are added to both archive and capped recent history.
- Player Career Profile Recent Form and Match-by-Match History now read from the full local archive rather than only the latest 10 records.
- Added Season Statistics for the current calendar year: matches, wins, losses, ties, total runs, highest score and win rate.
- Archive remains local to this device/browser storage. It cannot recover match records that were already discarded before this feature was introduced; clearing app/site data removes it. No cloud sync or global season table.


## Season Player Statistics & Awards — 2026-12-13
- SCORECARD-এ চলতি calendar year-এর archive থেকে Season Player Statistics ও Awards panel যোগ হয়েছে।
- Season player table-এ সর্বোচ্চ ১০ জনের রান, উইকেট ও highest score দেখায়।
- Season awards হিসেবে Orange Cap (most runs), Purple Cap (most wickets), Highest Individual Score এবং Best Bowling Figures নির্ধারণ হয়।
- সমান উইকেটে কম conceded runs এবং সমান best bowling wickets-এ কম runs tie-breaker হিসেবে ব্যবহৃত হয়; Orange Cap-এ সমান রান হলে বেশি highest score tie-breaker।
- Awards ও table সম্পূর্ণ device-local archived match snapshots-এর ওপর নির্ভরশীল; এটি official tournament award বা online/global ranking নয়। Opponent innings/bowling data অনুপস্থিত থাকলে awards শুধু উপলভ্য player snapshots থেকে হিসাব হয়।


## সর্বশেষ আপডেট — Game Data Backup & Restore
- SCORECARD-এর নিচে Game Data Backup & Restore বিভাগ যোগ করা হয়েছে।
- `CREATE BACKUP` চাপলে `wc_` এবং `ecricket_` prefix-এর LocalStorage ডেটা versioned JSON হিসেবে তৈরি হয়।
- `COPY BACKUP` দিয়ে JSON কপি করা যায়; Clipboard API না থাকলে টেক্সট select করে দেওয়া হয়।
- Restore-এর জন্য JSON পেস্ট করে `RESTORE BACKUP` চাপতে হয়; app/version/schema ও প্রতিটি data value যাচাইয়ের পর confirmation নেয়।
- Restore কেবল e Cricket-এর নির্দিষ্ট storage key-গুলো প্রতিস্থাপন করে; অন্য app/site key অক্ষত থাকে। ব্যর্থ write হলে আগের key value ফিরিয়ে দেওয়ার rollback আছে।
- ব্যাকআপটি ব্যবহারকারীর নিজের কাছে রাখতে হবে; এটি cloud sync নয় এবং Android app uninstall/ডেটা clear হওয়ার আগেই export করা উচিত।
- যাচাই: JavaScript syntax check পাস; Node smoke test-এ export, restore, unrelated key preservation এবং invalid backup rejection পাস।

## Bowling Physics Update — 2026-12-13
- Delivery physics-এ batter-এর কাছে পৌঁছানোর আগে pitch bounce যোগ হয়েছে; ball এখন সরাসরি একই উচ্চতায় batter-এর দিকে যায় না।
- Fast, normal ও spin delivery-তে bounce-এর পর আলাদা vertical response রাখা হয়েছে; spin delivery-তে সামান্য lateral turn যোগ হয়।
- প্রতিটি নতুন delivery-তে bounce state reset হয়, ফলে একই বল বারবার bounce trigger করে না।
- এটি arcade-style simplified bounce model; বাস্তব ball tracking, seam condition, pitch wear বা calibrated real-world physics এখনো নেই।
- যাচাই: inline JavaScript `node --check` পাস; তিন delivery type-এর physics smoke test-এ bounce trigger হয়েছে এবং ball batter-end zone-এ পৌঁছেছে।

## সর্বশেষ আপডেট — Batting Shot Controls
- ম্যাচ স্ক্রিনে Shot Direction নির্বাচন: Straight, Off Side, Leg Side, Cover ও Pull।
- Shot Type নির্বাচন: Loft বা Ground।
- নির্বাচিত দিক অনুযায়ী বলের horizontal launch direction বদলায়; Ground shot নিচু trajectory নেয় এবং Loft shot বেশি vertical lift পায়।
- HUD-এ নির্বাচিত shot style/direction দেখায়।
- এটি arcade prototype control; বাস্তব ব্যাটের angle, ball tracking বা সম্পূর্ণ ক্রিকেট shot physics নয়।

## সর্বশেষ আপডেট — Bat Swing Animation (2026-12-13)
- Batting shot নেওয়ার সময় ব্যাট এখন তাৎক্ষণিক কোণে লাফ না দিয়ে সময়-নির্ভর Swing Animation করে।
- Straight, Off Side, Leg Side, Cover ও Pull direction অনুযায়ী আলাদা swing angle ব্যবহার করে।
- Loft ও Ground shot-এ ব্যাটের swing tilt আলাদা; DEFEND-এ ছোট defensive movement হয়।
- Timing/shot quality অনুযায়ী swing duration সামান্য পরিবর্তিত হয় এবং animation শেষে bat idle অবস্থায় ফিরে আসে।
- এটি Three.js-এ procedural arcade animation; motion-captured বা বাস্তব ব্যাটিং biomechanics নয়।
- JavaScript syntax check ও swing-control smoke assertions পাস করেছে।

## Progress save — Batter Footwork & Contact Animation (2026-12-13)
- Batter model-এর দুই পায়ের reference সংরক্ষণ করে শট অনুযায়ী procedural footwork animation যোগ করা হয়েছে।
- Straight, Off Side, Leg Side, Cover ও Pull shot-এ আলাদা lateral step; Loft ও Ground shot-এ সামান্য আলাদা সামনে-পেছনের movement হয়।
- Defensive shot-এ ছোট defensive step ব্যবহার করা হয়।
- Shot নেওয়ার পর batter-এর body-তে সংক্ষিপ্ত contact pulse animation হয়, যাতে bat-ball contact-এর মুহূর্ত আরও স্পষ্ট লাগে।
- Animation শেষে batter crease-এর default অবস্থানে ফিরে আসে; নতুন delivery/reset-এ footwork ও contact state পরিষ্কার হয়।
- এটি procedural arcade animation; বাস্তব biomechanics বা motion-capture নয়।

## সর্বশেষ আপডেট — Bowler Run-up & Release Animation (2026-12-13)
- বোলার ডেলিভারির সময় রান-আপ নিয়ে রিলিজ পয়েন্টের দিকে এগোয়।
- রান-আপে দুই পায়ের পর্যায়ক্রমিক stride এবং দুই হাতের pumping animation যুক্ত হয়েছে।
- রান-আপ শেষে সংক্ষিপ্ত bowling-arm release/follow-through animation হয়।
- ডেলিভারি reset হলে বোলার home position-এ ফিরে যায় এবং হাত-পায়ের pose reset হয়।
- এটি procedural arcade animation; বাস্তব motion capture বা পূর্ণ biomechanical bowling simulation নয়।

## সর্বশেষ আপডেট — Pace & Spin Bowling Action Variations (2026-12-13)
- Fast, normal ও spin delivery-র জন্য আলাদা run-up duration, stride rhythm এবং arm action amplitude যোগ হয়েছে।
- Pace bowler-এর run-up দ্রুত ও arm action তুলনামূলক শক্তিশালী; spin bowler-এর run-up ধীর, stride ছোট এবং release action আলাদা।
- Delivery variation label যোগ হয়েছে: pace-এ Yorker, Hard Length ও Slower Ball; spin-এ Flighted, Arm Ball ও Turning Delivery; normal-এ Good Length, Full Length ও Back of a Length।
- Variation অনুযায়ী বলের প্রাথমিক গতি সামান্য বদলায় এবং HUD-এ delivery type ও variation দেখায়।
- এটি procedural arcade variation; line/length selection, বাস্তব wrist/finger spin, seam movement বা পূর্ণ bowling physics নয়।
- যাচাই: inline JavaScript syntax check, source assertions ও ZIP integrity check পাস করেছে।

## সর্বশেষ আপডেট — Bowling Line & Length Control (2026-12-13)
- ম্যাচ HUD-এ Bowling Line নির্বাচন যোগ হয়েছে: Middle, Off Stump, Leg Stump ও Wide Off। নির্বাচিত line অনুযায়ী বলের initial horizontal lane বদলায়।
- Bowling Length নির্বাচন যোগ হয়েছে: Yorker, Full, Good Length ও Short। Length অনুযায়ী বলের initial height, downward response ও forward speed সামান্য বদলায়; ফলে pitch bounce-এর জায়গা ও batter-এর কাছে আসার আচরণে পার্থক্য হয়।
- HUD-এ bowler type, selected line, selected length এবং delivery variation একসঙ্গে দেখায়।
- Batter-এর shot direction ও delivery line-এর মধ্যে mismatch হলে contact quality সামান্য কমে; যেমন Wide Off line-এ Leg/Pull shot বা Leg Stump line-এ Off/Cover shot কঠিন হয়।
- এটি simplified arcade control; বাস্তব pitch map, crease legality, calibrated ball tracking বা সম্পূর্ণ cricket physics নয়।
- যাচাই: inline JavaScript `node --check` পাস; Bowling Line/Length selector, চারটি line mapping, চারটি length profile, HUD label ও shot-line fit-এর source smoke assertions পাস; ZIP integrity check পাস।


## সর্বশেষ আপডেট — Leave Ball, Defensive Technique ও Timing Window (2026-12-13)
- Match HUD-এ LEAVE কন্ট্রোল যোগ হয়েছে। নির্বাচিত Line/Length অনুযায়ী বল ছেড়ে দিলে সাধারণত Dot Ball; স্টাম্পের লাইনে বা Yorker হলে সরলীকৃত Bowled ঝুঁকি থাকে। Free Hit-এ Leave থেকে Bowled হয় না।
- DEFEND-এ ডিফেন্সিভ সেফটি ফ্যাক্টর যোগ হয়েছে; ডিফেন্সিভ মিসে Bowled/LBW/Stumping ঝুঁকি কমে। Good/Full Length-এ Defensive Fit সামান্য ভালো।
- Fast, Spin, Normal, Slower Ball, Flighted, Short ও Yorker অনুযায়ী Timing Window আলাদা হয়; ফলে একই ইনপুটে সব ডেলিভারির Timing Difficulty এক নয়।
- Leave, Defensive এবং Shot outcomes এখনো Arcade Simulation; পূর্ণ ক্রিকেট Laws/ball tracking নয়।

## Umpire Decision Log (2026-12-13)
- SCORECARD-এ নতুন Umpire Decisions প্যানেল যোগ হয়েছে।
- Caught, caught behind, bowled, LBW, stumped ও run out dismissal-এ OUT সিদ্ধান্তের লগ সংরক্ষণ হয়; সফল Leave-এ NOT OUT লগ হয়।
- লগে over/ball, batter এবং সিদ্ধান্তের সংক্ষিপ্ত কারণ দেখা যায়; সর্বশেষ ২০টি সিদ্ধান্ত রাখা হয়।
- নতুন ম্যাচ শুরু হলে সিদ্ধান্তের লগ reset হয়।
- এটি সিদ্ধান্তের ইতিহাস দেখায়; বাস্তব DRS, ball tracking বা third-umpire review নয়।

## Simplified DRS Review Simulation (2026-12-13)
- SCORECARD-এর Umpire Decisions অংশে `REVIEW LAST OUT` যোগ হয়েছে।
- প্রতিটি OUT decision-এর সঙ্গে delivery type, line, length ও dismissal kind snapshot রাখা হয়।
- LBW review-তে wide-off/leg line হলে simulated NOT OUT, yorker হলে Umpire's Call simulation দেখায়; caught dismissal-এ edge/camera data না থাকায় inconclusive দেখায়।
- Review result decision history-তে যুক্ত থাকে এবং একই dismissal দ্বিতীয়বার review করা যায় না।
- এটি কেবল saved delivery profile-ভিত্তিক educational/arcade simulation; প্রকৃত ball tracking, UltraEdge/Snickometer বা DRS নয়। Review ম্যাচের score বা wicket পরিবর্তন করে না।


## সর্বশেষ আপডেট — Live Ball Trajectory & Pitch Map (2026-12-13)
- ম্যাচ HUD-এ compact top-view Pitch Map যোগ হয়েছে। Delivery চলার সময় বলের X/Z অবস্থান থেকে trajectory trail আঁকা হয়; pitch bounce-এর স্থান আলাদা marker দিয়ে দেখায়।
- বর্তমান বলের অবস্থান এবং আনুমানিক visual height HUD-এ দেখায়; delivery reset হলে map trail পরিষ্কার হয়।
- এটি in-game world coordinates-ভিত্তিক visual aid; calibrated Hawk-Eye, 3D ball tracking বা DRS-grade trajectory measurement নয়।
- যাচাই: inline JavaScript syntax check, pitch map/trajectory source assertions ও ZIP integrity check করা হয়েছে।

## সর্বশেষ আপডেট — Camera Modes & Boundary Detection (2026-12-13)
- ম্যাচ স্ক্রিনে Camera Mode toggle যোগ হয়েছে: Broadcast, Ball Follow ও Fielding Focus। ক্যামেরা target position মসৃণভাবে interpolate করে; delivery চলাকালে Ball Follow বলের পেছন থেকে অনুসরণ করে এবং shot-এর পরে Fielding Focus নিকটতম fielder ও বলকে frame-এ রাখার চেষ্টা করে।
- Shot-এর বল মাঠের boundary radius (44 game-world units) অতিক্রম করলে boundary event resolve হয়। বল boundary পার হওয়ার সময় যথেষ্ট উঁচুতে থাকলে ৬, অন্যথায় ৪ রান দেওয়া হয়; batter/bowler figures ও legal-ball count আপডেট হয়।
- Boundary resolve হলে delayed fielding callback আর দ্বিতীয়বার runs যোগ করতে পারে না; delivery reset ও over check একবারই চলে।
- এটি game-world distance ও ball height-ভিত্তিক arcade boundary approximation; বাস্তব stadium boundary geometry, broadcast camera direction বা calibrated tracking নয়।
- যাচাই: inline JavaScript `node --check` পাস; camera button/তিন mode, smooth interpolation, boundary radius, ৪/৬ outcome ও duplicate-resolution guard-এর source smoke assertions পাস; ZIP integrity check পাস।


## সর্বশেষ আপডেট — Crowd Animation & Boundary Fielder Dive (2026-12-13)
- স্টেডিয়ামের দর্শক মডেলগুলোতে হালকা procedural idle motion যোগ হয়েছে; চার/ছক্কা boundary resolve হলে প্রায় ২.১ সেকেন্ডের synchronized cheer animation চলে।
- শটের বল boundary rope-এর কাছে গেলে নিকটতম fielder যথেষ্ট কাছে থাকলে শেষ মুহূর্তের dive animation চেষ্টা করে; শরীর ও হাতের pose অল্প সময়ের জন্য পরিবর্তিত হয়।
- Fielder reset-এ dive-এর vertical offset ও arm pose-ও পরিষ্কার হয়, যাতে পরের delivery-তে আগের animation pose থেকে না শুরু হয়।
- এগুলো lightweight procedural crowd/fielding animation; individual crowd AI, বাস্তব boundary save physics বা motion capture নয়।
- যাচাই: inline JavaScript syntax check, crowd/cheer/dive/reset source assertions ও ZIP integrity check পাস।

## Progress save — Shot Replay Camera
- Match HUD-এ `REPLAY LAST SHOT` বাটন যোগ হয়েছে; প্রথম সম্পন্ন shot-এর আগে এটি disabled থাকে।
- Batter shot/defensive contact-এর পর বলের world-coordinate position ধারাবাহিকভাবে capture হয়; delivery reset হওয়ার সময় সর্বশেষ পর্যাপ্ত sample replay buffer-এ রাখা হয়।
- Replay চাপলে আলাদা highlight ball দিয়ে saved trajectory আবার চালানো হয় এবং camera smoothভাবে replay ball-কে follow করে; replay শেষে camera স্বাভাবিক selected mode-এ ফিরে যায়।
- নতুন shot সম্পন্ন হলে আগের replay buffer নতুন trajectory দিয়ে প্রতিস্থাপিত হয়। Replay live DRS বা persistent match recording নয়; এটি একই session-এর সাম্প্রতিক shot-এর visual playback।
- JavaScript module passes `node --check`; source smoke assertions এবং ZIP integrity check passed.


## সর্বশেষ আপডেট — Wicket Replay, Slow Motion ও Celebration (2026-12-13)
- Match HUD-এ `REPLAY LAST WICKET` যোগ হয়েছে। প্রতিটি delivery-র ball position sample থেকে dismissal হলে সর্বশেষ wicket trajectory আলাদা replay buffer-এ রাখা হয়; বাটনে চাপলে সেই বলের পথ আবার দেখা যায়।
- `REPLAY SPEED` toggle দিয়ে replay 1× অথবা 0.35× slow motion-এ চালানো যায়; shot ও wicket replay উভয়ের ক্ষেত্রেই একই speed control কাজ করে।
- Wicket record হওয়ার সময় stadium crowd cheer animation trigger হয়; replay সম্পন্ন হলে highlight ball hide হয় এবং camera স্বাভাবিক selected mode-এ ফিরে আসে।
- এটি একই session-এর sampled game-world trajectory playback; persistent video, বাস্তব slow-motion footage, DRS বা ball-tracking measurement নয়।
- যাচাই: inline JavaScript syntax check, wicket replay buffer/button, slow-motion speed multiplier, wicket cheer ও replay completion source smoke tests এবং ZIP integrity check পাস।

## সর্বশেষ আপডেট — Wicket Celebration & Player Reactions (2026-12-13)
- Wicket record হলে প্রায় ১.৫৫ সেকেন্ডের procedural celebration চালু হয়: bowler দুই হাত তুলে উদযাপন করে, কয়েকজন কাছের fielder হাত তুলে প্রতিক্রিয়া দেখায় এবং batter-এর শরীর/কাঁধে সংক্ষিপ্ত disappointed reaction দেখা যায়।
- Celebration animation-এর সময়সীমা delivery reset-এর পরও চলতে পারে; animation শেষ হলে bowler, fielder ও batter-এর arm/body pose স্বাভাবিক অবস্থায় ফেরে। Crowd cheer-এর বিদ্যমান animation-ও wicket-এর সঙ্গে চালু হয়।
- এটি low-poly model-এ procedural pose animation; individual player emotion, team-specific celebration choreography বা motion capture নয়।
- যাচাই: inline JavaScript `node --check` পাস; wicket trigger, celebration timer, bowler/fielder/batter pose এবং pose reset-এর source smoke assertions পাস; ZIP integrity check পাস।


## সর্বশেষ আপডেট — Batter Walk-off, New Batter Entrance ও Match Presentation (2026-12-13)
- Wicket পড়লে dismissed batter-এর মডেল crease থেকে পাশের দিকে হেঁটে সরে যায়; এরপর একই batting slot-এ পরবর্তী batter-এর পরিচয় HUD-এ সক্রিয় হয় এবং মডেলটি crease-এর বাইরে থেকে হেঁটে striker position-এ প্রবেশ করে।
- New-batter entrance চলাকালে BOWL input সাময়িকভাবে বন্ধ থাকে; animation শেষে current batter-এর নামসহ READY HUD message দেখায়। Match start/new match-এর বিদ্যমান player entrance animation অক্ষত রাখা হয়েছে।
- Wicket transition চলাকালে delivery reset যেন batter-কে সঙ্গে সঙ্গে crease-এ teleport না করে, সে জন্য reset-position guard যোগ হয়েছে।
- এটি বর্তমান prototype-এর batter identity progression-এর সঙ্গে যুক্ত procedural walk-off/entrance; আলাদা 3D player model, broadcast cutscene বা motion capture নয়।
- যাচাই: inline JavaScript syntax check, wicket transition state, walk-off/entrance animation, input guard ও reset-position guard smoke tests এবং ZIP integrity check পাস।

## সর্বশেষ আপডেট — Match Toss Ceremony Presentation (2026-12-13)
- Splash screen-এর START MATCH চাপলে সরাসরি মাঠে না গিয়ে coin toss presentation শুরু হয়; coin CSS animation-এর মাধ্যমে ঘোরে এবং random toss result-এ নির্বাচিত জাতীয় দল অথবা Opposition XI-এর জয়ের ঘোষণা দেখায়।
- Toss result দেখানোর পর CONTINUE TO MATCH চাপলে আগের player entrance animation-সহ ম্যাচ শুরু হয়।
- সীমাবদ্ধতা স্পষ্টভাবে UI-তে জানানো হয়েছে: বর্তমান ১-ওভারের practice prototype-এ toss ফলাফল কেবল presentation; toss winner/decision এখনো batting-first innings বা gameplay rules পরিবর্তন করে না।
- যাচাই: inline JavaScript `node --check` পাস; toss UI, animation, random winner, practice-mode disclosure, continue gate এবং player entrance preservation-এর ৬টি source smoke assertion পাস। ZIP integrity check করা হয়েছে।


## 2026-12-13 Update — Practice Match Length Selection
- Splash screen-এ Practice Match Length selector যোগ করা হয়েছে: 1, 2 অথবা 5 overs।
- Practice Mode-এ নির্বাচিত overs অনুযায়ী legal delivery limit যথাক্রমে 6, 12 বা 30 বল। Wide ও No-ball আগের নিয়মেই legal ball হিসেবে গণনা হয় না।
- 2 wickets হলে overs শেষ হওয়ার আগেই innings শেষ হবে।
- NEW MATCH চাপলে নির্বাচিত format আবার প্রয়োগ হবে।
- Career ও International Tournament ম্যাচের বর্তমান 1-over নিয়ম অপরিবর্তিত রাখা হয়েছে; এই selector শুধু Practice Mode-এর জন্য।
- সীমাবদ্ধতা: এটি এখনও এক ইনিংসের batting practice; opponent chase আগের মতো simulated, পূর্ণ দুই-ইনিংস playable match নয়।


## Progress save — Extended Practice Match Formats (2026-12-13)
- Practice Match Length selector now offers 1, 2, 5, 10 and 20 overs (T20).
- Practice innings legal-ball limit follows the selected overs (up to 120 legal balls); existing wide/no-ball handling and 2-wicket innings limit remain in effect.
- Career and International Tournament matches remain at their existing one-over prototype limit.
- This does not add a playable second innings: the opponent chase remains simulated locally.

## সর্বশেষ আপডেট — ১৩ ডিসেম্বর ২০২৬: Practice Innings Progress HUD ও Format Preference
- Practice Match-এর নির্বাচিত ওভার এখন `ecricket_practice_overs` LocalStorage key-তে সংরক্ষিত হয়; অ্যাপ পুনরায় খুললেও সর্বশেষ 1/2/5/10/20 ওভার নির্বাচন ফিরে আসে।
- Match HUD-এ Innings Progress bar, শতাংশভিত্তিক অগ্রগতি এবং সম্পন্ন/বাকি Legal Ball সংখ্যা যোগ করা হয়েছে।
- Career ও International ম্যাচে বিদ্যমান ১ ওভারের সীমাই progress display-তে ব্যবহৃত হয়।
- Wide ও No-ball যেহেতু Legal Ball নয়, তাই progress bar-এ সেগুলো গণনা হয় না।
- এটি UI ও local preference উন্নয়ন; পূর্ণ দুই ইনিংসের playable match বা cloud sync নয়।

## Match Result Summary Enhancement (2026-12-13)
- Match Result screen now shows the user's innings score, overs and run rate, target, and the simulated opposition score, overs and run rate, followed by the result margin.
- The simulated chase uses a clearly labelled estimated ball count; it is still not a playable second innings or ball-by-ball opponent simulation.
- New match archive entries also retain legal balls, overs, and both innings' run rates/overs where available. Existing archive entries remain readable.
- Inline JavaScript syntax and source smoke assertions passed; ZIP integrity verified.


## Match Format Archive & Season Breakdown (2026-12-13)
- New match archive entries now store the selected format (`formatOvers`) and readable label (`formatLabel`, e.g. T20, 5 OVERS). Career/International records are labelled as 1-over matches.
- Recent Match History now displays the match format beside mode/team/date. Older saved records remain compatible through a fallback label.
- Season Statistics now includes counts for T20, 10-over and 5-over practice matches based on archived format metadata.
- This is archive/statistics metadata only; the opponent chase remains simulated and no full two-innings playable mode has been added.

## Target Chase HUD Calculation Fix — 2026-12-13
- Target HUD-এর Required Run Rate (RRR) গণনায় আগে ৬ বলকে অবশিষ্ট সময় ধরা হতো; এখন নির্বাচিত Practice Match-এর মোট Legal Ball Limit থেকে ইতোমধ্যে খেলা Legal Ball বাদ দিয়ে প্রকৃত অবশিষ্ট বল গণনা করা হয়।
- ফলে ১, ২, ৫, ১০ ও ২০ ওভারের ফরম্যাটে RRR হিসাব একই সূত্রে সঠিকভাবে স্কেল হয়; Career/International-এর ১ ওভারের সীমাও বহাল থাকে।
- Target chase HUD-এ এখন Target, RRR, প্রয়োজনীয় রান এবং অবশিষ্ট Legal Ball একসঙ্গে দেখায়; বল শেষ হলে “Innings complete” দেখায়।
- এটি HUD গণনার সংশোধন; Opposition-এর দ্বিতীয় ইনিংস এখনো সিমুলেটেড, playable নয়।
- Inline JavaScript syntax check, targeted source assertions এবং ZIP integrity check পাস করেছে।

## 2026-12-13 — Practice Format Preview ও Validation
- Splash screen-এ Practice Match Length selector-এর নিচে live format preview যোগ হয়েছে।
- 1/2/5/10/20 overs নির্বাচন করলে সঙ্গে সঙ্গে format label, total overs, legal-ball limit এবং maximum 2 wickets দেখায়।
- Preview-টি `aria-live="polite"` হওয়ায় assistive technology-তেও পরিবর্তন ঘোষণা করা যায়।
- অ্যাপ চালুর সময় সংরক্ষিত valid overs selection restore হয়; selector পরিবর্তনে localStorage-এ সংরক্ষণ ও preview refresh হয়।
- Match start এবং NEW MATCH—দুই জায়গাতেই overs value allowlist দিয়ে validate করা হয়; অচেনা value এলে 1 over fallback।
- এটি Match Settings UX/validation উন্নয়ন; দ্বিতীয় ইনিংসের opponent chase এখনো simulated, playable নয়।


## 2026-12-13 — Live Match HUD Format Label
- Live match HUD-এর overs display-তে এখন selected format label দেখায়: T20, 10 OVERS, 5 OVERS ইত্যাদি।
- একই লাইনে বর্তমান over.ball এবং মোট overs (যেমন `T20 · 3.2 / 20 overs`) দেখায়; Career/International-এর জন্য `1 OVER` label থাকে।
- এটি বিদ্যমান innings legal-ball limit-এর ওপর ভিত্তি করে; scoring rules বা innings limit পরিবর্তন করে না।

## 2026-12-13 — Match Result Boundary & Extras Summary
- Match Result presentation now includes the batting innings total fours, total sixes, and extras split into wides and no-balls.
- Match archive entries now persist `totalFours`, `totalSixes`, and `totalExtras` for new matches; existing historical entries remain compatible because these fields are optional.
- Counts are derived from the saved batter innings figures and the existing extras counters; they do not alter score, ball, wicket, or result calculations.
- Validation: inline JavaScript syntax check passed; eight targeted source assertions passed; ZIP integrity passed.

## 2026-12-13 — Innings Completion Reason in Match Result & Archive
- Match Result now states why the user batting innings ended: `ALL OUT (2 wickets)` when the prototype's two-wicket limit is reached, otherwise `OVERS COMPLETED`.
- The result also displays the number of legal balls used in the innings.
- New Match Archive entries persist `inningsEndReason`; older records remain compatible because the field is optional and has a safe fallback.
- This clarifies the existing one-innings batting practice result; it does not add a playable second innings. Opposition chase remains simulated.
- Validation: inline JavaScript syntax check, eight targeted source assertions, and ZIP integrity check passed.

## সর্বশেষ আপডেট — Over-by-Over Summary (2026-12-13)
- SCORECARD-এ নতুন Over-by-Over Summary যোগ হয়েছে।
- প্রতিটি Legal Ball-এর ফলাফল (ডট, রান, চার, ছয়, উইকেট) ও Wide/No-ball আলাদা delivery entry হিসেবে লগ হয়।
- প্রতি ওভারের delivery sequence এবং ওই ওভারে মোট রান দেখা যায়।
- Practice, Career ও International ম্যাচ শুরু হলে নতুন over log reset হয়; নতুন ম্যাচের মধ্যে scorecard খুলে summary দেখা যায়।
- এটি বর্তমান এক ইনিংসের delivery log; পূর্ণ দুই ইনিংস বা প্রতিপক্ষের playable bowling gameplay নয়।

## 2026-12-13 · Over Summary Detail Update
- Over-by-Over Summary now shows each over's total runs and wickets, legal-ball count, and extras total in addition to the delivery sequence.
- Legal deliveries and non-legal wides/no-balls are explicitly tagged in the log; wicket events are now stored as wicket events rather than only a display label.
- No-ball vs wide labels are recorded from the delivery call path, removing the previous inference based on counting existing log entries.
- This is still a batting-innings scorecard enhancement; the opponent chase remains simulated and is not a playable second innings.


## 2026-12-13 · Over Summary Cumulative Score
- Over-by-Over Summary now displays the cumulative innings score and wickets at the end of each logged over (for example, `Score after over: 42/1`).
- The running total is calculated in delivery-log order from the runs and wicket flags already stored for each over, including extras. Existing per-over runs, wickets, legal balls, extras, and delivery sequence remain visible.
- This is a scorecard presentation enhancement; it does not change match scoring or add a playable second innings.
- Validation: inline JavaScript syntax check, eight targeted source assertions, and ZIP integrity check passed.


## 2026-12-13 · Scorecard Innings Summary Enhancement
- The SCORECARD summary now shows the active match format, innings run rate, and total team boundaries (fours and sixes) alongside total score, wickets, overs, and wides/no-balls.
- Boundary totals are aggregated from the existing batter innings figures; run rate uses legal balls faced by the innings. No scoring, dismissal, or match-result logic was changed.
- Career and International summaries are labelled `1 OVER`; Practice uses its selected 1/2/5/10/20-over format.

## Match Archive Detail Update (2026-12-13)
- Completed-match archive now preserves Fall of Wickets entries and completed/current partnership summaries.
- Recent Match History displays a compact count of saved wickets/partnerships under each match.
- Older match records remain compatible; missing detail arrays safely display a neutral fallback.
- These are archived batting-innings details from the existing one-innings prototype; they do not add a playable second innings.


## 2026-12-13 · Match Archive বিস্তারিত প্রদর্শন
- Recent Match History-তে এখন শুধু Fall of Wickets ও Partnership-এর সংখ্যা নয়, প্রতিটি উইকেটের স্কোর/ব্যাটার/আউটের ধরন এবং প্রতিটি Partnership-এর রান/বল/শেষ হওয়া বা not-out অবস্থা সরাসরি দেখা যায়।
- পুরোনো রেকর্ডে এই arrays না থাকলে fallback text দেখায়; নিরাপদে optional data পড়া হয়।
- এটি archive presentation উন্নয়ন; স্কোরিং, wicket বা match outcome logic পরিবর্তন করা হয়নি।

## 2026-12-13 · Match Archive Result Filter
- SCORECARD-এর Recent Match History-তে All Results, Wins, Losses ও Ties ফিল্টার যোগ করা হয়েছে।
- ফিল্টারটি শুধু সর্বশেষ ১০টি নয়, সম্পূর্ণ local Match Archive থেকে সর্বশেষ ২০টি matching record দেখায়।
- ফিল্টার বদলালে স্কোরকার্ডের অন্যান্য পরিসংখ্যান অক্ষত রেখে Match History পুনরায় render হয়।
- কোনো ফলাফল না মিললে পরিষ্কার empty-state বার্তা দেখায়; পুরোনো archive format অপরিবর্তিত থাকে।
- ডেটা device-local; cloud sync বা online account history নয়।

## 2026-12-13 · Match Archive Over-by-Over Log
- Completed-match archive now stores an over-by-over batting innings summary, including delivery sequence labels, runs, wickets, legal-ball count, extras and cumulative score.
- Recent Match History displays the saved over log alongside Fall of Wickets and Partnerships for newly completed matches.
- Existing records without `overSummaries` remain compatible and continue to show the available details.
- This preserves the first innings already played; it does not simulate or implement a playable opponent innings.

## 2026-12-13 · Simulated Opposition Chase Over Summary
- Match result data now includes an over-by-over summary for the simulated opposition chase: runs, wickets, legal balls, and cumulative score.
- Recent Match History labels this separately as `SIMULATED OPPOSITION OVER LOG`, so it is not confused with the user's actual ball-by-ball innings log.
- The generated over totals reconcile to the simulated opponent's final score, wickets, and chase-ball count; older archive entries without this optional field remain compatible.
- This remains a presentation of simulated results, not a playable second innings or real ball-by-ball opposition simulation.

### 2026-12-13 — Simulated Opposition Over Log: cumulative run rate
- Simulated opposition chase-এর প্রতিটি ওভারের রেকর্ডে cumulative legal-ball count এবং cumulative run rate (`RR`) যোগ করা হয়েছে।
- Recent Match History-এর `SIMULATED OPPOSITION OVER LOG`-এ এখন প্রতি ওভারের শেষে score/wickets-এর পাশাপাশি cumulative RR-ও দেখা যায়।
- শেষ ওভারের cumulative balls, run rate ও final score-কে innings-এর মোট ফলাফলের সঙ্গে reconcile করা হয়েছে; আগের archive record-এ RR না থাকলে `—` দেখাবে।
- এটি কেবল simulated chase-এর presentation/statistics; দ্বিতীয় ইনিংস এখনো playable নয়।

## 2026-12-13 — Chase Required Run Rate
- Match Result now displays the simulated chase's Required Run Rate (RRR), calculated from the target and the simulated legal-ball duration.
- The RRR is saved with each newly completed match in the full local Match Archive and shown in Recent Match History before the clearly labelled simulated opposition over log.
- Older archive entries without this optional field remain compatible; no prior records are rewritten.
- This is a presentation/statistics improvement to the simulated chase, not playable second-innings gameplay. No APK/AAB or cloud sync is included.


## 2026-12-13 — Simulated Chase Progress Detail
- Simulated opposition over summaries now also store runs required and balls remaining after each over, plus the corresponding required run rate (RRR) while balls remain.
- Recent Match History displays this chase progress alongside cumulative score and run rate. The final over correctly shows zero balls remaining and an unavailable RRR (`—`); legacy records without these optional fields remain supported.
- This is descriptive data for the existing simulated chase, not playable second-innings gameplay.

## সর্বশেষ আপডেট — ১৩ ডিসেম্বর ২০২৬: Chase Progress Indicator
- Simulated Opposition Over Log-এ প্রতিটি ওভারের শেষে Target-এর কত শতাংশ রান অর্জিত হয়েছে তা `progress %` হিসেবে দেখানো হয়।
- অগ্রগতি ১০০%-এ সীমাবদ্ধ; শেষ ওভারের reconciliation-এও progress পুনর্গণনা করা হয়।
- পুরোনো ম্যাচ রেকর্ডে এই ঐচ্ছিক field না থাকলে UI-তে `—` দেখায়।
- এটি কেবল simulated chase-এর সারাংশ; playable second innings নয়।

## 2026-12-13 — Simulated Chase Status Labels
- প্রতিপক্ষের simulated chase over summary-তে প্রতিটি ওভারের শেষে chase status যোগ করা হয়েছে: `CHASE IN PROGRESS`, `TARGET REACHED`, `MATCH TIED`, অথবা `CHASE FALLS SHORT`।
- Recent Match History-এর simulated opposition over log-এ score/RR/RRR/progress-এর সঙ্গে status-ও দেখা যায়। শেষ ওভারের reconciliation-এ status চূড়ান্ত score ও target থেকে পুনর্গণনা করা হয়।
- এটি simulated chase-এর বর্ণনামূলক status; দ্বিতীয় ইনিংস এখনো playable নয়।


## 2026-12-13 — Match Archive Target Snapshot
- Completed-match archive now stores the exact chase target as a dedicated `target` field, alongside the simulated opposition score and chase metrics.
- Recent Match History explicitly displays `TARGET` for each record, so the target remains clear even when viewing older records (fallback: first-innings score + 1).
- This is an archive clarity improvement only; match result and chase simulation logic are unchanged.


## Match History Mode Filter (2026-12-13)
- Recent Match History now has a second filter for Practice, MY CAREER, and International matches.
- The mode filter combines with the existing result filter (Wins, Losses, Ties, or All Results).
- Filtering still reads the full local match archive and shows up to the latest 20 matching records.
- Existing archived records remain compatible; this is a display-only improvement and does not change match results or scoring.


### Recent Match History — Team Filter (2026-12-13)
- Added a dynamic Team filter populated from teams present in the full local match archive.
- Team filter combines with existing Result and Game Mode filters; up to the latest 20 matching records are shown.
- Team list is refreshed from archived records while preserving the current selection when still available.
- Empty-state message now refers to the combined selected filters.
- Existing archive format and match scoring logic are unchanged.


### Season Player Statistics উন্নয়ন (13 December 2026)
- Season Player Table-এ এখন প্রতিটি খেলোয়াড়ের Runs, Wickets, Highest Score-এর পাশাপাশি Batting Average, Batting Strike Rate, Bowling Average এবং Bowling Economy দেখানো হয়।
- Average হিসাবের ক্ষেত্রে আউট হওয়া ইনিংস গণনা করা হয়; অপরাজিত ইনিংস batting average-এর denominator-এ যোগ হয় না।
- Bowling average = conceded runs / wickets; economy = conceded runs × 6 / legal balls। প্রযোজ্য ডেটা না থাকলে `—` দেখায়।
- এটি বিদ্যমান local match archive-এর ডেটা ব্যবহার করে; পুরোনো রেকর্ডও সমর্থিত।


## Season Awards — Joint Winners (13 December 2026)
- Season Player Awards now display all players tied on the award's primary criteria instead of silently selecting only the first sorted player.
- Orange Cap ties on total runs; Purple Cap ties on total wickets; Highest Individual Score ties on the top score; Best Bowling Figures ties on wickets and runs conceded.
- Multi-player outcomes are explicitly labelled JOINT AWARD. Existing season aggregation and leaderboard tie-break sorting remain unchanged.

### International Tournament Awards – cumulative performance (13 Dec 2026)
- Golden Bat now uses cumulative tournament runs, highest single-match score, and tournament strike rate across all recorded fixtures, instead of selecting only the highest-scoring single match.
- Golden Ball reports cumulative tournament wickets and the best single-match wicket haul.
- Player of the Tournament uses a cumulative impact score (2 points per run + 20 per wicket) and shows total runs, wickets, and matches played.
- Existing tournament match-history records are read as-is; missing/invalid numeric values safely count as zero. Bowling economy is not claimed because the tournament record does not store player-conceded runs.
- Validation: inline JavaScript syntax check passed; eight targeted source assertions passed; ZIP integrity passed.


### International Tournament Player Awards accuracy update (2026-12-13)
- Tournament match records now separately save the created MY CAREER player's own batting runs, balls faced, fours, and sixes from their batting-figure record.
- Golden Bat and the batting portion of Player of the Tournament now use the Career Player's individual batting figures, not the whole team's score (which may include other batters and extras).
- Golden Ball is explicitly marked NOT AVAILABLE because this Career tournament prototype does not record the Career Player's bowling figures. Team wickets are no longer misrepresented as the player's wickets.
- Older tournament records without individual batting fields are treated as unavailable rather than guessed from team totals.
- This is a data-accuracy correction; the mode still does not provide a complete leaderboard across all national teams or full player bowling statistics.

## Progress save — International Tournament batting average & milestones (2026-12-13)
- MY CAREER-এর প্রতিটি নতুন International Tournament ম্যাচে Career Player-এর dismissal status (`not out` বা dismissal kind) সংরক্ষণ করা হয়।
- Golden Bat এবং Player of the Tournament summary-তে tournament batting average যোগ হয়েছে; not-out innings average-এর denominator-এ ধরা হয় না।
- ৫০ বা তার বেশি রানের ইনিংসের সংখ্যা এবং duck (০ রান) সংখ্যাও দেখানো হয়।
- পুরোনো tournament records-এ dismissal status না থাকলে batting average `—` দেখায়; অসম্পূর্ণ পুরোনো তথ্য দিয়ে বিভ্রান্তিকর average তৈরি করা হয় না।
- এটি শুধু MY CAREER খেলোয়াড়ের ব্যক্তিগত tournament batting summary; সব দলের খেলোয়াড়ের তুলনামূলক leaderboard নয়। Bowling awards এখনও unavailable, কারণ International Career mode-এ Career Player-এর bowling figures রেকর্ড হয় না।

## International Tournament — verified individual bowling award data (2026-12-13)
- নতুন MY CAREER tournament match record-এ Career Player-এর নামে প্রকৃত bowling-figure entry থাকলে আলাদাভাবে bowling runs, balls, wickets এবং recorded flag সংরক্ষণ করা হয়। অন্য কোনো bowler বা দলের wickets-কে Career Player-এর নামে ধরা হয় না।
- Golden Ball এখন কেবল এমন ব্যক্তিগত bowling records থাকলেই Career Player-কে winner দেখায়; সঙ্গে cumulative wickets, bowling average ও economy দেখায়। ব্যক্তিগত bowling record না থাকলে স্পষ্টভাবে NOT AVAILABLE থাকে।
- Player of the Tournament summary-তে verified individual wickets যুক্ত হয়, যদি এমন bowling record থাকে; না থাকলে batting-only impact হিসেবে চিহ্নিত থাকে।
- পুরোনো tournament records-এ individual bowling data নেই বলে সেগুলো থেকে bowling performance অনুমান করা হয় না।
- Validation: inline JavaScript syntax check, targeted source assertions এবং ZIP integrity check সম্পন্ন।

### International Tournament — Career Player Form Panel (2026-12-13)
- International Tournament panel now shows a persistent Career Player tournament form section with each recorded fixture, opponent, stage, individual batting runs/balls/strike rate, and dismissal status.
- The section includes cumulative individual tournament runs, batting average (only when dismissal data supports it), strike rate, and verified bowling wickets/average/economy when individual bowling records exist.
- Bowling remains explicitly unavailable for appearances without a verified individual bowling entry; simulated team/opponent wickets are not assigned to the Career Player.
- This is the MY CAREER player's own tournament form, not a leaderboard for all players across the 20 teams. Other teams' results remain simulated.

### International Tournament Batting Milestones (2026-12-13)
- Career Player Tournament Awards/Form now count 30+ innings, 50+ innings, centuries, not-outs, and ducks from the player's own match records.
- Golden Bat and Player of the Tournament details include these milestones; the Career Player Form summary shows the same milestone counts.
- Batting average continues to exclude not-out innings and remains unavailable when dismissal data is incomplete or no dismissals exist.
- These are local MY CAREER player records only; other teams' player leaderboards are not yet implemented.

### International Tournament Scorecard ও Bowling Figures উন্নয়ন (১৩ ডিসেম্বর ২০২৬)
- Group Points Table-এ Tie, Runs For (RF), Runs Against (RA) কলাম যোগ করা হয়েছে; আগের Played/Wins/Losses/Points/NRR-ও রাখা হয়েছে। এতে পয়েন্ট ও NRR-এর পাশাপাশি দলগুলোর রান-ভিত্তিক পারফরম্যান্স তুলনা করা যায়।
- Golden Ball-এর ব্যক্তিগত Bowling Summary-তে এখন সেরা ম্যাচের Bowling Figures (উইকেট/রান এবং বল) দেখায়; সমান উইকেটে কম রান দেওয়া ম্যাচকে সেরা ধরা হয়।
- Career Player Tournament Form-এ Bowling Strike Rate যোগ হয়েছে; কেবল যাচাইকৃত ব্যক্তিগত Bowling Records থেকেই হিসাব হয়।
- পুরোনো রেকর্ডে অনুপস্থিত ব্যক্তিগত Bowling Data অনুমান করে তৈরি করা হয় না।


## 2026-12-13 update — Tournament Qualification Table
- International Tournament Group Table now ranks teams by points, then NRR, then runs scored as a further display tie-break.
- Rows in the current top-two positions are visually highlighted; the player's own team row is bold.
- Added a current group-position panel showing rank and whether the team is currently in the qualification zone, outside the top two, qualified after group completion, or eliminated.
- Qualification-zone wording is explicitly provisional until all group fixtures are complete; it does not claim mathematical qualification early.
- This is presentation based on the existing simulated group results and simplified NRR model; it does not add real-world team/player data or online play.

## International Tournament Knockout Bracket UI (13 Dec 2026)
- Added a dedicated **KNOCKOUT BRACKET · YOUR TEAM PATH** panel to the International Tournament screen.
- Shows Quarter-final, Semi-final, and Final as separate progression cards, with the player's team, known opponent, score/result, or upcoming status.
- Highlights the currently active stage and distinguishes stages whose fixture/opponent is not yet determined.
- The panel is explicitly scoped to the user's team path; it does not imply that every other knockout fixture or opponent result is fully simulated/tracked.
- This is a presentation improvement over the existing single-team progression model, not a full tournament-wide bracket engine.


## 2026-12-13 — Champions Trophy Knockout Format Correction
- ICC Champions Trophy (8-team, two groups of four) now advances the top two from each group directly to the Semi-Finals; it no longer inserts an incorrect Quarter-Final stage.
- The MY CAREER knockout bracket now shows Semi-Final and Final only for Champions Trophy, while 20-team World Cup formats retain Quarter-Final, Semi-Final, and Final.
- Cross-group opponent selection remains a simplified simulated placeholder; full tournament-wide qualification tables and knockout results for other teams are not yet implemented.
- JavaScript syntax, targeted source assertions, and ZIP integrity were checked for this update.


## International Tournament Ranking Consistency Update (2026-12-13)
- Group table display and qualification-position calculation now share one deterministic ranking comparator: points, then NRR, then runs scored, then team name as a final stable tie-break.
- This fixes a mismatch where the visible table could rank a team by runs scored while qualification logic ignored that tie-break.
- This is a standings consistency fix; simulated fixtures and simplified NRR remain unchanged.


## International Tournament Cross-Group Qualification Update (2026-12-13)
- Tournament creation now builds and stores a standings table for every group, not only the user's group. Non-user group fixtures are simulated to completion using the existing simplified score model.
- The user's group retains playable fixtures against the other teams; its non-user-vs-non-user matches remain pre-simulated.
- After group completion, the user's knockout opponent is selected from the paired group standings: group winner faces the paired group's runner-up, and group runner-up faces the paired group's winner. Group ranking uses the shared points/NRR/runs/team-name comparator.
- Group A/B and C/D are paired for the 20-team World Cup formats; the two Champions Trophy groups are paired for direct Semi-Final qualification.
- UI now clarifies that other group standings are simulated and other teams' knockout match results are not fully tracked. This is still a local prototype, not a full tournament-wide playable simulation.
- Validation: inline JavaScript syntax check, source assertions, and isolated ranking tie-break tests passed; ZIP archive integrity passed.

## 2026-12-13 — Knockout opponent simulation refinement
- Quarter-Final জিতলে Semi-Final-এর প্রতিপক্ষ এখন আর যেকোনো অবশিষ্ট দল থেকে নেওয়া হয় না; paired group-এর অন্য Quarter-Final-এর দুই qualifier থেকে একটি simulated winner নির্ধারিত হয়।
- Semi-Final জিতলে Final-এর প্রতিপক্ষ opposite half-এর qualifier-দের simulated Semi-Final থেকে নির্ধারিত হয়।
- Simulated knockout result ও score tournament save data-তে `simulatedKnockoutResults` হিসেবে রাখা হয়, যাতে প্রতিপক্ষ নির্বাচনের ভিত্তি trace করা যায়।
- সীমাবদ্ধতা: এগুলো এখনো simulated fixtures; অন্য দলগুলোর সম্পূর্ণ playable ম্যাচ বা পূর্ণ tournament-wide live bracket নয়।

## International Tournament Knockout Results Centre (2026-12-13)
- Added a Knockout Results Centre to the MY CAREER International Tournament panel.
- It combines persisted simulated cross-bracket knockout results with the user's own completed Quarter-Final / Semi-Final / Final fixtures, sorted by tournament stage.
- Each row labels its source (`SIMULATED` or `YOUR MATCH`), teams, score, and known winner; missing scores/winners are not invented.
- When the Career Player wins the tournament, the panel displays the recorded champion. If the tournament ends without a champion on this career path, it reports the tournament result without inventing one.
- Scope remains limited: this is a results ledger for recorded cross-bracket simulations and the user's own knockout path, not a complete playable bracket for every team's knockout matches. Other groups and cross-bracket matches remain simulated; no online multiplayer, cloud sync, or APK/AAB build is included.

### International Tournament Final Outcome (13 Dec 2026)
- Corrected the Career Tournament final-loss path: when the Career Player loses the Final, the opponent is recorded as Tournament Champion and the player's team as Runner-up.
- Knockout Results Centre now displays both Champion and Runner-up when known.
- A tied Final is explicitly recorded as `FINAL TIED`; it does not falsely award the title because a playable Super Over is not implemented yet.
- Quarter-Final/Semi-Final elimination flow remains unchanged.
- This remains a local prototype; cross-bracket opponent matches are simulated and not a full tournament-wide playable competition.


## International Tournament Honours Archive (2026-12-13)
- International Tournament completion now writes one idempotent career honours record to the existing Trophy Cabinet for Champion, Runner-up, or Final Tied outcomes.
- Records include competition, season, champion/runner-up where known, outcome label, and the Career Player's tournament runs/wickets. A stable record key prevents duplicate entries if the result handler is called again.
- The cabinet is now labelled Trophy & Honours Cabinet and can display non-champion outcomes as well as trophies; legacy domestic trophy entries remain readable.
- A tied Final remains explicitly unresolved: no Champion is invented and no Super Over is simulated or playable yet.
- Validation: inline JavaScript syntax check, source assertions, isolated outcome/idempotency tests, and ZIP integrity check passed.

### Domestic League Trophy Cabinet উন্নয়ন (2026-12-13)
- Domestic League Final জিতলে Champion ও Runner-up—দুই দলই সংরক্ষিত হয়।
- ফাইনালে হারলেও Career Trophy & Honours Cabinet-এ Runner-up রেকর্ড যোগ হয়।
- প্রতিটি Domestic League season-এর জন্য `DOMESTIC:` record key দিয়ে duplicate entry প্রতিরোধ করা হয়।
- জয়ী হলে আগের মতো 100 Career XP দেওয়া হয়; Runner-up হলে অতিরিক্ত XP দেওয়া হয় না।

### Season Archive Year Selector (2026-12-13)
- SCORECARD-এর Season Statistics ও Season Player Awards এখন একই year selector ব্যবহার করে।
- Match Archive-এ যে বছরগুলোর ম্যাচ আছে, সেগুলো dropdown-এ নতুন বছর থেকে পুরোনো বছরের ক্রমে দেখায়; কোনো ম্যাচ না থাকলে বর্তমান বছর দেখায়।
- বছর পরিবর্তন করলে নির্বাচিত বছরের matches, wins/losses/ties, runs, win rate, format counts, Orange/Purple Cap এবং player table একসঙ্গে আপডেট হয়।
- ডেটা আগের মতোই device-local Match Archive থেকে আসে; পুরোনো বা মুছে যাওয়া ম্যাচ পুনরুদ্ধার করে না।

### MY CAREER Season Records (2026-12-13)
- Career Profile-এ Career Season Records panel যোগ হয়েছে; নতুন বছর থেকে পুরোনো বছরের ক্রমে প্রতি বছরের ম্যাচের সারাংশ দেখায়।
- প্রতি সম্পন্ন Career/International career match-এ বছরভিত্তিক ম্যাচ, রান, সর্বোচ্চ স্কোর, জয়/হার/টাই এবং অর্জিত XP যোগ হয়।
- Win rate সংশ্লিষ্ট বছরের জয় ও ম্যাচসংখ্যা থেকে গণনা হয়; পুরোনো save-এ season history না থাকলে কোনো অতীতের পরিসংখ্যান অনুমান করে তৈরি করা হয় না।
- Season records `wc_my_career`-এর সঙ্গে device-local ভাবে save হয় এবং Career Profile পুনরায় render হলে দেখা যায়।

### MY CAREER All-Time Player Career Leaderboard (13 Dec 2026)
- SCORECARD-এর Player Records Leaderboard-কে All-Time Player Career Leaderboard হিসেবে সম্প্রসারণ করা হয়েছে।
- নতুন ক্যাটাগরি: Most Batting Appearances, Best Batting Average এবং Most Sixes; আগের Most Runs, Most Wickets, Highest Individual Score ও Best Bowling বজায় আছে।
- Batting average runs/dismissals থেকে হিসাব হয়; dismissal শূন্য হলে average leaderboard-এ অন্তর্ভুক্ত হয় না, যাতে অসীম/ভুল গড় দেখানো না হয়।
- সব রেকর্ড completed match-এর device-local lifetime player stats থেকে আসে; এটি global বা online leaderboard নয়।

## MY CAREER Player Profile — Career Milestones & Awards (2026-12-13)
- Player Career Profile now shows personal bests: highest individual score, best recorded bowling figures, and career sixes.
- Career run milestones display at 25, 50, 100, 500, and 1,000 runs when achieved.
- Performance Awards History lists the player's recorded Player of the Match awards (up to the latest 10), with date, match mode, and award detail.
- These displays are derived from the existing device-local lifetime player totals and full Match Archive; no historical awards are fabricated and no separate duplicate archive is created.
- Data remains local to the device; archive availability limits what can be shown.

## সর্বশেষ আপডেট — ১৩ ডিসেম্বর ২০২৬: Career Hall of Fame
- SCORECARD-এ `CAREER HALL OF FAME · ALL-TIME RECORD HOLDERS` প্যানেল যোগ হয়েছে।
- সাতটি রেকর্ড বিভাগ: Run Machine (মোট রান), Wicket King (মোট উইকেট), Highest Individual Score, Most Sixes, Most Appearances, Best Batting Average এবং Best Bowling।
- প্রতিটি বিভাগে সর্বোচ্চ রেকর্ডধারী দেখায়; একই মান ও টাই-ব্রেকের ফল সমান হলে JOINT RECORD হিসেবে একাধিক খেলোয়াড় দেখায়।
- Best Bowling-এ বেশি উইকেট, তারপর কম রানকে অগ্রাধিকার দেওয়া হয়। Batting Average-এ অন্তত একটি dismissal না থাকলে খেলোয়াড় যোগ্য নয়।
- ডেটা কেবল এই ডিভাইসের completed-match lifetime archive থেকে আসে; এটি global/online leaderboard নয়।
- যাচাই: JavaScript syntax check PASS; ৮টি targeted source assertion PASS।


## Progress save — MY CAREER Retirement & Legacy Preservation
- MY CAREER Player Profile-এ `RETIRE PLAYER & PRESERVE LEGACY` action যোগ করা হয়েছে; স্থায়ী অবসরের আগে confirmation চায়।
- অবসরের সময় তারিখ, নাম, দেশ, role, matches, runs, wickets, highest score, XP, level, OVR এবং trophy count-এর snapshot `retirementRecord`-এ সংরক্ষিত হয়।
- Retired status এবং legacy Career Profile-এ দেখায়; মূল career stats, season history ও trophy cabinet মুছে যায় না।
- অবসরপ্রাপ্ত খেলোয়াড়ের জন্য নতুন career match, national squad join, auction, Domestic League এবং International Tournament entry/play বন্ধ করা হয়েছে।
- এটি local-device retirement workflow; একাধিক career slot বা retired player-কে নতুন slot-এ পুনরায় তৈরি করার ব্যবস্থা এখনো নেই।


## সর্বশেষ আপডেট — ২০২৬-১২-১৩: Multiple Career Slots & Retired Legacy Archive
- MY CAREER-এ সর্বোচ্চ ৩টি আলাদা Career Slot যোগ করা হয়েছে।
- Slot selector থেকে Active ও Retired career নির্বাচন করা যায়; সর্বশেষ নির্বাচিত Slot localStorage-এ থাকে।
- বর্তমান খেলোয়াড় Retire করার পর নতুন Slot তৈরি করা যায়; সক্রিয় Career থাকলে নতুন Slot তৈরি বন্ধ থাকে।
- পুরোনো `wc_my_career` single-career save স্বয়ংক্রিয়ভাবে প্রথম Slot-এ migrate হয়; পুরোনো Career stats/season/trophy data অপরিবর্তিত থাকে।
- National squad-এ Career Player-এর Slot ID সংরক্ষিত হয়, যাতে আলাদা Slot-এর খেলোয়াড় একই দলে থাকলেও একে অপরের জায়গা না নেয়।
- এটি একই ডিভাইসের local save; slot sync/cloud backup নয়।

## Retired Legends Hall of Fame & Legacy Comparison (2026-12-13)
- MY CAREER-এ আলাদা Retired Legends Hall of Fame Gallery যোগ হয়েছে। সর্বোচ্চ তিনটি Career Slot-এর retired player-দের সংরক্ষিত retirement snapshot থেকে নাম, দেশ, role, ম্যাচ, রান, উইকেট, সর্বোচ্চ স্কোর, OVR, Trophy count ও retirement date দেখায়।
- Gallery-র dropdown থেকে retired legend নির্বাচন করে বর্তমান selected career-এর সঙ্গে Matches, Runs, Wickets, Highest Score, Career XP, OVR ও Trophy count তুলনা করা যায়।
- পুরোনো retirement snapshot না থাকলে slot-এর সংরক্ষিত career data fallback হিসেবে ব্যবহৃত হয়; কোনো পরিসংখ্যান অনুমান করে যোগ করা হয় না।
- এটি device-local comparison; global leaderboard বা cloud sharing নয়।

## Annual Awards Ceremony & Season MVP (2026-12-13)
- SCORECARD-এ নির্বাচিত Season Year অনুযায়ী Annual Awards Ceremony panel যোগ হয়েছে।
- Season MVP award points: প্রতি রান ১, প্রতি উইকেট ২০, Player of the Match award ২৫। এটি গেমের নিজস্ব স্বচ্ছ scoring formula, কোনো official cricket award নয়।
- MVP-এর পাশাপাশি runner-up, Most Player of the Match Awards, Most Season Runs এবং Most Season Wickets দেখায়; সমান হলে JOINT WINNERS।
- সব তথ্য বিদ্যমান device-local Full Match Archive-এর player/bowling performances ও POTM রেকর্ড থেকে গণনা হয়; পুরোনো অনুপস্থিত তথ্য বানানো হয় না।
- Season Year Selector বদলালে Season Awards ও Annual Awards Ceremony একসঙ্গে refresh হয়।

## Season MVP Trophy Collection & Player Awards Cabinet (2026-12-13)
- Annual Awards Ceremony-তে All-Time Season Trophy & Player Awards Cabinet যোগ হয়েছে; Match Archive-এ থাকা প্রতিটি বছরের জন্য Season MVP, MVP Runner-up, Most Player of the Match, Most Season Runs এবং Most Season Wickets-এর রেকর্ড পুনর্গঠন করে দেখায়।
- Player Awards Collection-এ একাধিক season-এ পুরস্কার পাওয়া খেলোয়াড়দের মোট award count এবং কোন কোন বছরে কোন award পেয়েছে তা দেখায়।
- Season-by-Season Award History-তে বছর, award category, player এবং সংশ্লিষ্ট performance detail দেখায়; একই ফল JOINT WINNER হিসেবে সংরক্ষিত/প্রদর্শিত হয়।
- MVP-এর আগের ইন-গেম formula অপরিবর্তিত: প্রতি রান ১, প্রতি উইকেট ২০, Player of the Match ২৫ পয়েন্ট।
- Cabinet আলাদা duplicate state তৈরি না করে Full Match Archive থেকে হিসাব করে; ফলে archive-এর বাইরে হারানো পুরোনো তথ্য ফিরিয়ে আনা যায় না। এটি device-local, global/online award ranking নয়।
- যাচাই: inline JavaScript syntax check এবং ৯টি targeted source assertion PASS; ZIP integrity check PASS.

## সর্বশেষ আপডেট — Annual Awards Ceremony Presentation (2026-12-13)
- SCORECARD-এর Annual Awards Ceremony-কে আরও পূর্ণাঙ্গ presentation cards-এ উন্নত করা হয়েছে।
- Player of the Year / Season MVP: আগের স্বচ্ছ in-game formula (প্রতি রান ১, প্রতি উইকেট ২০, Player of the Match প্রতি ২৫) বজায়; সমান পয়েন্টে JOINT WINNERS এবং পরের কম স্কোরধারীকে runner-up দেখায়।
- Best Batter / Orange Cap: সর্বোচ্চ season runs; সমান রান হলে higher individual score tie-breaker; joint winner সমর্থিত।
- Best Bowler / Purple Cap: সর্বোচ্চ wickets; সমান wickets হলে lower economy, তারপর fewer runs conceded; সমান ফল হলে joint winner।
- পুরস্কারগুলো নির্বাচিত Season Year অনুযায়ী Full Match Archive থেকে গণনা হয় এবং স্পষ্টভাবে in-game honours হিসেবে চিহ্নিত; official cricket awards নয়।
- Validation: Node JavaScript syntax check passed; targeted source assertions passed; ZIP integrity check passed.


## সর্বশেষ আপডেট — Awards Presentation Replay & Season History (2026-12-13)
- SCORECARD Annual Awards Ceremony-তে `PLAY AWARDS PRESENTATION` control যোগ হয়েছে; চাপলে Player of the Year, Best Batter ও Best Bowler award cards ধারাবাহিক staggered reveal animation-এ উপস্থাপিত হয়; replay করা যায়।
- একই প্যানেলে Match Archive-এ থাকা বছরগুলোর Season Awards History shortcuts যোগ হয়েছে; প্রতিটি বাটনে ওই বছরের archived match count দেখা যায় এবং নির্বাচন করলে shared Season Year Selector ও সংশ্লিষ্ট awards refresh হয়।
- কোনো season-এর award data অনুপস্থিত হলে placeholder winner তৈরি হয় না; history কেবল archive-এ থাকা বছর দেখায়।
- Validation: inline JavaScript syntax check, targeted source assertions এবং ZIP integrity check চালানো হয়েছে।

## Match Day Result Ceremony (2026-12-13)
- Match result screen now uses a staged presentation reveal for the result title, score details, and Player of the Match.
- Player of the Match name and detail are read from the just-saved local match-history record; no award is fabricated when none exists.
- Added REPLAY PRESENTATION control so the user can replay the result reveal without changing match data or rewards.
- Explicitly labels the opposition chase as simulated in this prototype.
- This is a UI presentation effect, not a rendered broadcast/video sequence or tournament-final gameplay.


## Stadium Intro & Match Day Team Presentation (2026-12-13)
- Toss ceremony complete করে match শুরু করলে full-screen Stadium Intro overlay দেখায়: e Cricket branding, MATCH DAY, selected team name এবং WELCOME TO THE STADIUM।
- Team name HTML-sensitive characters escape/remove করে presentation-এ বসানো হয়; overlay accessible status/live region হিসেবেও চিহ্নিত।
- Intro fade-in/fade-out শেষে existing 3D batter/bowler entrance শুরু হয়; intro চলাকালে BOWL control disabled থাকে, ফলে presentation-এর সময় delivery শুরু হয় না।
- এটি lightweight UI presentation animation; real broadcast footage, crowd audio বা আলাদা cinematic 3D camera sequence নয়।
- Validation: Node inline JavaScript syntax check passed; targeted source assertions passed; ZIP integrity check passed।

## International Tournament Championship Trophy Ceremony (2026-12-13)
- MY CAREER International Tournament panel-এ tournament completed হলে আলাদা Championship Trophy Ceremony presentation card দেখায়। Champion, Runner-up, Final Tied এবং অন্য campaign exit-এর জন্য saved result অনুযায়ী আলাদা heading/icon/message দেখায়।
- Trophy, headline, champion/runner-up details ও outcome note staggered reveal animation-এ আসে; `REPLAY TROPHY CEREMONY` control দিয়ে আবার চালানো যায়।
- Ceremony-র নাম ও ফলাফল বিদ্যমান tournament state থেকে নেওয়া হয়; final tied হলে স্পষ্টভাবে NO CHAMPION DECLARED দেখায় এবং Super Over অনুপস্থিতির কথা জানায়। কোনো winner বা score বানিয়ে যোগ করা হয় না।
- এটি UI presentation animation; playable Super Over, live opponent final, broadcast footage বা crowd audio নয়।

## International Tournament Super Over (2026-12-13)
- International Final tied হলে tournament আর সঙ্গে সঙ্গে `FINAL TIED` হিসেবে শেষ হয় না; `PLAY SUPER OVER` action unlock হয়।
- User একই batting controls দিয়ে একটি playable 1-over Super Over innings খেলেন (৬ legal balls বা ২ wickets)।
- Opponent-এর Super Over reply এখনো simulated; UI ও history-তে তা স্পষ্টভাবে `SIMULATED` হিসেবে চিহ্নিত।
- Tie থাকলে পরের Super Over round unlock হয়; tie-breaker চলতে থাকে যতক্ষণ না round winner পাওয়া যায়।
- Super Over round history, user score, simulated opponent score ও result tournament save-এ থাকে; winner/runner-up এবং trophy cabinet ফল অনুযায়ী update হয়।
- Super Over আলাদা career match, XP, contract match বা match reward হিসেবে গণনা হয় না।
- এটি পূর্ণ দুই-দলের playable Super Over নয়; opponent innings simulation, এবং Super Over-এর সম্পূর্ণ scorecard/fielding এখনও সীমিত।

## International Super Over Innings Scorecard (2026-12-13)
- প্রতিটি Super Over round শেষে batting innings-এর সংক্ষিপ্ত scorecard tournament save-এ সংরক্ষিত হয়: team total, wickets, overs/legal balls, batter-wise runs/balls/4s/6s/dismissal, total boundaries এবং wides/no-balls extras।
- Knockout Results Centre-এর Super Over History-তে round অনুযায়ী এই scorecard দেখা যায়; আগের round-এর তথ্য পরের round শুরু করলে মুছে যায় না।
- Opponent score এখনো simulated; opponent-এর batter/bowler breakdown বা bowling figures নেই। পুরোনো Super Over history-তে নতুন বিস্তারিত field না থাকলে UI নিরাপদ fallback দেখায়।
- Validation: inline JavaScript syntax check, targeted source assertions এবং ZIP integrity check চালানো হয়েছে।


## Progress save — Super Over opponent scorecard (2026-12-13)
- Super Over-এর প্রতিপক্ষের simulated innings এখন score/wickets/overs এবং দুইটি batter-row সহ tournament history-তে সংরক্ষণ করে।
- ব্যবহারকারীর দলের bowling-কে simulated summary হিসেবে runs ও wickets-সহ দেখায়; এটি বাস্তব playable bowling innings বা ball-by-ball simulation নয়।
- Knockout Results Centre-এ opponent batting ও bowling-এর simulated breakdown দেখায়; পুরোনো save-এ এই fields না থাকলেও আগের history render হয়।


## Super Over Run Rate & Result Margin (2026-12-13)
- প্রতিটি Super Over round-এ উভয় দলের run rate এবং ফলের margin tournament history-তে সংরক্ষিত হয়।
- Knockout Results Centre-এ দুই দলের score/wicket/over-এর সঙ্গে run rate ও margin দেখায়; পুরোনো save-এর জন্য fallback আছে।
- Opponent innings এবং তার run rate এখনও simulated summary; এটি বল-বাই-বল playable innings নয়।


## Super Over-এর নিজের দলের বোলারভিত্তিক হিসাব (2026-12-13)
- প্রতিটি Super Over round-এ নিজের দলের বোলারদের নাম, বল, ওভার, দেওয়া রান, উইকেট ও economy rate সংরক্ষণ করা হয়।
- Knockout Results Centre-এ বোলারভিত্তিক হিসাব দেখা যায়; পুরোনো Save Data-তে এই field না থাকলে UI কোনো ভাঙন ছাড়াই আগের সারাংশ দেখায়।
- এটি একই Super Over-এ সংগৃহীত স্থানীয় bowling figures; প্রতিপক্ষের innings এখনও simulated।


## Super Over Round Performance Recognition (2026-12-13)
- প্রতিটি Super Over round শেষে নিজের দলের সেরা batting contribution-কে runs, sixes ও fours-এর ভিত্তিতে শনাক্ত করে round performance হিসেবে সংরক্ষণ করা হয়।
- Batter পাওয়া না গেলে নিজের দলের bowling figures থেকে wickets, economy ও conceded runs-এর ভিত্তিতে সেরা বোলার দেখানো হয়।
- Knockout Results Centre-এ round-wise performance recognition দেখা যায়; পুরোনো save-এ award field না থাকলেও history rendering সচল থাকে।
- এটি round-level statistical recognition, আনুষ্ঠানিক ICC Player of the Match award নয়।


## Super Over Round Series Summary (2026-12-13)
- Knockout Results Centre-এর Super Over History-তে এখন সব round-এর সারসংক্ষেপ দেখা যায়: মোট round, round win, round loss ও tied round-এর সংখ্যা।
- Super Over চলমান থাকলে পরবর্তী round নম্বর দেখায়; শেষ হলে SUPER OVER COMPLETE দেখায়।
- সারাংশ tournament-এর সংরক্ষিত round history থেকে তৈরি হয়; পুরোনো save-এ history না থাকলে অংশটি দেখায় না।


## Progress save — Super Over opponent innings (2026-12-15)
- প্রতিপক্ষের Super Over reply এখন random total নয়; সর্বোচ্চ ৬টি legal delivery ও ২ উইকেটের সীমায় ball-by-ball simulation চালায়।
- প্রতিটি বলের ফল (ডট, রান, চার, ছয়, উইকেট), ব্যাটারের বল/রান/বাউন্ডারি এবং উইকেট পড়লে পরের ব্যাটারের স্ট্রাইক সংরক্ষণ করা হয়।
- লক্ষ্য ছাড়িয়ে গেলে ছয় বলের আগেই chase শেষ হয়; নইলে ৬ বল বা ২ উইকেটে ইনিংস শেষ হয়।
- Knockout Results Centre-এ opponent ball sequence এবং TARGET REACHED / INNINGS COMPLETE লেবেল দেখায়। পুরোনো tournament save-এ নতুন ball log না থাকলেও আগের display fallback কাজ করে।
- সীমাবদ্ধতা: প্রতিপক্ষের ইনিংস এখনও simulation; ব্যবহারকারী প্রতিপক্ষের ব্যাটিং নিজে খেলেন না। Extras/বোলারভিত্তিক opponent bowling এখনো এই reply simulation-এ নেই।


## Super Over opponent extras & delivery count (2026-12-15)
- প্রতিপক্ষের simulated reply-তে এখন Wide ও No-ball extras যোগ হতে পারে; এগুলো স্কোরে যোগ হলেও legal ball count বাড়ায় না।
- Simulated No-ball-এর পরের বলকে simplified free-hit হিসেবে ধরে wicket outcome বাতিল করা হয়।
- প্রতিটি রাউন্ডে opponent wides, no-balls এবং মোট delivery count history-তে সংরক্ষিত হয়; Knockout Results Centre-এ এগুলো দেখায়।
- runaway loop এড়াতে সর্বোচ্চ ১৮টি delivery attempt সীমা রাখা হয়েছে; ছয় legal ball, দুই wicket বা target chase হলে innings শেষ হয়।
- সীমাবদ্ধতা: এটি opponent-এর simulated innings; পূর্ণ আইন/DRS বা user-playable bowling control নয়।


## Super Over wicket types & opponent bowling summary (2026-12-15)
- প্রতিপক্ষের simulated Super Over-এ wicket হলে এখন dismissal type Bowled, Caught, LBW অথবা Run out হিসেবে নির্ধারিত ও ball log-এ সংরক্ষিত হয়।
- Knockout Results Centre-এ dismissal type অনুযায়ী breakdown দেখা যায়।
- প্রতিপক্ষের innings-এর বিপরীতে নিজের দলের simulated bowling summary-তে legal overs, conceded runs, bowler-credited wickets, run outs এবং economy দেখায়। Run out-কে bowler wicket হিসেবে গণনা করা হয় না।
- সীমাবদ্ধতা: এটি এখনও simulated summary; নির্দিষ্ট বাস্তব বোলারের হাতে ball-by-ball playable bowling control নেই এবং wicket type-গুলো gameplay engine-এর পূর্ণ আইনভিত্তিক সিদ্ধান্ত নয়।


## Super Over opponent bowling card (2026-12-15)
- প্রতিপক্ষের simulated reply-এর জন্য এখন আলাদা এক-বোলারের bowling summary সংরক্ষিত হয়: legal overs, conceded runs, bowler-credited wickets, wides, no-balls ও economy।
- Knockout Results Centre-এ এই opponent bowler summary স্পষ্টভাবে SIMULATED হিসেবে দেখানো হয়।
- এটি একটি summary estimate; বাস্তব player identity/selection বা user-playable bowling innings নয়। পুরোনো tournament save-এ field না থাকলে আগের মতোই render হবে।


## Super Over aggregate match report (2026-12-15)
- Knockout Results Centre-এর Super Over History-তে এখন round history থেকে একটি aggregate Match Report তৈরি হয়।
- সব round মিলিয়ে দুই দলের মোট রান, উইকেট ও legal balls দেখায়।
- নিজের দলের মোট চার/ছয় এবং দুই দলের combined wides/no-balls দেখায়।
- Super Over চলমান থাকলে পরবর্তী round-এর অবস্থা দেখায়; নিষ্পত্তি হলে Champion/Runner-up ও tournament result দেখায়।
- রিপোর্টটি সংরক্ষিত round history থেকে derive হয়; নতুন আলাদা persistent field লাগে না এবং পুরোনো history-র optional field না থাকলেও zero fallback ব্যবহার করে।

## Super Over Series Player of the Match (2026-12-15)
- Tournament Final-এর Super Over series নিষ্পত্তি হলে সব completed Super Over round-এর batting ও user-team bowling figures একত্র করে একটি series Player of the Match নির্বাচন করা হয়।
- Batting impact score: runs, fours ও sixes; bowling impact score: bowler-credited wickets, legal balls ও conceded runs। Run out bowler wicket হিসেবে গণনা করা হয় না।
- নির্বাচিত খেলোয়াড়ের নাম, role ও সংক্ষিপ্ত performance Knockout Results Centre-এর Super Over Match Report-এ দেখায় এবং tournament save-এর সঙ্গে থাকে।
- এটি e Cricket-এর সরলীকৃত Super Over Series award; অফিসিয়াল ICC award বা পূর্ণ ম্যাচের সব খেলোয়াড়ের তুলনামূলক মূল্যায়ন নয়।


## Progress save — Final trophy ceremony award presentation (2026-12-15)
- International Tournament final trophy ceremony now includes the saved Super Over Series Player of the Match, role, performance detail, and number of Super Over rounds.
- Award is displayed only when the completed tournament save contains a recorded series award; no player or statistics are invented for older saves.
- Ceremony wording now accurately describes a tied final without claiming Super Over is unimplemented.
- JavaScript module syntax check, targeted source assertions, and ZIP integrity check completed.
- Limitation: the award is the simplified Super Over series award already calculated from user-team batting/bowling contributors; it is not an official tournament-wide award. Opponent innings remain simulated. No APK/AAB built.


## Tournament final awards ceremony presentation (2026-12-15)
- Championship Trophy Ceremony now presents the existing Golden Bat, Golden Ball and Player of the Tournament summary cards with each award's recorded Career Player statistics.
- The ceremony explicitly labels these as Career Player tournament records and explains that full player statistics for other teams are not available; it does not invent tournament-wide winners.
- The existing Super Over Series Player of the Match card remains separate. The replay animation now reveals the award cards along with the trophy ceremony.
- Older tournament saves remain compatible because the ceremony derives these cards from the existing `internationalAwards(t)` summary and its safe fallbacks.


## Tournament ceremony — match-by-match player report (2026-12-15)
- Championship Trophy Ceremony now includes a collapsible Career Player match-by-match tournament report.
- Each recorded tournament fixture shows stage/opponent, match result, team score/wickets/balls, the Career Player's batting runs/balls, and bowling wickets/runs when recorded.
- The report reads the existing `matchHistory` records and does not fabricate missing player or bowling figures; older saves without match history show a clear empty-state message.
- JavaScript module syntax check, targeted source assertions, and ZIP integrity check completed.
- Limitation: this is the created Career Player's own tournament match log, not a complete all-team player leaderboard. Opponent team performances remain simulated/incomplete; no APK/AAB built.


## Career Player tournament form, consistency & in-game rating (2026-12-15)
- International Tournament final awards now include a Career Player Form & Consistency summary derived from recorded tournament batting appearances: average runs per appearance, 20+ score frequency, best score, ducks and recorded bowling wickets per bowling appearance.
- Added an e Cricket Performance Rating out of 100 using a transparent in-game formula based on runs per appearance, 20+ scores, recorded wickets and boundaries; the displayed description explains the formula inputs.
- These are personal Career Player metrics only. They are not official ICC ratings or a ranking against all tournament players because complete statistics for other teams are not available. Missing bowling records are not fabricated; older saves use the available history and safe fallbacks.

## Tournament match impact rating (2026-12-15)
- Career Player-এর Tournament match-by-match report-এ এখন প্রতিটি ম্যাচের জন্য আলাদা e Cricket Impact Rating (০–১০০) দেখায়; হিসাব রান, উইকেট, চার/ছয় এবং ম্যাচের ফল থেকে হয়।
- Final awards panel-এ Tournament Performance Rating-এর পাশাপাশি গড় match impact-ও দেখায়।
- পুরোনো tournament save-এ Career Player-এর batting record থাকলে rating তা থেকে হিসাব হয়; অনুপস্থিত bowling data শূন্যের বেশি ধরে নেওয়া হয় না।
- এটি e Cricket-এর স্বচ্ছ, সরলীকৃত in-game metric; অফিসিয়াল ICC rating নয় এবং সব দলের খেলোয়াড়দের তুলনামূলক MVP ranking নয়।


## সর্বশেষ আপডেট — Season-to-Season Performance Comparison (2026-12-15)
- MY CAREER প্রোফাইলে Career Season Records-এর নিচে দুই সর্বশেষ ক্যালেন্ডার বছরের তুলনা যোগ করা হয়েছে।
- তুলনায় ম্যাচ, মোট রান, প্রতি ম্যাচে গড় রান, সর্বোচ্চ স্কোর, Win Rate এবং XP অন্তর্ভুক্ত।
- পরিবর্তন = সর্বশেষ রেকর্ডকৃত বছর minus তার আগের রেকর্ডকৃত বছর; আংশিক চলতি মৌসুমের ফল কম হতে পারে—UI-তে তা স্পষ্ট করা হয়েছে।
- অন্তত দুইটি পৃথক বছরে Career match record না থাকলে তুলনা তৈরি না করে প্রয়োজনীয় শর্তের বার্তা দেখায়। পুরোনো সেভে অনুপস্থিত মান শূন্য হিসেবে নিরাপদে গণনা করা হয়; নতুন কোনো পরিসংখ্যান কল্পনা করা হয় না।
- এটি স্থানীয় Career seasonHistory-র তুলনা; পূর্ণ বাস্তব-সময়ের/অনলাইন গ্লোবাল র‍্যাঙ্কিং নয়।

## সর্বশেষ আপডেট — MY CAREER Player Development Centre (2026-12-15)
- Career Profile-এ Career Player Development Centre যোগ হয়েছে।
- প্রতিটি সম্পন্ন Career Match-এর পর ১টি Training Credit পাওয়া যায়; এটি Game Points/Coins থেকে আলাদা এবং Career Slot-এ সংরক্ষিত থাকে।
- ১টি Credit খরচ করে Batting, Bowling বা Fielding +1; Fitness & Recovery +5 করা যায়।
- Skill ও OVR সর্বোচ্চ ৮৫, Fitness সর্বোচ্চ ১০০-তে সীমাবদ্ধ। Retired Career Player প্রশিক্ষণ নিতে পারে না।
- সর্বশেষ ২০টি Training Session-এর তারিখ ও Drill History দেখানো হয়; পুরোনো Career Save-এ Credit না থাকলে নিরাপদে ০ ধরা হয়।
- Career Player-এর Training পরিবর্তন National Squad-এ যুক্ত থাকলে স্বয়ংক্রিয়ভাবে Sync হয়।


## সর্বশেষ আপডেট — MY CAREER Skill Tree & Special Abilities (2026-12-15)
- Career Development Centre-এ Player Skill Tree যোগ হয়েছে।
- Career Level 2-এ Timing Specialist (+5% timing quality), Level 3-এ Power Hitter (+5% lofted shot quality), Level 5-এ Calm Finisher (+4% defensive shot quality) আনলক হয়।
- একসঙ্গে একটি Special Ability equip করা যায়; নির্বাচিত Ability শুধু MY CAREER batting-এ প্রযোজ্য।
- Career Player-এর Potential 55–90 সীমায় সংরক্ষিত; এটি training ceiling-এর তথ্য, Career OVR cap 85 অপরিবর্তিত।
- Ability unlock ও equip অবস্থা Career Save-এ থাকে; পুরোনো Save-এ default Potential 85 এবং কোনো Ability equip থাকে না।
- এগুলো সরলীকৃত গেমপ্লে বোনাস; বাস্তব খেলোয়াড়ের বৈশিষ্ট্য বা অফিসিয়াল রেটিং নয়।

## সর্বশেষ আপডেট — MY CAREER Role Development & Safe Hands (2026-12-15)
- Player Skill Tree-তে নতুন `SAFE HANDS` Fielding Ability যোগ হয়েছে; Career Level 4-এ unlock হয়। এটি equip করা থাকলে এবং Career Player-ই active/nearest fielder হলে catch chance-এ +0.10 যোগ হয় (সর্বোচ্চ catch chance 0.82)।
- Role Development Path থেকে Batter, Bowler বা All-rounder/Fielding focus নির্বাচন করা যায়। নির্বাচিত focus-এর সঙ্গে মিলে এমন Batting/Bowling/Fielding training-এ প্রতি credit-এ +2 skill; অন্য skill training-এ +1। OVR প্রতি training-এ সর্বোচ্চ +1 এবং Potential/Career cap মানা হয়।
- আগের এক-Ability-at-a-time equip নিয়ম বহাল। Training history-তে প্রকৃত skill gain লেখা হয়। পুরোনো Save-এ focus স্বয়ংক্রিয়ভাবে role অনুযায়ী default হয়; Safe Hands শুরুতে locked থাকে।
- Bowling focus বর্তমানে training progression-এ প্রভাব ফেলে; Career practice match নিজে batting-only হওয়ায় এটি সরাসরি bowling delivery simulation যোগ করে না।

## সর্বশেষ আপডেট — MY CAREER International Bowling Career Records (2026-12-15)
- Career Player আন্তর্জাতিক টুর্নামেন্ট ম্যাচে বোলিং করলে তার প্রকৃত bowling appearances, runs conceded, balls bowled এবং wickets আলাদা `careerBowlingStats` রেকর্ডে জমা হয়।
- MY CAREER Profile-এ Bowling Average ও Economy-সহ আলাদা International Career Bowling Records প্যানেল দেখায়; বোলিং রেকর্ড না থাকলে স্পষ্ট empty-state দেখায়।
- Season History-তে bowling appearances/runs/balls/wickets যোগ হয়। পুরোনো Save-এ নতুন ফিল্ড অনুপস্থিত থাকলে নিরাপদ default ব্যবহার হয়; batting/team wickets-এর পুরোনো কাউন্টার পরিবর্তন করা হয়নি।
- এটি International Tournament-এ Career Player-এর নামে সংরক্ষিত প্রকৃত bowling figures-এর সারাংশ; Career Practice এখনও batting-only এবং প্রতিপক্ষের chase simulation সরলীকৃত।

## সর্বশেষ আপডেট — MY CAREER Bowling Accuracy Challenge (2026-12-15)
- Career Player Development Centre-এ ৬ বলের Bowling Accuracy Challenge যোগ হয়েছে। প্রতিটি বলে UI-তে নির্দিষ্ট line ও length target দেখায়; খেলোয়াড়কে নিজের delivery selection দিয়ে target মেলাতে হয়।
- Bowling skill অনুযায়ী partial-match score bonus দেওয়া হয়; session count, best score, last score ও drill history Career Slot-এ `bowlingPracticeStats` হিসেবে সংরক্ষিত হয়।
- এটি একটি playable tactical accuracy drill; বর্তমান 3D match bowling engine-এ Career Player-কে bowler হিসেবে নিয়ন্ত্রণ করে না। কোনো match stats, XP বা Training Credit দেওয়া হয় না, ফলে Career progression balance অক্ষুণ্ণ থাকে।


### MY CAREER – Bowling Skill Tree Update (2026-12-15)
- Added **LINE & LENGTH SPECIALIST** special ability, unlocks at Career Level 3.
- When equipped, adds a fixed partial-match score bonus in the Bowling Accuracy Challenge; this is not a delivery tolerance or live bowling modifier.
- Ability uses the existing one-equipped-ability rule and is saved in the Career Slot through `activeAbility`.
- This ability currently affects the tactical Bowling Accuracy Challenge only; it does not claim to alter live 3D bowling deliveries.
- Existing saves remain compatible; no migration or new persistence key is required.

### MY CAREER – Bowling Drill History (2026-12-15)
- Bowling Accuracy Challenge এখন সর্বশেষ ৫টি completed drill-এর তারিখ ও score দেখায়।
- Career Slot-এর `bowlingPracticeStats.history`-এ সর্বোচ্চ ১০টি session record রাখা হয়; পুরোনো Save-এ history না থাকলে খালি তালিকা দিয়ে শুরু হয়।
- Drill completion-এর সময় history, best/last score ও session count একই Career Save-এ persist হয়। Retired player নতুন drill চালাতে পারে না।
- এটি শুধু tactical drill history; 3D bowling match, XP বা Training Credit যোগ করে না।


## MY CAREER Bowling Accuracy Challenge — fairness update (2026-12-15)
- Bowling drill scoring is deterministic and difficulty-based: exact line + length earns 1 point; partial-match base is 0.75 (Beginner), 0.50 (Pro), or 0.25 (Elite); a full miss earns 0.
- Bowling skill (65+/80+) and equipped LINE & LENGTH SPECIALIST add fixed partial-credit bonuses; no random chance can turn a miss into a successful delivery.
- Score and recent-history display use two decimal places where needed. Six-ball drill records remain saved per Career Slot; no match statistics, XP or Training Credits are awarded.
- This remains a tactical accuracy drill, not yet a playable 3D bowling innings.

### MY CAREER Bowling Drill Difficulty (2026-12-15)
- Added Beginner, Pro and Elite difficulty selection to the six-ball Bowling Accuracy Challenge. Difficulty changes the base score for a partial match only; exact match remains 1 and a full miss remains 0.
- Bowling skill and equipped LINE & LENGTH SPECIALIST add deterministic partial-match score bonuses, capped at 1 point per ball.
- Completed drill history now stores the selected difficulty alongside date and score; recent results display the difficulty. Older history entries without a difficulty label display as Pro for presentation only.
- No changes to match statistics, XP, Training Credits, or live 3D bowling.

### MY CAREER Bowling Challenge — balanced targets & difficulty records (2026-12-15)
- Each six-ball drill now selects six distinct line/length combinations from the 16 possible combinations, avoiding repeated exact targets within the same session.
- The challenge stores a separate best score for Beginner, Pro and Elite in `bowlingPracticeStats.bestByDifficulty`, while preserving the overall best/last score and the recent ten-session history.
- The completion screen gives a score-band feedback label (Keep Practising / Developing / Good Control / Excellent / Elite Accuracy) and shows each difficulty's best score.
- Existing saves safely initialize the per-difficulty record object when the next drill is completed. This remains a tactical selection drill, not a live 3D bowling match; it awards no match statistics, XP or Training Credits.

### MY CAREER Bowling Challenge — ball-by-ball review (2026-12-15)
- Each completed six-ball Bowling Accuracy Challenge now stores a compact per-ball review: called target line/length, selected line/length, and points earned.
- The latest five drill entries are expandable in the Development Centre so the player can review every delivery decision, not just the final score.
- New drill detail is saved inside the existing `bowlingPracticeStats.history` entry; the history remains capped at ten sessions per Career Slot.
- Older saved entries without per-ball details remain readable and show a note that detailed review is available for newly completed drills. No XP, Training Credits, match statistics, or live 3D bowling behavior is changed.

## MY CAREER Bowling Accuracy Challenge — consistency records (2026-12-15)
- Added a perfect-delivery streak counter to each six-ball Bowling Accuracy Challenge session. A perfect delivery requires both the called line and length to match; any partial or missed delivery resets the current streak.
- The drill now records perfect deliveries in the session, the session's best consecutive perfect streak, and each ball's perfect/streak status in the existing per-ball history.
- Career Slot bowling practice stats persist total perfect deliveries, best perfect streak, and last session's best streak. Older saves default these new counters to zero when the next drill is completed.
- This is a tactical accuracy drill record only; it does not add match wickets, XP, or Training Credits, and does not claim to be live 3D bowling gameplay.


## MY CAREER Bowling Accuracy Challenge — Delivery Breakdown Update (2026-12-15)

- প্রতিটি নতুন ছয় বলের ড্রিলে Exact (Line ও Length দুটোই সঠিক), Partial (একটি সঠিক) এবং Missed (দুটিই ভুল) ফল আলাদাভাবে রেকর্ড হয়।
- প্রতিটি ড্রিলের History summary-তে Exact / Partial / Missed সংখ্যা দেখা যায়; Ball-by-Ball review-তেও প্রতিটি বলের ফলের ধরন দেখানো হয়।
- Career Slot-এর Bowling Practice Stats-এ lifetime Exact, Partial ও Missed delivery counter সংরক্ষিত হয়।
- পুরোনো save বা পুরোনো history entry-তে এই breakdown না থাকলে শূন্য/legacy display ব্যবহার হয়; আগের স্কোর বা ড্রিল রেকর্ড পরিবর্তন করা হয় না।
- এই পরিসংখ্যান কেবল tactical accuracy drill-এর; ম্যাচের bowling figures, XP বা Training Credits-এ কোনো প্রভাব ফেলে না।


## MY CAREER Bowling Accuracy Challenge — Difficulty Analytics (2026-12-15)
- Added persistent per-difficulty analytics for Beginner, Pro and Elite: completed session count, cumulative score and average score per six-ball session.
- Each completed drill updates only its selected difficulty record; the existing overall best/last scores, per-difficulty best scores, lifetime delivery breakdown, perfect streaks and last-10 detailed history remain intact.
- Development Centre completion feedback displays the three difficulty averages and session counts. Older saves initialize these analytics lazily when a drill is completed; no historical scores are fabricated.
- This remains a tactical selection drill, not live 3D bowling gameplay.

## MY CAREER Bowling Accuracy Challenge — difficulty lock per session (2026-12-15)
- A drill now locks the selected Beginner / Pro / Elite difficulty when the six-ball session starts. The difficulty selector is disabled until all six deliveries are completed, preventing mid-session difficulty switching and mismatched score attribution.
- Every delivery uses the locked difficulty's partial-match scoring, and the completed history / best-score / analytics entry is assigned to that same difficulty.
- After completion, the selector is re-enabled for the next drill; retired Career Players remain unable to start a new session.
- Existing saved drill history and scores are unchanged. This is a fairness and record-integrity fix for the tactical drill, not a live 3D bowling match.


### Bowling Accuracy Challenge — session recovery update (2026-12-15)
- An in-progress six-ball drill now autosaves its target sequence, current ball, score, ball-by-ball log, perfect streak and locked difficulty after each delivery.
- Reopening the Development Centre resumes the unfinished drill instead of discarding progress.
- Completing the sixth ball clears the active-session checkpoint and writes the completed result to the existing history.
- The active checkpoint is stored inside the existing per-Career-Slot bowlingPracticeStats object; no separate storage key or invented historical data is introduced.

### MY CAREER Bowling Accuracy Challenge — Recent Performance Trend (2026-12-15)
- Development Centre now visualizes the latest five completed six-ball Bowling Accuracy Challenge sessions as compact score bars, with each session's recorded difficulty and score out of six.
- The trend is built only from the existing per-slot `bowlingPracticeStats.history` records; it does not create synthetic scores or modify historical results.
- The trend refreshes immediately after a drill is completed and remains available after reopening the Career Development Centre.
- Existing saves without completed drill history show an explanatory empty state. The history retention limit remains ten sessions per Career Slot.
- This is a tactical drill analytics view, not live 3D bowling gameplay. No match statistics, XP, or Training Credits are awarded by the drill.

### Bowling Accuracy Challenge — checkpoint validation & analytics safety (2026-12-15)
- Resume now validates the saved six-target sequence against supported line/length values, checks that the ball index matches the saved ball-log length, and rejects invalid score ranges or unknown difficulty values.
- A malformed or incomplete checkpoint is safely cleared with an on-screen explanation instead of restoring potentially inconsistent drill state. Valid in-progress sessions continue to resume normally.
- Per-difficulty aggregate counters are normalized to finite numeric values before incrementing, preventing missing or malformed legacy fields from turning session totals into `NaN`.
- Completed-session analytics are attributed using the immutable difficulty captured at session start, not the UI selector's current value.
- No valid historical results are rewritten; no APK/AAB was built in this update.

### Bowling Accuracy Challenge — completion-flow runtime fix (2026-12-15)
- Fixed a completion-path temporal-dead-zone error: the session's locked `completedDifficulty` is now captured before it is used to select/update the per-difficulty analytics record.
- This prevents the final (sixth) delivery from throwing a runtime `ReferenceError` before the session can be finalized and saved.
- The same captured difficulty is reused for best-score and history updates; scoring rules and existing saved data are unchanged.

### MY CAREER Bowling Accuracy Challenge — balanced target coverage (2026-12-15)
- Improved six-ball target generation so every session includes all four supported bowling lines and all four supported lengths at least once.
- The first four deliveries pair a shuffled unique line with a shuffled unique length; the remaining two use unused line/length combinations. No exact pair repeats within the six-ball session.
- This makes each drill test a broader range of line and length control while preserving random order, difficulty scoring, autosave/recovery, and existing history formats.
- The Development Centre explains the coverage rule. This remains a tactical selection drill, not a playable 3D bowling match.

## Android Studio project structure & WebView shell (2026-12-15)
- আগের archive-এ Android app-এর Gradle/Manifest/Activity scaffold অনুপস্থিত ছিল; এখন পূর্ণ Android Studio project configuration যোগ করা হয়েছে: `settings.gradle.kts`, root/app `build.gradle.kts`, `gradle.properties`, Manifest, theme ও launcher vector icon।
- `MainActivity.java` এখন AndroidX WebViewAssetLoader দিয়ে local `assets/index.html` নিরাপদ appassets HTTPS origin থেকে লোড করে; JavaScript, DOM storage ও hardware acceleration সক্রিয়, file/content access বন্ধ এবং mixed content নিষিদ্ধ।
- App metadata: `com.worldcricket.game`, version 1.0.0 / versionCode 1, landscape, minSdk 23, compile/target SDK 35, Java 17, Android Gradle Plugin 8.7.3।
- Three.js এখনো CDN থেকে আসে; প্রথমবার 3D gameplay চালাতে ইন্টারনেট প্রয়োজন।
- `python scripts/verify_project.py` দিয়ে project structure, Manifest XML এবং Node.js থাকলে game module syntax যাচাই করা যায়।
- এই পরিবেশে Android SDK/Gradle build toolchain নেই; তাই APK/AAB compile বা device/emulator runtime test করা হয়নি। Android Studio-তে Gradle Sync ও বাস্তব ডিভাইস পরীক্ষা এখনো আবশ্যক।

### MY CAREER — Bowling Accuracy Challenge controls & persistent six-ball session (2026-12-15)
- Career Development Centre-এ Beginner, Pro ও Elite difficulty-সহ একটি six-ball tactical bowling challenge যোগ করা হয়েছে। প্রতিটি delivery-তে player Line, Length, Speed band ও Variation নির্বাচন করে coach target-এর সঙ্গে মিলিয়ে score পায়।
- প্রতিটি বলের ফল, target, selected options এবং চলমান session Career Slot-এর `bowlingAccuracy` data-তে সংরক্ষিত হয়; app বন্ধ/পুনরায় খোলার পর অসমাপ্ত session resume করা যায়।
- ছয় বল শেষে score, difficulty, delivery log, best score ও সর্বশেষ দশটি session history সংরক্ষিত হয়। ভালো পারফরম্যান্সে সীমিত XP এবং Bowling skill progression পাওয়া যায়; skill cap 85।
- এই build-এ এটি tactical selection drill; বলের 3D release/flight animation এখনো যোগ করা হয়নি। পরবর্তী ধাপে এটিকে 3D bowling practice scene-এর সঙ্গে যুক্ত করতে হবে।
- পুরোনো Career save-এ `bowlingAccuracy` না থাকলে default record তৈরি হয়; বিদ্যমান career, squad, tournament ও match history অপরিবর্তিত থাকে।

### 3D Bowling Flight — swing, seam & spin movement (2026-12-15)
- Match delivery-তে fast, normal ও spin bowler-এর variation pool সম্প্রসারণ করা হয়েছে: outswing, inswing এবং seam delivery এখন নির্বাচিত/র‌্যান্ডম delivery variation হিসেবে আসতে পারে।
- Outswing/inswing বলের flight-এ ধাপে ধাপে lateral curve প্রয়োগ করে; seam delivery pitch bounce-এর সময় একবার late lateral deflection পায়; turning delivery-তে pre-bounce drift এবং spin bowler-এর bounce turn বজায় থাকে।
- Delivery HUD-এ variation-এর নাম এবং bounce-এর পর movement feedback দেখানো হয়; বিদ্যমান ball trajectory capture ও pitch map-এ এই lateral movement প্রতিফলিত হয়।
- পরিবর্তনটি বিদ্যমান 3D match delivery pipeline-এ সীমিত; আলাদা player-controlled 3D bowling practice mode, bowler release aim controls এবং পূর্ণ বাস্তবসম্মত aerodynamics এখনো পরবর্তী কাজ।
- এই আপডেটে Career save schema বা পুরোনো match/career records পরিবর্তন করা হয়নি।

### MY CAREER — Player-controlled 3D Bowling Practice (2026-12-15)
- Career Bowling Accuracy panel-এ আলাদা `3D BOWLING PRACTICE · LIVE STADIUM` mode যোগ করা হয়েছে। Coach target অনুযায়ী Line, Length, Speed এবং Seam/Swing/Spin/No Movement বেছে `BOWL IN 3D` করলে বর্তমান 3D stadium scene-এ bowler run-up, release animation, ball flight, pitch bounce এবং lateral movement দেখা যায়।
- Practice delivery আলাদা physics/update path ব্যবহার করে; এটি মূল ম্যাচের `delivery`, score, wickets, legal balls, batter/bowler figures বা match history পরিবর্তন করে না। Active match চলাকালে practice শুরু করা বন্ধ রাখা হয়েছে।
- প্রতিটি অনুশীলনের পর চারটি নির্বাচনের target match থেকে 10-এর মধ্যে control points হিসাব হয়। মোট practice deliveries, cumulative points, best delivery এবং সর্বশেষ 20 delivery-এর date/target/choice history Career Slot-এর `bowlingPractice` property-তে `persistCareerSlots()` দিয়ে সংরক্ষিত হয়।
- Career panel পুনরায় খুললেও saved practice analytics থাকে। Practice mode আলাদা; আগের six-ball tactical Bowling Accuracy Challenge-এর score, XP reward ও history-তে কোনো পরিবর্তন করা হয়নি।
- এটি game-এর বিদ্যমান stylized physics-ভিত্তিক practice simulation; বাস্তব ball aerodynamics, spin-axis calibration, release-point aiming gesture এবং device-level 3D performance এখনো পরীক্ষা করা হয়নি।

### MY CAREER — 3D Bowling Practice aiming, release & landing feedback (2026-12-15)

- Player-controlled 3D Bowling Practice-এ Release Height (0.85–1.55 m) এবং Aim Offset (-0.35 থেকে +0.35 m) control যোগ করা হয়েছে।
- Practice delivery-তে selected length অনুযায়ী আলাদা bounce/landing zone (Yorker, Full, Good, Short) নির্ধারণ করা হয়; practice flight-এর gravity আলাদা করে ক্যালিব্রেট করা হয়েছে যাতে release height ও length অনুযায়ী বল পিচে নামে।
- বলের প্রকৃত landing X/Z position রেকর্ড হয়। Coach target-এর line ও length থেকে বিচ্যুতি অনুযায়ী সর্বোচ্চ ২ পয়েন্ট execution penalty হয়; আগের tactical choice score-এর সঙ্গে এটি যোগ হয়ে ১০-এর মধ্যে ফল দেয়।
- Practice panel-এ deliveries, total points, average, best score এবং সর্বশেষ ১০টি saved delivery-এর history দেখানো হয়; নতুন delivery সম্পন্ন হলে history panel সঙ্গে সঙ্গে refresh হয়।
- প্রতিটি record Career Slot-এর `bowlingPractice.history`-এ সংরক্ষিত হয়; পুরনো Career Save schema-এর জন্য backward-compatible defaults বজায় আছে। Match score, wickets, innings balls ও official career match history এই practice দ্বারা পরিবর্তিত হয় না।
- Automated Python project verification, JavaScript module syntax check এবং ZIP integrity check চালানো হয়েছে। Android SDK/Gradle toolchain না থাকায় APK/AAB build ও বাস্তব ডিভাইস পরীক্ষা এখনও করা হয়নি।

### MY CAREER — Bowling Practice pitch-map target & landing markers (2026-12-15)
- 3D Bowling Practice চালু থাকলে Pitch Map-এ Coach-এর নির্ধারিত line/length landing target একটি সবুজ dashed zone ও crosshair দিয়ে দেখানো হয়।
- বলের প্রকৃত pitch landing location কমলা bounce marker এবং delivery সম্পন্ন হওয়ার পর লাল crosshair দিয়ে আলাদা করে বোঝানো হয়; ফলে target ও actual landing-এর পার্থক্য সহজে দেখা যায়।
- Marker কেবল Career 3D Practice mode-এ দেখানো হয়; সাধারণ ম্যাচের pitch map, ball trajectory, score ও delivery logic অপরিবর্তিত।
- এটি visual feedback; Android device/emulator-এ বাস্তব rendering এখনো পরীক্ষা করা হয়নি।

### MY CAREER — Adaptive bowling coach & synchronized practice release (2026-12-15)
- 3D Bowling Practice coach target এখন সাম্প্রতিক সর্বোচ্চ ১০টি delivery-এর গড় score দেখে adaptive tier নির্বাচন করে: পর্যাপ্ত sample না থাকলে DEVELOPING, অন্তত ৫টি delivery-তে গড় ৬+ হলে PRO এবং গড় ৮+ হলে ELITE target pool সক্রিয় হয়। Target pool-এ line, length, speed ও variation-এর চ্যালেঞ্জ ধাপে ধাপে বাড়ে; আগের delivery history মুছে বা পরিবর্তন করা হয় না।
- Practice statistics-এ বর্তমান Coach Level দেখানো হয়; এটি saved `bowlingPractice.history` থেকে প্রতিবার হিসাব করা হয়, আলাদা migration বা career save schema পরিবর্তন লাগে না।
- Practice bowling animation-এ ball আর run-up শুরুর সঙ্গে সঙ্গে উড়ে যায় না। Bowler run-up শেষ করে release animation সম্পন্ন করলে তবেই বল দৃশ্যমান হয়ে flight শুরু করে; এতে run-up, arm release ও ball launch-এর সময়ের সমন্বয় হয়েছে।
- Practice চলাকালে run-up/release/flight শেষ হওয়ার আগে session toggle করা আটকানো হয়েছে, যাতে pending release বা ball state মাঝপথে বাতিল না হয়। Official match delivery path ও match statistics অপরিবর্তিত।
- Automated project verifier, Node JavaScript syntax check এবং ZIP integrity check চালানো হয়েছে। Android SDK/Gradle toolchain না থাকায় APK/AAB build ও device/emulator runtime validation এখনও করা হয়নি।

### MY CAREER — Bowling Coach hysteresis & progress meter (v8 · 2026-12-15)
- Adaptive Coach এখন tier hysteresis ব্যবহার করে: DEVELOPING থেকে PRO-তে উঠতে সাম্প্রতিক ৫+ delivery-এর গড় ৬+, PRO থেকে ELITE-তে উঠতে ৮+ প্রয়োজন; PRO থেকে DEVELOPING-এ নামার সীমা ৫.৫-এর নিচে এবং ELITE থেকে PRO-তে নামার সীমা ৭.৫-এর নিচে। ELITE গড় ৫.৫-এর নিচে নেমে গেলে সরাসরি DEVELOPING হয়। ফলে সীমার কাছাকাছি score ওঠানামা করলেও Coach Level বারবার বদলায় না।
- বর্তমান tier `bowlingPractice.coachTier`-এ রাখা হয়; পুরোনো save-এ এই field না থাকলে নিরাপদে DEVELOPING থেকে শুরু করে বিদ্যমান delivery history অনুযায়ী পরবর্তী refresh-এ tier নির্ধারণ হয়। পুরোনো record বা match data পরিবর্তন করা হয় না।
- Coach Progress Meter পরবর্তী tier-এর অগ্রগতি, সাম্প্রতিক গড় এবং placement-এর জন্য প্রয়োজনীয় sample সংখ্যা দেখায়। Meter-এর অগ্রগতি tier-ভিত্তিক target অনুযায়ী হিসাব হয়।
- History-র malformed/non-numeric points বাদ দিয়ে coach average গণনা করা হয়; valid score ০–১০ সীমায় clamp করা হয়।
- Project verifier-এ নতুন coach progression ও meter-এর presence check যোগ করা হয়েছে। Android SDK/Gradle toolchain অনুপস্থিত থাকায় APK build এবং বাস্তব device/emulator পরীক্ষা করা হয়নি।


### MY CAREER — Practice interruption safety & match handoff (v9 · 2026-12-15)
- `cancelCareer3DPractice()` নামে একটি কেন্দ্রীভূত cleanup path যোগ করা হয়েছে। এটি practice mode/flight/pending-release flag reset করে, ball velocity ও trajectory clear করে, practice-only landing/movement metadata মুছে দেয় এবং bowler-এর position/limb animation home pose-এ ফিরিয়ে আনে।
- সাধারণ ম্যাচ, Career Match, International Tournament Match এবং International Super Over শুরু হওয়ার আগে cleanup চালানো হয়। ফলে Career practice-এর pending run-up/release বা লুকানো ball state পরবর্তী official match-এ carry over হওয়ার ঝুঁকি কমে।
- Cleanup-এর সময় practice analytics/history মুছে যায় না; ইতোমধ্যে সম্পন্ন delivery-এর record Career save-এ অক্ষত থাকে। চলমান কিন্তু অসম্পন্ন delivery বাতিল হয় এবং score/history-তে যোগ হয় না।
- Project verifier-এ cleanup helper ও চারটি match-entry path-এ integration-এর automated checks যোগ করা হয়েছে। Node syntax/project verification এবং ZIP integrity চালানো হয়েছে; Android device/emulator test এখনও করা হয়নি।

### MY CAREER — Practice reset hardening & adaptive coach boundary tests (v10 · 2026-12-15)
- Practice cancellation/reset আরও defensive করা হয়েছে: ball, velocity ও scene objects ব্যবহার করার আগে existence guard দেওয়া হয়েছে; pending batter footwork animation-ও reset হয় এবং ball safe spawn position-এ ফিরিয়ে hidden রাখা হয়। এতে practice থেকে match handoff বা Career panel interruption-এর পর stale animation/position carry-over হওয়ার ঝুঁকি কমে।
- Adaptive Coach history validation-এ `null`, `undefined` ও empty-string score-কে invalid ধরা হয়; আগে JavaScript-এর `Number(null) === 0` আচরণের কারণে null score ভুলভাবে zero-point delivery হিসেবে গণনা হতে পারত। Valid numeric score আগের মতো ০–১০-এ clamp হয়।
- `scripts/verify_project.py`-তে isolated Node boundary tests যোগ হয়েছে: DEVELOPING→PRO/ELITE promotion, PRO→ELITE promotion, PRO/ELITE demotion, পাঁচটি valid sample-এর প্রয়োজন এবং malformed/null score বাদ দেওয়ার পরীক্ষা।
- Automated project checks ও JavaScript module syntax validation PASS করেছে; adaptive coach boundary tests PASS করেছে। ZIP integrity যাচাইও করা হয়েছে। Android SDK/Gradle toolchain না থাকায় APK/AAB build ও বাস্তব device/emulator পরীক্ষা এখনও করা হয়নি।


### MY CAREER — 3D Bowling Practice deterministic scoring (2026-12-24)
- 3D Practice-এর tactical choice ও actual landing accuracy থেকে final score গণনার জন্য `calculateCareerPracticeScore()` নামে আলাদা deterministic helper যোগ করা হয়েছে।
- Line/length target coordinate, landing X/Z error, সর্বোচ্চ ২ পয়েন্ট execution penalty এবং ০–১০ score clamp একই জায়গায় হিসাব হয়; ফলে UI/animation loop থেকে scoring logic আলাদা করে পরীক্ষা করা যায়।
- Automated boundary tests-এ perfect execution, সব tactical choice miss, landing penalty cap, exact landing এবং malformed input যাচাই করা হয়। Existing Career Practice history schema অপরিবর্তিত।

## Progress save — Batting timing/contact calculation (v12)
- Extracted the batting timing and contact-quality calculation into a deterministic helper, `calculateBattingTimingQuality()`.
- The helper centralizes timing-window distance, batter skill, fitness, captain bonus, career ability, shot-vs-line compatibility, and defensive-shot adjustment.
- Existing match shot outcomes continue to use the same quality thresholds and multipliers; the calculation is now isolated for reliable automated testing.
- Added automated tests for ideal timing, very poor timing, line mismatch, defensive contact adjustment, and malformed numeric inputs.
- This is a gameplay-logic hardening step; it does not claim full physical bat-ball collision simulation or device-level validation.


## Progress save — Bat-ball launch & fielding response (v13 · 2026-12-24)
- Shot launch calculation is extracted into deterministic helper `calculateShotLaunch()`. It converts contact quality, shot direction/type and bounded lateral jitter into launch velocity, ground/loft arc and displayed power while preserving the previous trajectory coefficients.
- The selected shot now records contact quality, launch power and shot type on ball metadata for replay/debug feedback; the existing scoring thresholds and fielding resolution flow remain unchanged.
- Catch and run-out probability calculation is centralized in `calculateFieldingChances()`, using fielder rating, career fielding bonus, intended runs, distance and free-hit state. Free hits suppress dismissal chances; fielding movement and match outcomes continue through the existing resolver.
- Automated tests cover loft/ground launch vectors, direction, power, bounded malformed inputs, fielder-rating effects, free-hit dismissal protection and safe invalid inputs, alongside prior batting, bowling and adaptive-coach tests.
- These changes improve deterministic gameplay calculations; they do not claim a full physical rigid-body bat/ball collision solver or Android device validation.

## Progress save — Shot flight integration hardening (v13 update · 2026-12-24)
- Match shot-flight displacement ও gravity update `calculateShotFlightStep()` helper-এ আলাদা করা হয়েছে; existing velocity coefficients ও per-frame movement অপরিবর্তিত রেখে একই deterministic calculation ব্যবহার হয়।
- Animation frame spike হলে delta frame ২-এ clamp হয়, যাতে একটি দীর্ঘ frame-এ বল অস্বাভাবিক দূরত্ব অতিক্রম না করে। Invalid numeric input নিরাপদ fallback পায়।
- Main match animation loop এখন helper-এর displacement ও next vertical velocity ব্যবহার করে; trajectory capture, bounce, replay এবং fielding resolver-এর পরবর্তী flow অপরিবর্তিত।
- Automated tests-এ স্বাভাবিক frame displacement, gravity update, oversized frame clamp এবং malformed input যাচাই যোগ হয়েছে।
- Android SDK/Gradle build ও real-device পরীক্ষা এখনও করা হয়নি।


## Player Cards — Weekly Events, Seasonal Boxes & Currency Economy (2026-12-31)

### Player Card শ্রেণিবিন্যাস
- **Current Player:** Standard Player, Elite Player এবং Feature Player।
- **Historic Player:** Iconic এবং Legendary Player।
- Feature Player হলো সাপ্তাহিক বিশেষ/পারফরম্যান্সভিত্তিক কার্ডের শ্রেণি; প্রতি সপ্তাহে একটি **Players of the Week** Box থাকবে, যেখানে ওই সপ্তাহের সেরা পারফরম্যান্স করা খেলোয়াড়রা থাকবে।
- Historic Player-এর জন্য প্রতি সিজনে আলাদা **Legendary Player Box** এবং **Iconic Player Box** থাকবে।

### Box Draw ও Currency
- **Standard Player Box:** Game Points (GP) দিয়ে Draw।
- **Legendary Player Box:** Game Points (GP) দিয়ে Draw; এটি সিজনভিত্তিক বক্স।
- **Feature Player Box / Players of the Week:** Coins দিয়ে Draw।
- **Iconic Player Box:** Coins দিয়ে Draw; এটি সিজনভিত্তিক বক্স।
- Feature Player Box এবং Iconic Player Box—প্রতিটিতে প্রতি সপ্তাহে একটি করে Free Draw entitlement থাকবে। সংশ্লিষ্ট Weekly Event-এর নির্ধারিত অগ্রগতি/চ্যালেঞ্জ সম্পন্ন করে এই Free Draw আনলক করতে হবে। Free Draw, Coins দিয়ে করা অতিরিক্ত Draw থেকে আলাদা থাকবে।
- প্রতি সপ্তাহে নতুন Players of the Week নির্বাচন/বক্স রিফ্রেশ হবে। Iconic ও Legendary বক্স সিজনভিত্তিকভাবে রিফ্রেশ হবে।

### Weekly Events ও Reward
- প্রতি সপ্তাহে ঠিক দুটি Event থাকবে:
  1. **Player vs Player (PvP / Online):** অন্য খেলোয়াড়ের বিরুদ্ধে ম্যাচ।
  2. **Offline Challenge:** AI-এর বিরুদ্ধে ম্যাচ/চ্যালেঞ্জ; নেটওয়ার্ক সংযোগ ছাড়াই খেলার উপযোগী করে তৈরি করতে হবে।
- **Game Points (GP):** প্রতিটি ম্যাচ শেষে ম্যাচের ফল যাই হোক, অংশগ্রহণের জন্য GP reward দেওয়া হবে; পারফরম্যান্স/ফল অনুযায়ী অতিরিক্ত GP দেওয়া যেতে পারে। নির্দিষ্ট পরিমাণ ও reward formula পরবর্তী balancing-এ নির্ধারণ করতে হবে।
- **Coins:** কেবল Weekly Event-এর নির্দিষ্ট ম্যাচ বা challenge objective সম্পন্ন করে অর্জন করা যাবে; সাধারণ প্রতিটি ম্যাচ শেষে স্বয়ংক্রিয় Coin reward নয়।
- Event reward ও Free Draw eligibility server-authoritative online mode-এ যাচাই করতে হবে; offline event-এর progress নিরাপদে সংরক্ষণ ও online sync-এর সময় duplicate reward প্রতিরোধ করতে হবে।

### Draw Transparency ও Economy Safeguards
- Draw-এর আগে সংশ্লিষ্ট Box-এর সম্ভাব্য Player Card এবং প্রতিটি rarity/card tier-এর probability স্পষ্টভাবে দেখাতে হবে।
- Free Draw entitlement ও GP/Coin balance আলাদা ledger-এ track করতে হবে; একই entitlement একাধিকবার claim করা যাবে না।
- Duplicate Player Card হলে কী compensation দেওয়া হবে, এবং GP/Coin reward-এর সুনির্দিষ্ট পরিমাণ, draw cost, probability ও event objective এখনো চূড়ান্তভাবে নির্ধারিত নয়—implementation-এর আগে balancing/design decision প্রয়োজন।
- নতুন account-এর প্রাথমিক 500 GP ও 100 Coins সংক্রান্ত আগের prototype নিয়ম বহাল থাকবে, যতক্ষণ না economy balancing-এ পরিবর্তন করা হয়।

### Implementation Status
- **এটি অনুমোদিত game design/specification; বর্তমান build-এ সম্পূর্ণ বাস্তবায়িত feature নয়।** বিদ্যমান Player Card Store prototype-এর Current/Legendary/Iconic tabs, direct purchase এবং match reward flow-কে এই Box Draw, weekly event, seasonal rotation ও currency rules অনুযায়ী পরবর্তী ধাপে রূপান্তর করতে হবে।
- Player Card hierarchy ও draw economy বাস্তবায়নের সময় পুরোনো card catalogue, player-specific base/max rating, collection, squad integration এবং save compatibility বজায় রাখতে হবে।


## Player Training Cards — Match Rewards, Level Progression & Skill Unlocks (2026-12-31)

### ১. Player Training Cards
- ম্যাচ খেলার পর reward হিসেবে Player Training Card অর্জন করা যাবে।
- এই Training Card ব্যবহার করে নিজের Player Card/দলের player-কে train করা যাবে এবং তার Training Level বাড়ানো যাবে।
- Training Level বাড়ানোর মাধ্যমে নির্ধারিত সীমার মধ্যে player-এর rating/skill উন্নত হবে।
- Training Card-এর reward frequency, card tier, training XP/cost এবং সর্বোচ্চ Training Level পরবর্তী economy balancing-এ নির্ধারণ করতে হবে।

### ২. Skill Training Cards
- Player Training Card থেকে আলাদা **Skill Training Card** থাকবে।
- Skill Training Card ব্যবহার করে কোনো player-এর জন্য নতুন gameplay skill/ability unlock করা যাবে।
- Skill unlock সীমিত থাকবে: প্রত্যেক player সব skill পাবে না; player role, card category/rarity, level বা নির্দিষ্ট eligibility অনুযায়ী সীমা প্রয়োগ করতে হবে।
- একই skill একাধিকবার unlock করা যাবে না, যদি না ভবিষ্যতে সেটির upgrade tier আলাদাভাবে নির্ধারণ করা হয়।
- Skill-এর তালিকা, rarity, unlock probability, eligibility, slot limit এবং duplicate compensation এখনো নির্ধারিত নয়; implementation-এর আগে এগুলো game-balance specification-এ স্থির করতে হবে।

### ৩. Economy & Fairness Rules
- Training Cards এবং Skill Training Cards হলো Player Card Draw currency (GP/Coins) থেকে আলাদা progression rewards; এগুলোকে সরাসরি GP/Coins হিসেবে গণ্য করা যাবে না।
- ম্যাচ-পরবর্তী reward-এ Training Card পাওয়ার নিয়ম ও পরিমাণ স্পষ্টভাবে UI-তে দেখাতে হবে।
- Skill Training Card-এর সীমিত ব্যবহার ও skill eligibility Draw/claim করার আগেই জানাতে হবে।
- Online mode-এ card inventory, training level এবং skill unlock server-side validate করতে হবে; offline progress sync করার সময় duplicate reward বা inventory desync ঠেকাতে হবে।

### ৪. Implementation Status
- এটি অনুমোদিত design requirement; বর্তমান prototype-এ Training Card inventory, Skill Training Card inventory, training-level progression এবং সীমিত skill unlock system সম্পূর্ণ বাস্তবায়িত হয়েছে—এমন দাবি করা হচ্ছে না।
- পরবর্তী implementation-এ বিদ্যমান Player Card collection, Training Centre, player rating caps, career/team save compatibility এবং GP/Coins economy অক্ষত রেখে এই progression layer যুক্ত করতে হবে।


## Live Performance Impact System — Weekly Role-Based A–E Categories (2026-12-31)

### ১. সাপ্তাহিক আপডেট নীতি
- বাস্তব ক্রিকেটের সাম্প্রতিক জাতীয় ও আন্তর্জাতিক পারফরম্যান্সের ভিত্তিতে প্রতি সপ্তাহে একবার খেলোয়াড়দের Weekly Form Category পুনর্মূল্যায়ন হবে।
- একই খেলোয়াড়ের জন্য সপ্তাহের মধ্যে বারবার category update হবে না; নির্ধারিত weekly review-তেই নতুন category কার্যকর হবে।
- মূল্যায়নে প্রাসঙ্গিক স্বীকৃত ঘরোয়া/জাতীয় ও আন্তর্জাতিক প্রতিযোগিতার যাচাইকৃত পারফরম্যান্স বিবেচনা করা যেতে পারে; আন্তর্জাতিক ম্যাচের তথ্যকে প্রতিযোগিতার স্তর ও format অনুযায়ী যথাযথ context দিতে হবে।
- Test, ODI ও T20 পারফরম্যান্স নিজ নিজ format-এর প্রেক্ষাপটে তুলনা করতে হবে; ভিন্ন format-এর raw statistic সরাসরি একত্র করে বিচার করা যাবে না।
- পর্যাপ্ত সাম্প্রতিক ম্যাচ/ডেটা না থাকলে খেলোয়াড়কে জোর করে E দেওয়া যাবে না; **Insufficient Data** বা আগের category সাময়িকভাবে ধরে রাখার নিয়ম ব্যবহার করতে হবে।

### ২. Role-Based মূল্যায়ন
- **Batter:** runs, batting average, strike rate, boundary contribution, consistency এবং match impact।
- **Bowler:** wickets, bowling average, economy rate, bowling strike rate এবং গুরুত্বপূর্ণ সময়ে wicket নেওয়ার প্রভাব। Format ও bowling role অনুযায়ী economy/strike rate বিচার করতে হবে।
- **All-rounder:** batting ও bowling—দুই বিভাগের পারফরম্যান্স এবং সামগ্রিক match contribution; এক বিভাগে ভালো পারফরম্যান্স অন্য বিভাগের দুর্বলতা পুরোপুরি আড়াল করবে না।
- **Wicketkeeper:** keeping contribution (catches, stumpings, missed chances/keeping errors), consistency এবং batting performance। সুযোগের সংখ্যা/ম্যাচ-প্রেক্ষাপট বিবেচনা করতে হবে।
- খেলোয়াড়কে তার নির্ধারিত primary role অনুযায়ী মূল্যায়ন করতে হবে; role পরিবর্তন হলে পরবর্তী weekly review-তে নতুন role প্রযোজ্য হবে।

### ৩. Weekly Category Scale
- **A — Excellent:** অসাধারণ সাম্প্রতিক পারফরম্যান্স।
- **B — Very Good:** খুব ভালো পারফরম্যান্স।
- **C — Average:** গড়পড়তা/স্থিতিশীল পারফরম্যান্স।
- **D — Below Average:** গড়ের নিচে পারফরম্যান্স।
- **E — Poor:** দুর্বল সাম্প্রতিক পারফরম্যান্স।
- একই role ও প্রাসঙ্গিক format-এর খেলোয়াড়দের তুলনাযোগ্য performance indicators দিয়ে category নির্ধারণ করতে হবে। Category নির্ধারণের threshold ও scoring weight data sample এবং balancing test-এর পর স্থির করতে হবে; শুধু ranking বা একটি ম্যাচের ফলের ভিত্তিতে category দেওয়া যাবে না।

### ৪. Gameplay Form Modifier
- প্রস্তাবিত প্রাথমিক modifier: **A +8, B +4, C 0, D −4, E −8**।
- Modifier স্থায়ী Base OVR বা player-এর permanent skill পরিবর্তন করবে না; এটি কেবল সংশ্লিষ্ট সপ্তাহের temporary form effect।
- Modifier role অনুযায়ী প্রাসঙ্গিক gameplay skill-এ প্রয়োগ হবে: Batter-এর batting execution, Bowler-এর bowling execution, All-rounder-এর batting ও bowling, Wicketkeeper-এর keeping এবং প্রাসঙ্গিক batting performance।
- Modifier-এর প্রকৃত প্রভাব gameplay-এর নির্ধারিত সীমার মধ্যে clamp করতে হবে; এটি যেন player-এর base rating, card rarity, training progression বা match outcome-কে অতিক্রম করে অযৌক্তিক সুবিধা/অসুবিধা তৈরি না করে।
- +8/ +4/0/−4/−8 হলো প্রাথমিক balancing proposal; playtesting-এর আগে চূড়ান্ত production multiplier হিসেবে গণ্য করা যাবে না।

### ৫. Player Cards ও Weekly Feature Selection
- Weekly A–E review-এর একই verified performance dataset থেকে **Players of the Week / Feature Player** নির্বাচন করা হবে।
- Feature Player নির্বাচন role-aware হবে, যাতে Batter, Bowler, All-rounder ও Wicketkeeper-দের নিজ নিজ ভূমিকার সাফল্য ন্যায্যভাবে বিবেচিত হয়।
- Weekly category এবং Feature Player edition আলাদা বিষয়: A category পাওয়া মানেই স্বয়ংক্রিয় Feature Card নয়; নির্বাচনে ওই সপ্তাহের standout performance, role balance ও eligibility rules প্রযোজ্য হবে।
- বাস্তব খেলোয়াড়ের নাম, match statistics ও performance data ব্যবহারের আগে নির্ভরযোগ্য উৎসে যাচাই এবং প্রয়োজনীয় data/image/name licensing review করতে হবে।

### ৬. Data Integrity ও Implementation Status
- প্রতিটি weekly review-এর জন্য review week, data sources, format, role, evaluated statistics, assigned category এবং modifier version সংরক্ষণ করতে হবে; ভুল data সংশোধন হলে audit trail রাখতে হবে।
- বাস্তব performance feed পাওয়া না গেলে বা যাচাই করা না গেলে fabricated update করা যাবে না; সর্বশেষ verified category বা Insufficient Data state দেখাতে হবে।
- Online mode-এ weekly category ও performance feed server-authoritative হবে; client নিজে category বা modifier নির্ধারণ/পরিবর্তন করতে পারবে না।
- এটি অনুমোদিত game design/specification; বর্তমান build-এ live cricket data feed, weekly scheduler, role-based scoring engine বা gameplay modifier সম্পূর্ণ বাস্তবায়িত হয়েছে—এমন দাবি করা হচ্ছে না। Implementation-এর আগে verified data provider/source, update schedule/timezone, sample-size rules, thresholds, weights এবং modifier tuning নির্ধারণ করতে হবে।


### ৭. খেলায় অংশগ্রহণ না করলে স্বাভাবিক Category
- কোনো খেলোয়াড় সংশ্লিষ্ট weekly review period-এ বাস্তব ম্যাচ না খেললে বা তার মূল্যায়নের মতো পর্যাপ্ত নতুন performance data না থাকলে তাকে খারাপ ফর্ম ধরে D/E দেওয়া যাবে না।
- এমন খেলোয়াড়ের জন্য স্বাভাবিক/Neutral category হিসেবে **C** থাকবে। পূর্বে যাচাইকৃত category B থাকলে এবং সেটি এখনো প্রযোজ্য weekly data window-এর মধ্যে থাকলে B ধরে রাখা যেতে পারে; তবে inactivity-এর কারণে স্বয়ংক্রিয়ভাবে B দেওয়া হবে না।
- নতুন বা কোনো verified performance history নেই এমন খেলোয়াড়ের default category হবে **C**।
- খেলোয়াড় আবার ম্যাচ খেললে পরবর্তী নির্ধারিত weekly review-তে তার Role অনুযায়ী নতুন performance মূল্যায়ন করে A–E category আপডেট হবে।
- এই নিয়ম **Insufficient Data** অবস্থার সঙ্গে সামঞ্জস্যপূর্ণ: inactivity নিজে কোনো negative performance হিসেবে গণ্য হবে না।


## Monthly ICC Ranking-Based Player Signing Boxes (2026-12-31)

### ১. মোট ৯টি আলাদা Signing Box
e Cricket-এ প্রতি মাসের অফিসিয়াল ICC Player Rankings অনুসারে নিচের ৯টি আলাদা Player Signing Box থাকবে:

| Format | Batting Signing Box | Bowling Signing Box | All-rounder Signing Box |
|---|---|---|---|
| Test | Test Batting | Test Bowling | Test All-rounder |
| ODI | ODI Batting | ODI Bowling | ODI All-rounder |
| T20I | T20I Batting | T20I Bowling | T20I All-rounder |

- প্রতিটি box কেবল তার নির্দিষ্ট format ও discipline-এর ICC ranking list ব্যবহার করবে; যেমন Test Bowling box-এ ODI বা T20I ranking দিয়ে খেলোয়াড়ের অবস্থান নির্ধারণ করা যাবে না।
- ICC-এর প্রকাশিত ranking-এ যে খেলোয়াড়রা থাকবেন, তাদের সংশ্লিষ্ট box-এ অন্তর্ভুক্তির যোগ্যতা থাকবে। e Cricket-এর নিজস্ব squad eligibility, player-card ownership এবং signing rules আলাদাভাবে প্রযোজ্য হবে।
- Wicketkeeper-এর জন্য ICC-এর আলাদা wicketkeeping ranking box তৈরি করা হবে না; ICC batting ranking-এ থাকা wicketkeeper সংশ্লিষ্ট format-এর Batting Signing Box-এ আসতে পারবেন, তবে e Cricket-এ তার Wicketkeeper role অক্ষুণ্ণ থাকবে।

### ২. মাসিক Ranking Refresh
- প্রতি মাসে ICC-এর নতুন official ranking প্রকাশিত ও যাচাই হওয়ার পর সংশ্লিষ্ট ৯টি box-এর ranking snapshot আপডেট হবে।
- প্রতিটি box-এ ranking month/date, format, discipline, player name, ICC rank এবং data source দেখাতে হবে।
- নতুন snapshot কার্যকর হলে আগের মাসের snapshot history/audit-এর জন্য সংরক্ষণ করতে হবে; পুরোনো ranking-কে নতুন ranking হিসেবে দেখানো যাবে না।
- কোনো ranking list বা player data যাচাই করা না গেলে অনুমান করে rank/player যোগ করা যাবে না; সর্বশেষ verified snapshot দেখাতে হবে এবং data status স্পষ্ট করতে হবে।

### ৩. Ranking ও Player Rating-এর পার্থক্য
- ICC ranking হলো বাস্তব ক্রিকেটের performance-based অবস্থান; এটি e Cricket-এর Base OVR, permanent skill, card rarity বা Training Level-এর সমান নয়।
- ICC rank পরিবর্তনের কারণে player-এর permanent OVR স্বয়ংক্রিয়ভাবে বাড়বে/কমবে না। Ranking-based signing eligibility ও in-game player balance আলাদা সিস্টেমে পরিচালিত হবে।
- একই player একাধিক format ও discipline-এর ranking-এ থাকলে সে সংশ্লিষ্ট একাধিক Signing Box-এ eligible হতে পারবে; duplicate signing, existing card ownership এবং squad integration-এর নিয়ম signing economy specification-এ নির্ধারণ করতে হবে।

### ৪. Signing Economy ও Implementation Status
- ৯টি box-এর draw/signing cost, GP/Coins ব্যবহার, free signing, probability/guaranteed rank range, duplicate compensation এবং একাধিক box-এ থাকা একই player-এর duplicate handling এখনো নির্ধারিত নয়; এগুলো আলাদা economy/balance সিদ্ধান্ত হিসেবে অনুমোদনের আগে স্থির করতে হবে।
- Ranking list-এর eligible player pool এবং signing result server-side যাচাই করতে হবে; client-side পরিবর্তন করে rank বা signing outcome জাল করা যাবে না।
- Official ICC ranking data ব্যবহারের জন্য নির্ভরযোগ্য data source, update automation এবং প্রয়োজনীয় licensing/terms review করতে হবে।
- এটি অনুমোদিত design requirement; বর্তমান prototype-এ ৯টি live ICC Ranking Signing Box, monthly ranking feed, draw/signing engine বা server validation বাস্তবায়িত হয়েছে—এমন দাবি করা হচ্ছে না।


## Player of the Month Pack — Monthly Premium Coin Pack (2026-12-31)

### ১. Pack-এর মূল বিষয়
- e Cricket-এ প্রতি মাসে একটি **Player of the Month (POTM) Pack** থাকবে।
- প্রতিটি মাসের Pack-এ ওই মাসের নির্বাচিত **Player of the Month** Player Card নিশ্চিতভাবে অন্তর্ভুক্ত থাকবে।
- POTM Player-এর পাশাপাশি Pack-এ ওই মাসের আরও সেরা পারফর্ম করা কয়েকজন খেলোয়াড়ের Player Card থাকবে। এই অতিরিক্ত খেলোয়াড়দের মধ্যে POTM-এর একই দলের/জাতীয় দলের সতীর্থরাও থাকতে পারবেন, যদি তাদের ওই মাসের পারফরম্যান্স নির্বাচনের যোগ্য হয়।
- অতিরিক্ত খেলোয়াড় নির্বাচন শুধু POTM-এর সতীর্থ হওয়ার কারণে হবে না; ওই মাসের যাচাইকৃত পারফরম্যান্স, ভূমিকা, ম্যাচে অবদান এবং প্রতিযোগিতার প্রেক্ষাপট বিবেচনা করতে হবে।
- Pack-এ Player Cards-এর পাশাপাশি নির্ধারিত in-game items-ও থাকবে।
- Pack-টি নির্দিষ্ট পরিমাণ **Coins** দিয়ে কিনতে হবে; এটি GP দিয়ে কেনার Pack নয়।
- Pack-এর মূল্য কেনার আগে স্পষ্টভাবে দেখাতে হবে এবং purchase confirmation নিতে হবে।

### ২. মাসিক কনটেন্ট ও স্বচ্ছতা
- প্রতি মাসে POTM player এবং অতিরিক্ত player/item-এর তালিকা নতুন করে নির্ধারণ ও প্রকাশ করতে হবে।
- Pack preview-তে নিশ্চিত POTM Player, অতিরিক্ত Player Card, item-এর নাম/ধরন, মোট পরিমাণ এবং কোনগুলো guaranteed—তা পরিষ্কারভাবে দেখাতে হবে।
- POTM Player-এর card edition, role, format, OVR/skills এবং item-এর ব্যবহার/মেয়াদ থাকলে তা কেনার আগেই দেখাতে হবে।
- Pack কেনার পর নিশ্চিত POTM Player এবং ঘোষিত guaranteed contents inventory-তে যোগ হবে; purchase history সংরক্ষণ করতে হবে।
- একই মাসে Pack একাধিকবার কেনা যাবে কি না, repeat purchase করলে duplicate POTM বা duplicate item-এর পরিবর্তে কী compensation হবে—এগুলো economy rules-এ নির্ধারণ করতে হবে।

### ৩. মূল্য ও Fairness Rules
- প্রতিটি মাসের Pack-এর Coin price নির্দিষ্ট থাকবে এবং purchase screen-এ স্পষ্টভাবে প্রদর্শিত হবে।
- Pack-এর সুনির্দিষ্ট Coin price, অতিরিক্ত Player Card-এর সংখ্যা/নির্বাচন পদ্ধতি, item-এর ধরন/সংখ্যা, duplicate compensation এবং purchase limit এখনো নির্ধারিত নয়; implementation-এর আগে এগুলো অনুমোদন করতে হবে।
- কোনো random contents থাকলে purchase-এর আগে সম্ভাবনা/odds প্রকাশ করতে হবে; নিশ্চিত POTM Player-কে random reward হিসেবে দেখানো যাবে না।
- Pack-এর contents বা মূল্য মাসের মধ্যে পরিবর্তন হলে version ও effective date সংরক্ষণ করতে হবে; আগের purchase-এর receipt/history অপরিবর্তিত থাকবে।

### ৪. Data Integrity ও Implementation Status
- POTM নির্বাচন যাচাইকৃত performance data এবং অনুমোদিত Player of the Month selection rules অনুযায়ী হবে; নির্বাচন প্রক্রিয়া ও মাস/season reference সংরক্ষণ করতে হবে।
- Online purchase, Coin deduction, item delivery এবং duplicate handling server-side validate করতে হবে; একই purchase request পুনরায় পাঠালে double charge বা duplicate grant ঠেকাতে হবে।
- এটি অনুমোদিত design requirement; বর্তমান prototype-এ POTM Pack store, monthly content rotation, Coin purchase flow বা inventory delivery বাস্তবায়িত হয়েছে—এমন দাবি করা হচ্ছে না।


## Live Tournament Daily Feature Boxes — Match-Based Free & Coin Signings (2026-12-31)

### ১. Tournament Event Box
- ICC Cricket World Cup, ICC Men's/Women's T20 World Cup, Asia Cup এবং e Cricket-এ অনুমোদিত অন্যান্য বড় আন্তর্জাতিক টুর্নামেন্ট চলাকালে একটি limited-time **Live Tournament Feature Box** চালু হবে।
- বক্সটি সংশ্লিষ্ট টুর্নামেন্টের নির্ধারিত ম্যাচের দিনের ভিত্তিতে প্রতিদিনের জন্য নতুন করে সাজানো হবে।
- প্রতিদিনের বক্সে ওই দিনের ম্যাচে standout পারফরম্যান্স করা খেলোয়াড়দের Feature Player pool-এ অগ্রাধিকার দেওয়া হবে; প্রয়োজনে একই ম্যাচের অন্য উল্লেখযোগ্য পারফর্মারও থাকতে পারবেন।
- প্রতিদিনের **Free Signing-এ ওই দিনের Feature Box-এর eligible player pool থেকে Random একজন খেলোয়াড়** পাওয়া যাবে; নির্দিষ্ট কোনো খেলোয়াড় নিশ্চিত থাকবে না।
- Random selection-এর সম্ভাবনা/odds signing-এর আগে প্রকাশ করতে হবে। প্রতিটি eligible player-এর chance দেখাতে হবে, অথবা tier-wise probability দেখালে কোন player কোন tier-এ আছে তা স্পষ্ট করতে হবে।
- Free Signing ও Coin Signing-এর probability আলাদা হলে দুটির odds আলাদাভাবে দেখাতে হবে; user যেন signing-এর আগে ফলাফলের সম্ভাবনা বুঝতে পারেন।
- Random selection server-side authoritative ও auditable হতে হবে; client result পরিবর্তন করতে পারবে না।
- কোনো নির্ধারিত দিনে ম্যাচ না থাকলে বা যাচাইযোগ্য standout performance না থাকলে অনুমান করে নতুন খেলোয়াড়/কার্ড যোগ করা যাবে না; সেক্ষেত্রে আগের ঘোষিত event schedule অনুযায়ী বক্সটি বিরতি নিতে পারে বা স্পষ্টভাবে চিহ্নিত fallback content দেখাতে পারে।

### ২. Daily Free Signing
- প্রতিটি সক্রিয় tournament event day-তে ব্যবহারকারী **একটি Free Signing** পাবেন।
- Free Signing entitlement প্রতিদিন একবার করে দেওয়া হবে; নির্ধারিত reset time/timezone UI-তে দেখাতে হবে।
- অব্যবহৃত Free Signing পরের দিনে জমা হবে কি না, event শেষ হওয়ার পর carry-over হবে কি না—এগুলো economy configuration-এ নির্ধারণ করতে হবে; default হিসেবে daily free signing জমা না হওয়া এবং event শেষে মেয়াদোত্তীর্ণ হওয়া প্রস্তাবিত।
- Free Signing-এর সম্ভাব্য ফলাফল/eligible player pool এবং Random selection-এর odds পরিষ্কারভাবে দেখাতে হবে; Free Signing-এ কোনো নির্দিষ্ট Player Card guaranteed নয়।

### ৩. Additional Coin Signing
- দৈনিক Free Signing ব্যবহারের পর একই দিনের Feature Box থেকে ব্যবহারকারী নির্দিষ্ট পরিমাণ **Coins** দিয়ে অতিরিক্ত Signing করতে পারবেন।
- প্রতিটি অতিরিক্ত Signing-এর Coin cost কেনার আগে দেখাতে হবে এবং Coin deduction ও reward delivery নিশ্চিতভাবে একবারই সম্পন্ন হতে হবে।
- অতিরিক্ত Coin Signing-এর সংখ্যা/দৈনিক সীমা, cost, probability/guarantee এবং duplicate compensation এখনো নির্ধারিত নয়; event শুরুর আগে এগুলো ঘোষণা করতে হবে।
- Free Signing ও Coin Signing—দুটিরই ফলাফল, প্রাপ্ত Player Card এবং duplicate compensation purchase/signing history-তে সংরক্ষণ করতে হবে।

### ৪. Match Data, Player Selection ও Fairness
- Daily Feature Box-এর খেলোয়াড় নির্বাচন সংশ্লিষ্ট দিনের সম্পন্ন ম্যাচের verified scorecard ও performance data-র ভিত্তিতে হবে; শুধু জনপ্রিয়তা বা দলের নামের ভিত্তিতে নয়।
- Batter, Bowler, All-rounder ও Wicketkeeper-এর ভূমিকা অনুযায়ী match impact বিচার করতে হবে, যাতে এক ধরনের খেলোয়াড়ই সবসময় সুবিধা না পান।
- একই খেলোয়াড় একাধিক ম্যাচে ভালো করলে event rules অনুযায়ী পরবর্তী দিনের pool-এ আবার আসতে পারবেন; একই দিনে duplicate card পাওয়া গেলে আগে থেকে ঘোষিত duplicate compensation প্রযোজ্য হবে।
- ম্যাচ শেষ হওয়ার আগে ফলাফল/পারফরম্যান্স নিশ্চিত নয়; তাই pre-match box-এ সম্ভাব্য featured pool থাকলে সেটিকে provisional হিসেবে চিহ্নিত করতে হবে। ম্যাচ-পরবর্তী box-এ verified performance অনুযায়ী update দেখাতে হবে।
- প্রতিটি daily box-এ tournament name, match/date, data update time, eligible player pool, signing cost এবং probability/guarantee details দেখাতে হবে।

### ৫. Event Lifecycle ও Implementation Status
- Tournament শুরু/শেষের তারিখ, ম্যাচের সময়সূচি, daily reset, box availability এবং event expiry server-side configuration থেকে পরিচালিত হবে।
- ম্যাচের scorecard ও player performance data যাচাই না করা গেলে fabricated feature selection করা যাবে না; সর্বশেষ verified event data বা স্পষ্ট unavailable state দেখাতে হবে।
- Online mode-এ daily free entitlement, Coin balance, signing result এবং inventory delivery server-authoritative ও duplicate-request-safe হতে হবে। Offline mode-এ একই entitlement বারবার দাবি করা ঠেকাতে secure sync rules প্রয়োজন।
- এটি অনুমোদিত design requirement; বর্তমান prototype-এ live tournament detection, daily match feed, rotating Feature Box, daily free signing entitlement বা Coin signing flow বাস্তবায়িত হয়েছে—এমন দাবি করা হচ্ছে না।


### ৬. Local Prototype Progress — Daily Tournament Feature Box
- Player Card Store-এ **LIVE TOURNAMENT** tab এবং Daily Feature Box preview যুক্ত হয়েছে।
- বর্তমান local prototype-এ sample player pool থেকে Random Free Signing করা যায়; একই local calendar day-তে দ্বিতীয়বার Free Signing বন্ধ থাকে।
- ইতোমধ্যে Collection-এ থাকা sample card draw pool থেকে বাদ দেওয়া হয়, যাতে এই prototype flow-তে duplicate card না আসে।
- Signing reward Player Card Collection-এ যোগ হয় এবং local economy save-এর সঙ্গে সংরক্ষিত থাকে।
- এটি কেবল device-local prototype: sample pool live tournament scorecard বা real-time performance feed থেকে তৈরি নয়; tournament schedule/detection, official match-data integration, published odds, Coin signing price/flow, server-side daily entitlement এবং online anti-abuse validation এখনো বাস্তবায়িত হয়নি।
- Coin signing price ও odds অনুমোদিত না হওয়া পর্যন্ত অতিরিক্ত Coin Signing button disabled থাকবে; কোনো অনির্ধারিত মূল্য বা probability অনুমান করে বসানো হবে না।


### ৭. Store Integration Progress — POTM Pack & ICC Ranking Boxes
- Player Card Store-এ **POTM PACK** preview tab যুক্ত হয়েছে। এতে নিশ্চিত Player of the Month card, ওই মাসের অন্যান্য সেরা পারফর্মার (যোগ্য সতীর্থসহ) এবং bonus in-game items-এর কাঠামো দেখানো হয়।
- POTM-এর verified monthly selection, actual contents, Coin price, purchase limit ও duplicate rules configure না হওয়া পর্যন্ত purchase button disabled; preview থেকে কোনো Coin কাটা হয় না।
- **ICC RANKINGS** preview tab-এ Test, ODI ও T20I—প্রতিটি format-এর Batting, Bowling ও All-rounder মিলিয়ে ৯টি পৃথক box নির্বাচন করা যায়।
- কোনো verified monthly ICC ranking snapshot সংযুক্ত না থাকায় নির্বাচিত box-এ স্পষ্ট data-unavailable status দেখানো হয়; player name বা rank বানিয়ে দেখানো হয় না এবং signing/Coin deduction চালু নয়।
- এগুলো Store UI prototype; live ICC feed, POTM data pipeline, official data licensing, probability/cost configuration, inventory item delivery এবং server-authoritative purchase/signing এখনো বাকি।


## UI fix — Quick navigation layout (2026-12-31)
- CLUBS, SCORECARD, camera mode এবং replay controls-এর জন্য আলাদা responsive navigation class যোগ করা হয়েছে।
- CLUBS ও SCORECARD-এর overlapping position ঠিক করা হয়েছে; প্রতিটি control এখন পৃথক vertical slot ব্যবহার করে।
- 520px বা কম viewport height-এ compact spacing ও button sizing চালু হয়, যাতে landscape mobile screen-এ controls কম জায়গা নেয়।
- এটি navigation layout fix; gameplay বা match-state logic পরিবর্তন করা হয়নি।


## Player Training Card inventory — 2026-12-31
- Economy save-এ backward-compatible `trainingCards` inventory যোগ হয়েছে: Batting, Bowling, Fielding, Fitness; পুরোনো save থাকলে শূন্য quantity দিয়ে migrate হয়।
- প্রতিটি সম্পন্ন practice match-এর reward-এর সঙ্গে চার ধরনের Training Card-এর যেকোনো একটি Randomভাবে ১টি যোগ হয়; reward hint-এ কার্ডের ধরন দেখানো হয়।
- Player Store > TRAINING-এ card quantity, squad player selection এবং card type selection দেখা যায়।
- Training Card প্রয়োগে Game Points লাগে না: Batting/Bowling/Fielding +2 এবং OVR +1; Fitness +10, সর্বোচ্চ ১০০। Player-specific max rating অতিক্রম করে না।
- কার্ড ব্যবহার হলে inventory কমে এবং সংশ্লিষ্ট জাতীয় দলের squad data localStorage-এ save হয়।
- Skill Training Cards-এর inventory migration placeholder রাখা হয়েছে; কিন্তু gameplay skill list, eligibility, slot limit ও balance এখনো নির্ধারিত নয় বলে সেগুলো earn/use চালু করা হয়নি।
- এটি local-device prototype; secure server inventory, anti-cheat validation, online sync এবং পূর্ণ gameplay skill unlock এখনো নেই।


## Skill Training Card — Gameplay Ability Foundation (2026-12-31)
- Player Training screen-এ Skill Training Card-এর catalog, player eligibility, rarity/training-level gate এবং equipped skill slot UI যোগ হয়েছে।
- Prototype skill catalog: Calm Finisher (timing window +4%), Cover Drive Specialist (শুধু cover shot contact fit +6%), Yorker Control (eligibility/catalog entry; delivery-physics hook এখনো pending), Keeper Reflex (eligibility/catalog entry; catch-resolution hook এখনো pending)।
- Skill slot সীমা: Current/Standard player Level 3 থেকে ১টি; Legendary/Feature Level 3 থেকে ১টি ও Level 5 থেকে ২টি; Iconic Level 3/5/8-এ যথাক্রমে ১/২/৩টি। Ability unlock-এ matching Skill Training Card ১টি consume হয়।
- এই commit-এ Calm Finisher ও Cover Drive Specialist batting timing calculation-এ যুক্ত; Yorker Control ও Keeper Reflex-এর gameplay effect এখনো কার্যকর নয় এবং UI/catalog-এ পরবর্তী integration-এর জন্য চিহ্নিত।
- Skill Training Card drop/reward চালু করা হয়নি; inventory zero থেকে শুরু হয়, কারণ drop frequency/reward rules এখনো অনুমোদিত নয়। কোনো card stock না থাকলে unlock disabled থাকে।
- Ability values/eligibility/slot thresholds প্রাথমিক prototype balance, চূড়ান্ত competitive balance নয়। LocalStorage-ভিত্তিক; online authoritative validation, anti-cheat ও sync নেই।

## Player Card Release, Replacement & Duplicate Trade Rules (2026-12-31)

### ১. সাধারণ Player Card Release
- ব্যবহারকারী নিজের Collection থেকে কোনো Player Card সাধারণভাবে Release করলে card-এর OVR এবং card type অনুযায়ী Training Points (TP) ও Game Points (GP) দুটোই পাবে।
- উদাহরণস্বরূপ, OVR 60 card-এর release reward 100 TP এবং OVR 80 card-এর release reward 1,000 TP।
- OVR 100+ card-এর TP reward card type অনুযায়ী আলাদা হবে। অনুমোদিত উদাহরণ: Legendary card 2,000 TP এবং Iconic card 3,000 TP।
- Standard, Elite ও Feature card-সহ প্রতিটি card type-এর 100+ OVR reward আলাদা configuration-এ নির্ধারণ করতে হবে; যেসব নির্দিষ্ট পরিমাণ এখনো অনুমোদিত হয়নি সেগুলো অনুমান করে বসানো যাবে না।
- সাধারণ Release-এ TP-এর পাশাপাশি GP-ও দেওয়া হবে; OVR/type অনুযায়ী GP-এর সুনির্দিষ্ট পরিমাণ এখনো নির্ধারিত নয়।
- একটি card একবারই Release করা যাবে। Release-এর পর সেটি Collection ও সংশ্লিষ্ট squad reference থেকে সরাতে হবে; একই card থেকে পুনরায় TP/GP নেওয়া যাবে না।

### ২. Player Card Replacement ও Training Point
- ব্যবহারকারী একটি পুরোনো Player Card-কে নতুন Player Card দিয়ে Replace করতে পারবেন।
- Replacement-এর ক্ষেত্রে পুরোনো card-এ Training-এর জন্য বাস্তবে বিনিয়োগ করা TP নতুন card-এ স্থানান্তর হবে। উদাহরণ: পুরোনো card-এ 30,000 বা 40,000 TP বিনিয়োগ থাকলে replacement-এর পর নতুন card-এ যথাক্রমে সেই 30,000 বা 40,000 TP গণনা হবে।
- নতুন card-এর নিজস্ব TP balance থাকলে তা incoming TP-এর সঙ্গে যোগ হবে—তবে replacement-এর পরে নতুন card-এর Training Level পুনর্গণনা করতে হবে।
- Training Level নির্ধারণের পর পরবর্তী Level-এর প্রয়োজনের অতিরিক্ত TP bank করে রাখা হবে না; অতিরিক্ত অংশ বাতিল হবে।
- Replacement সম্পন্ন হলে পুরোনো card স্থায়ীভাবে Release/consume হবে। Replacement-এর জন্য সাধারণ Release-এর GP reward দেওয়া হবে না।
- Replacement-এ card type অনুযায়ী প্রযোজ্য TP entitlement/নিয়ম বজায় রাখতে হবে; একই card থেকে একাধিকবার TP বা GP দাবি করা যাবে না।
- Training Level আলাদা progression value; Store-এর card purchase/upgrade level-এর সঙ্গে এটি গুলিয়ে ফেলা যাবে না।
- Training Level 30 বা তার বেশি পর্যন্ত বাড়ানোর পরিকল্পনা অনুমোদিত; Level progression-এর exact TP cost table implementation-এর আগে নির্ধারণ করতে হবে।

### ৩. Duplicate Player Card Trade — Trade 3 Cards
- একই Player-এর একই card type-এর তিনটি পৃথক owned card থাকলে ব্যবহারকারী সেগুলো Trade করতে পারবেন।
- বিনিময়ে একই card type-এর অন্য যেকোনো eligible Player-এর একটি নতুন card সাইন করা যাবে। উদাহরণ: একই Player-এর ৩টি Standard card দিয়ে অন্য কোনো Player-এর ১টি Standard card নেওয়া যাবে।
- Standard, Elite, Feature, Legendary ও Iconic card type-এর মধ্যে cross-type trade করা যাবে না; তিনটি input card-ই একই Player এবং একই card type-এর হতে হবে।
- Trade-এর আগে eligible same-type Player catalogue থেকে নতুন Player নির্বাচন করতে হবে এবং confirmation screen-এ তিনটি consumed card ও নতুন reward card দেখাতে হবে।
- Trade সফল হলে পুরোনো তিনটি card স্থায়ীভাবে Collection থেকে সরবে এবং একটি নতুন card যোগ হবে।
- Trade reward সম্পূর্ণ নতুন অবস্থায় তৈরি হবে: Player-এর Base OVR, Training Level 1 এবং কোনো inherited Training Points, Store upgrade progress বা Skill unlock থাকবে না।
- Trade-এ GP/Coins/TP অতিরিক্ত দেওয়া হবে না বা কাটা হবে না, যদি না ভবিষ্যতে আলাদা অনুমোদিত fee configuration যোগ করা হয়।
- একই card instance একাধিক Trade-এ ব্যবহার করা যাবে না; duplicate submission বা retry-তে একাধিক reward দেওয়া ঠেকাতে production implementation server-authoritative ও idempotent হতে হবে।

### ৪. Configuration ও Implementation Status
- TP/GP reward table card type ও OVR band অনুযায়ী data-driven configuration-এ রাখতে হবে; UI-তে Release confirmation-এর আগে reward preview দেখাতে হবে।
- 100+ OVR-এর Standard, Elite ও Feature TP-এর সুনির্দিষ্ট পরিমাণ, সাধারণ Release-এর GP reward, সব OVR band-এর সম্পূর্ণ TP table এবং Training Level 1–30+ progression cost এখনো সম্পূর্ণ নির্ধারিত নয়।
- Release, Replacement ও Trade-এর আগে ownership যাচাই, duplicate-card instance validation, squad reference cleanup এবং transaction rollback প্রয়োজন।
- এগুলো অনুমোদিত game-design requirements; বর্তমান prototype-এ Player Card Release/Replacement/Trade economy flow বাস্তবায়িত হয়েছে—এমন দাবি করা হচ্ছে না। UI ও local economy implementation-এর আগে reward table এবং migration/transaction rules সম্পূর্ণ করতে হবে।

## Duplicate Player Card Trade — Local UI Prototype (2026-12-31)
- Player Card Store-এ **TRADE 3 CARDS** tab যোগ হয়েছে।
- Collection-এ একই Player-এর একই Card Type-এর অন্তত ৩টি পৃথক owned entry থাকলে eligible source group দেখায়; অন্য type-এর বা অন্য Player-এর card দিয়ে trade করা যায় না।
- একই Card Type-এর অন্য Player নির্বাচন করে confirmation-এর পর source card-এর ৩টি entry সরিয়ে একটি fresh reward card যোগ হয়।
- নতুন card Base OVR, Training Level 1, zero Training Points, no inherited upgrade/skill state দিয়ে তৈরি হয়; কোনো TP/GP/Coins reward বা fee যোগ/কাটা হয় না।
- Trade-এর আগে ও commit-এর সময় local collection revalidation করা হয়; cancel করলে inventory অপরিবর্তিত থাকে।
- বর্তমান catalogue/box flow duplicate card acquisition সমর্থন করে না এবং owned-card purchase duplicate-blocking রয়েছে; তাই সাধারণ অবস্থায় Trade tab eligible group না দেখাতে পারে। Duplicate acquisition rules/boxes চালু হলে এই UI ব্যবহারযোগ্য হবে।
- এটি localStorage prototype; server-authoritative ownership validation, transaction locking, idempotency, rollback এবং online sync এখনো নেই। বাস্তব Release/Replacement flow ও TP/GP reward tables এখনো pending; অনির্ধারিত reward values ব্যবহার করা হয়নি।

## Duplicate Card Acquisition — Transfer Market (2026-12-31)
- Transfer Market এখন owned card-ও দেখায় এবং প্রতিটি Player Card-এর owned copy count প্রকাশ করে।
- আগে থেকে card থাকলে **SIGN DUPLICATE** action দেখায়; একই player ও একই card type-এর আরেকটি পৃথক card instance কেনা যায়।
- Duplicate signing-এর মূল্য বিদ্যমান catalogue price-ই (Iconic হলে Coins, অন্য card type হলে Game Points); প্রতিটি copy-র জন্য আলাদা charge হয়। এটি prototype implementation choice, ভবিষ্যৎ economy balancing-এ পরিবর্তনযোগ্য।
- নতুন duplicate instance-এ Training Level 1, zero TP ও empty skill state থাকে; এটি একই-player/same-type 3-card Trade-এর eligibility তৈরি করে।
- এটি local device economy; server-side payment/ownership validation বা secure transaction এখনো নেই।

## Player Card Instance Identity & CI Syntax Fix (2026-12-31)
- Legacy owned cards load-time migration assigns a unique `instanceId` to every owned copy, including duplicates; missing or duplicate IDs are regenerated.
- Migration normalizes Training Level, Training Points, gameplay skill arrays and store upgrade level without deleting valid owned cards.
- Direct signings, duplicate signings and 3-for-1 trade rewards create unique instance IDs and initialize fresh training state.
- Fixed the malformed JavaScript comparison in the duplicate-signing confirmation prompt that caused project validation to fail.
- This is an identity/migration foundation only; per-instance upgrade/release/replacement UI and server-authoritative ownership remain future work.

## Per-Instance Player Card Collection & Upgrade (2027-01-01)
- Collection এখন প্রতিটি owned card instance আলাদা entry/card হিসেবে দেখায়; একই player-এর duplicate copies আর প্রথম matching card দিয়ে collapse হয় না।
- প্রতিটি Collection entry-তে unique card instance ID, Store Level, Training Level ও Training Points দেখা যায়।
- Collection-এর **UPGRADE THIS COPY** নির্দিষ্ট instance ID দিয়ে সঠিক কপিটিকেই upgrade করে; duplicate copies-এর মধ্যে ভুল কপি upgrade হওয়ার সমস্যা এড়ায়।
- Category store থেকে upgrade করলে প্রথম owned copy-টি target হয়; Collection থেকে নির্দিষ্ট copy বেছে upgrade করা যায়।
- Store Level upgrade এবং Training Level progression আলাদা রাখা হয়েছে; এই আপডেটে Training Points progression বা release/replacement reward চালু করা হয়নি।



## Per-Instance Squad Linking (2027-01-01)
- Collection থেকে **ADD TO TEAM SQUAD** করলে নির্বাচিত owned card-এর exact `instanceId` এখন squad player record-এ `cardInstanceId` হিসেবে সংরক্ষিত হয়।
- একই Player-এর একাধিক owned copy থাকলে Collection action যে instance দেখাচ্ছে, সেই instance-এর Store Level-ই squad player-এর rating/skill baseline boost নির্ধারণ করে; প্রথম matching copy আর নীরবে ব্যবহৃত হয় না।
- Squad-এ একই Player Card একবারই যোগ করা যায়—duplicate owned copy থাকলেও একই team-এ একই player একাধিকবার ঢোকানো হয় না।
- এটি release/replacement-এর আগে card-to-squad ownership reference শনাক্ত করার ভিত্তি; release cleanup, squad re-sync এবং cross-device/server transaction এখনো বাস্তবায়িত হয়নি।


## Training Level & Skill Slot Separation (2027-01-01)
- Player Card-এর Store Level এবং Training Level-এর প্রভাব আলাদা করা হয়েছে: gameplay skill slot eligibility এখন আর Store `cardLevel` থেকে fallback নিয়ে বাড়ে না।
- Collection-এর নির্দিষ্ট owned card instance Squad-এ যোগ করার সময় তার Training Level ও unlocked gameplay skill list squad player record-এ কপি হয়; Store Level কেবল card rating/skill baseline boost-এর জন্য ব্যবহৃত হয়।
- পুরোনো squad player record-এ Training Level অনুপস্থিত থাকলে skill eligibility নিরাপদভাবে Level 1 ধরে; Store upgrade-এর কারণে অনিচ্ছাকৃতভাবে skill slot unlock হবে না।
- এটি local prototype consistency fix; card release/replacement-এর সময় owned instance ও squad skill state atomically sync করার পূর্ণ ব্যবস্থা এখনো বাকি।
