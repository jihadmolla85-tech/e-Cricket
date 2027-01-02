# e Cricket — Development Roadmap (বাংলা)

এই রোডম্যাপটি `development/android-scaffold` ব্রাঞ্চের বর্তমান প্রোটোটাইপকে ভিত্তি করে তৈরি। এটি পরিকল্পনা; প্রতিটি ধাপের কাজ, পরীক্ষা ও বাস্তব অগ্রগতি অনুযায়ী সময় বদলাতে পারে।

## কাজের নিয়ম

1. প্রতিটি Phase ছোট ছোট কাজ (Task)-এ ভাগ হবে।
2. পরিবর্তনের আগে সর্বশেষ branch HEAD ও সংশ্লিষ্ট ফাইল পরীক্ষা করা হবে।
3. প্রতিটি Task শেষে JavaScript/static validation এবং Android CI চালানো হবে; যে পরীক্ষা বাস্তবে চালানো হয়নি, সেটিকে সম্পন্ন বলা হবে না।
4. বড় পরিবর্তন আলাদা Git commit-এ রাখা হবে; কাজ হবে শুধু `development/android-scaffold` ব্রাঞ্চে।
5. কোনো economy reward, probability, বা gameplay balance অনির্ধারিত থাকলে তা অনুমান করে চূড়ান্ত করা হবে না—প্রস্তাবিত মান স্পষ্টভাবে provisional থাকবে।
6. প্রতিটি Phase শেষে কী তৈরি হয়েছে, কী পরীক্ষা হয়েছে, কী বাকি আছে—বাংলায় রিপোর্ট দেওয়া হবে।

## Phase 0 — Baseline ও Architecture
**লক্ষ্য:** বর্তমান কোডের নির্ভরযোগ্য ভিত্তি তৈরি।
- বর্তমান Android wrapper, WebView, asset loading ও CI যাচাই।
- Gameplay, Career, Player Cards, Club Arena এবং persistence-এর module map তৈরি।
- বিদ্যমান bug ও technical debt তালিকাভুক্ত করা।
- Save/load migration ও backward compatibility যাচাই।

**সম্পন্ন হওয়ার শর্ত:** baseline test report, module map এবং অগ্রাধিকারভিত্তিক bug list।

## Phase 1 — Core Cricket Match Engine
**লক্ষ্য:** অনুশীলন-নির্ভর/সিমুলেটেড ফলের বদলে বল-অনুযায়ী প্রকৃত ম্যাচ প্রবাহ।
- Innings state machine, legal delivery, over, wicket ও innings completion।
- Runs, extras, wides, no-balls, free hit এবং strike rotation-এর সঠিক নিয়ম।
- Batter input থেকে shot selection, timing, contact ও ball outcome।
- Bowler delivery choice, release, line/length, pace, swing/spin ও bounce।
- Opponent batting/bowling decision logic; random score injection ধাপে ধাপে বাদ।
- Scorecard, commentary events ও match result একই match state থেকে তৈরি।

**সম্পন্ন হওয়ার শর্ত:** নির্দিষ্ট test scenario-তে একই ball event থেকে score, over, wicket ও scorecard সামঞ্জস্যপূর্ণ।

## Phase 2 — Fielding, Animation ও Match Presentation
- Field placement অনুযায়ী fielder positioning।
- Catch, ground fielding, pickup, throw, run-out ও boundary save।
- Batter/bowler/fielder animation state এবং ball-to-player interaction।
- Camera transitions, replay/celebration, crowd/audio hooks।
- Low-end Android performance ও frame pacing।

**সম্পন্ন হওয়ার শর্ত:** সাধারণ batting, bowling, catch, run-out ও boundary sequence দৃশ্যমানভাবে সম্পন্ন হয় এবং gameplay state সঠিক থাকে।

## Phase 3 — Career, Player Cards ও Economy
- My Career progression, selection ও match records।
- Player Card instance, squad linking এবং Training Level/Store Level separation।
- Release, Replacement ও 3-for-1 duplicate trade transaction।
- TP/GP/Coins ledger, duplicate prevention, save migration ও rollback-safe validation।
- Training cards, skill slots ও eligibility।
- ICC ranking/POTM/Live Tournament boxes-এর জন্য verified data workflow; live source না থাকলে static sample স্পষ্টভাবে চিহ্নিত।

**সম্পন্ন হওয়ার শর্ত:** প্রতিটি economy transaction একবারই কার্যকর হয়; inventory, squad ও currency একই ফল দেখায়।

## Phase 4 — Tournament ও Club Systems
- Domestic/International tournament fixtures, standings, bracket ও tie-break rules।
- Club membership, roles, capacity, eligibility ও challenge flows।
- Club tournament fixtures/results/rankings/rewards।
- Online persistence ও server-authoritative validation-এর backend design/implementation।
- Reconnect, duplicate request, cheating ও account synchronization safeguards।

**সম্পন্ন হওয়ার শর্ত:** একাধিক account থেকে একই club/match data সঠিকভাবে sync হয়। Backend না থাকলে এই Phase-কে local prototype হিসেবেই চিহ্নিত করা হবে।

## Phase 5 — Android Release Quality
- Offline asset strategy ও network failure fallback।
- Android lifecycle, WebView renderer recovery, storage ও permission review।
- বিভিন্ন screen size, Android version এবং low/mid-range device testing।
- Accessibility, localization, crash logging ও performance profiling।
- Release build, signing configuration, privacy/data disclosures ও Play Store checklist।

**সম্পন্ন হওয়ার শর্ত:** বাস্তব Android device-এ test matrix pass, release build install/run, critical crash ও blocker নেই।

## আনুমানিক সময় (প্রাথমিক পরিকল্পনা)

| ধাপ | আনুমানিক সময় |
|---|---:|
| Phase 0 — Baseline | ১ সপ্তাহ |
| Phase 1 — Core Match Engine | ৪–৮ সপ্তাহ |
| Phase 2 — Fielding/Presentation | ৪–৮ সপ্তাহ |
| Phase 3 — Career/Cards/Economy | ৩–৬ সপ্তাহ |
| Phase 4 — Tournament/Club/Online | ৬–১২+ সপ্তাহ |
| Phase 5 — Android Release Quality | ৪–৮ সপ্তাহ |

এগুলো একক AI-সহায়তাপ্রাপ্ত development workflow-এর planning estimates; নিশ্চিত delivery promise নয়। অনলাইন backend, 3D assets, sound, device testing এবং external service availability সময় বাড়াতে পারে। কিছু কাজ parallel করা গেলে মোট সময় কমতে পারে।

## পরবর্তী কাজ

প্রথমে Phase 0 baseline audit সম্পন্ন করে তারপর Phase 1-এর প্রথম task নেওয়া হবে। বর্তমান প্রোটোটাইপের আচরণ না বুঝে বড় gameplay rewrite করা হবে না।
