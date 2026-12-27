# Research: a phone game the whole world plays

Researched 2026-12-28. Links are next to each fact.

## Movies with this idea

| Movie | What it shows | What to take | What to avoid |
| --- | --- | --- | --- |
| **Nerve** (2016) | A phone game. People join as players, who do dares, or watchers, who choose them. ([Wikipedia](https://en.wikipedia.org/wiki/Nerve_(2016_film))) | Everyone has a role, even people who only watch. The real city is the game board. | Dares get more dangerous, money pushes people on, and the game digs up private data. |
| **Summer Wars** (2009) | Nearly everyone uses one online world, OZ. Near the end, users around the world lend their accounts to help one player win. ([BFI](https://bfi.org.uk/lists/10-great-films-about-life-digital-age), [Wikiwand](https://www.wikiwand.com/en/articles/Summer_Wars)) | The strongest feeling here: strangers everywhere helping at the same moment. | One system holds everything about everyone, so one break-in hurts the whole world. |
| **The Circle** (2017) | A company claims it can find any person on Earth in under 20 minutes. ([IMDb](https://www.imdb.com/title/tt4287320/plotsummary)) | The wow of a connected planet. | This is the dark version of a live globe: people get found who did not want to be. |
| **Ready Player One** (2018) | A treasure hunt inside a virtual world that people escape to. ([Apple TV](https://tv.apple.com/au/movie/ready-player-one/umc.cmc.295lpojxtonf6dqc4za2i97lr)) | One shared quest that everyone talks about. | Needs a huge virtual world, which is far too big for a first version. |

## Real apps and games that tried parts of it

| Name | What happened | Lesson |
| --- | --- | --- |
| **One Million Checkboxes** (2024) | One page of checkboxes shared by the whole world. Coded in two days; about 500,000 people played in two weeks. ([NZ Herald](https://nzherald.co.nz/lifestyle/this-is-the-most-pointless-website-on-the-planet-its-fantastic/JZAENW4ARVHWLPS2DAQGZASPL4), [creator](https://eieio.games/essays/the-secret-in-one-million-checkboxes/)) | A tiny action is enough if everyone sees it live. |
| **Wplace** (2025) | People paint pixels on a world map. Built by one person in three months, then went viral. ([AP](https://www.click2houston.com/business/2025/09/03/welcome-to-wplace-a-chaotic-collaborative-digital-canvas-where-users-paint-the-world/)) | A shared world map works. Hateful drawings also appeared, so moderation is needed. |
| **HQ Trivia** (2017) | A live quiz everyone played together. Peak of 2.38 million at once in 2018. It ran out of money and shut down in 2020. ([Gizmodo](https://gizmodo.com/well-hq-trivias-finally-dead-1841708612), [CBS](https://www.cbsnews.com/news/hq-trivia-app-shuts-down-runs-out-of-money)) | Playing at the same moment is powerful. Cash prizes are an expensive hook. |
| **Zenly** (closed 2023) | A live map of your friends, with about 40 million monthly users. Its owner, Snap, closed it. ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/inside-the-shutdown-of-zenly-as-executed)) | People love a live map of people they chose. Popularity alone did not save it. |
| **Pokemon Go** (2016) | A study linked more in-person contact between players, strangers included, with higher life satisfaction. It relied on players' own answers. ([study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9304577)) | A game can really connect people. |
| **Instagram Map** (2025) | Off by default, but it still caused a big backlash. ([Engadget](https://www.engadget.com/social-media/adam-mosseri-says-people-are-confused-about-how-the-instagram-map-works-184736070.html)) | "They allowed it" is not enough. It must be obvious what others can see. |

### Close competitors today

- **Map Social:** a live map with posts, real planes and a count of people looking at it. ([App Store](https://apps.apple.com/us/app/map-social-world-live-map/id6749263650))
- **WorldTap:** tap to score points for your country on a shared globe. ([site](https://www.worldtap.io/))
- **Globe4Gamers:** gamers pinned on a live 3D globe. ([site](https://globe4gamers.com/pages/about))

So the globe alone is not the new part. The game on top of it has to be.

## Is the live globe possible?

Yes. Each part, from easy to hard:

| Part | Possible? | Notes |
| --- | --- | --- |
| 3D globe with live lights | Yes | MapLibre is free, open source and draws a globe in a web page. ([MapLibre](https://maplibre.org/projects/gl-js/)) Its version for native apps did not have the globe yet when checked. ([roadmap](https://maplibre.org/roadmap/maplibre-gl-js/globe-view)) |
| People moving while the app is open | Yes | The phone asks permission, then shares location. |
| People moving while the app is closed | Yes, but harder | Needs a store app. Google must approve background location, and it must be central to what the app does. ([Google Play](https://support.google.com/googleplay/android-developer/answer/9799150)) |
| Players on planes | Partly | A phone needs in-flight wifi to send anything. If it has it, fast movement can switch the light to a small plane. |
| All real planes in the sky | Yes, at a cost | Free feeds such as OpenSky are for non-commercial use, so a business needs a paid licence. ([OpenSky](https://openskynetwork.github.io/opensky-api)) |

## Keeping it safe

No app can promise that nobody will ever misuse it. The way to get close is to never hold the dangerous information.

- **Six dating apps** let researchers work out where a user was, some to about 2 metres, even where the app itself only showed a rough distance. Rounding the location was the fix. ([TechCrunch](https://techcrunch.com/2024/07/31/bumble-and-hinge-allowed-stalkers-to-pinpoint-users-locations-down-to-2-meters-researchers-say))
- **Strava's** activity map had no names on it, and it still revealed military bases and patrol routes. ([BleepingComputer](https://www.bleepingcomputer.com/news/technology/fitness-tracking-app-accidentally-exposed-military-bases/))

Rules for our game:

1. Off until the player turns it on, with one tap to disappear.
2. The phone rounds the location to a large area (about a city) **before** sending. The exact spot never reaches us.
3. Show it with a delay, and only where enough players are nearby to blend in.
4. No location history, and no names next to lights.
5. No free chat between strangers in the first version.
6. Adults only at first.

## Law and app stores

This is general information, not legal advice. Get a lawyer to check before a public launch.

- **Israel:** a stricter privacy law took effect on 14 August 2025. ([Library of Congress](https://www.loc.gov/item/global-legal-monitor/2025-11-17/israel-amendment-to-privacy-protection-law-goes-into-effect/)) Some location data counts as highly sensitive, and minors generally need a parent's consent. ([Chambers](https://chambers.com/practice-guides/guides/data-protection-privacy-2026/israel/law-and-practice))
- **Other countries:** a worldwide game also has to follow the rules where its players live, such as the EU's GDPR.
- **Apple:** apps where users post content need filtering, reporting and blocking. ([Apple](https://developer.apple.com/app-store/review/guidelines/))
