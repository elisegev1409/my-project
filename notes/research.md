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

## Added on 29 December 2026

The answers built on these are in [what is possible](possible-or-not.md).

| Subject | Fact | Source |
| --- | --- | --- |
| Clothes online | Google lists more than 50 billion products, and can show billions of clothes on a person's own photo. | [Google](https://blog.google/products-and-platforms/products/shopping/google-shopping-ai-mode-virtual-try-on-update/), [Digital Commerce 360](https://www.digitalcommerce360.com/?p=1341977) |
| Spotify | Not allowed inside games. Plays only for Premium users. New apps get five users until Spotify approves more. | [rules](https://developer.spotify.com/policy/complying/), [policy](https://developer.spotify.com/partner/documentation/policy), [TechCrunch](https://techcrunch.com/2026/02/06/spotify-changes-developer-mode-api-to-require-premium-accounts-limits-test-users/) |
| YouTube | The player must be at least 200 by 200 pixels. An app that played it in the background was rejected by Google Play. | [YouTube](https://developers.google.com/youtube/terms/required-minimum-functionality), [example](https://issues.apache.org/jira/browse/CB-11935) |
| A song on a post | Feed.fm offers short pieces of songs from major labels for social apps. Warner Music was the first partner. | [Feed Clips](https://www.feed.fm/clips), [Social Media Today](https://www.socialmediatoday.com/press-release/20251114-warner-music-group-and-feedfm-partner-to-bring-premium-music-clips-to-apps) |
| Poses | A single pose is not protected. A two-second piece of a dance may be. That case ended in a settlement in 2024. | [Nova Southeastern](https://copyright.nova.edu/dance), [Bloomberg Law](https://news.bloomberglaw.com/us-law-week/revived-fornite-suit-could-spawn-rare-choreography-copyright-law), [Justia](https://news.justia.com/choreographer-settles-copyright-lawsuit-concerning-fortnite-dance-emote) |
| Cars | The owner picks the brand, signs in and agrees. The app can then read make, model, year and the car's number. | [Smartcar](https://smartcar.com/docs/connect), [permissions](https://smartcar.com/docs/api-reference/permissions.md) |
| Real or AI photo | Meta's detector missed 55% of 40 AI pictures after cropping. | [Cybernews on a Reuters test](https://cybernews.com/ai-news/metas-ai-detector-misses-some-cropped-images/) |
| Real person | A short selfie video can be checked for printed photos, screens, masks and deepfakes. | [Amazon](https://aws.amazon.com/rekognition/face-liveness/) |
| Colors | Two trend companies named "Luminous Blue" the color of the year 2027. TikTok is mostly black, Instagram pink and purple, Snapchat yellow, so a strong blue with warm colors is still free. | [WGSN](https://www.wgsn.com/en/wgsn/press/press-releases/wgsn-and-coloro-reveal-colour-year-2027-luminous-blue-and-s-s-27-key), [FashionUnited](https://fashionunited.com/news/fashion/wgsn-and-coloro-name-luminous-blue-colour-of-the-year-2027/2025042965718) |
| Finding AI pictures | SAFE is a small open network (about 1.4 million numbers) that looks for the traces of picture generators. We tested it ourselves, see [what is possible](possible-or-not.md). | [SAFE](https://github.com/Ouxiang-Li/SAFE) |
| Google Play | New personal accounts need a closed test with 12 people for 14 days. | [Google](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en) |
| Building the real app | Claude Code can write one app for iPhone and Android. | [MobiLoud](https://www.mobiloud.com/blog/how-to-build-a-mobile-app-with-claude/), [Expo](https://expo.dev/articles/building-with-ai-agents/build-mobile-app-with-ai-coding-agents) |

## Added on 29 December 2026, evening

| Subject | Fact | Source |
| --- | --- | --- |
| Waze with AI | Since 13 July 2026 you can talk to Waze to find a place or report a closed road. It also got a motorcycle mode and a "less chatty" mode. | [Google](https://blog.google/waze/waze-updates-gemini-motorcycle-mode/), [The Next Web](https://thenextweb.com/news/waze-gemini-less-chatty-motorcycle-mode) |
| Google Maps with AI | Since 12 March 2026 it shows the way in 3D with houses, lanes and lights, and you can ask it questions. More than 5 million traffic updates every second, more than 10 million driver reports a day. | [Google](https://blog.google/products-and-platforms/products/maps/ask-maps-immersive-navigation/), [IT Brief](https://itbrief.news/story/google-maps-adds-ai-chat-3d-immersive-navigation) |
| The screen of the car | Apple checks every app before it may use CarPlay. | [Apple](https://developer.apple.com/documentation/carplay/requesting-carplay-entitlements.md) |
| Price of navigation | Mapbox: 100 drivers and 1,000 trips a month free, then $0.30 per driver and $0.08 per trip, cheaper with more trips. | [Mapbox](https://www.mapbox.com/pricing.md) |
| Age limits | Australia blocks under-16s since December 2025. More than 20 countries had laws or plans in July 2026, five were in force, most for under 15 or 16. Britain announced a ban for under-16s in June 2026. | [Reuters, 8 December 2026](https://theprint.in/world/factbox-from-australia-to-europe-countries-move-to-curb-childrens-social-media-access-22/3120829/), [AFP](https://english.ahram.org.eg/News/572691.aspx), [Gulf News](https://gulfnews.com/technology/which-countries-are-banning-social-media-for-children-1.500575457) |
| Older people and fashion | Over-50s paid for 41% of clothes, shoes and accessories in Britain, in an older study by Kantar. In the United States, middle-aged people are more likely than young adults to buy clothes online (survey of August 2026). Trend company Stylus writes that they spend more on fashion than younger people. | [Marketing Week](https://www.marketingweek.com/how-women-aged-over-50-shop-for-fashion/), [Stylus](https://stylus.com/fashion/gen-x-plus-styling-the-big-spenders), [eMarketer](https://www.emarketer.com/content/middle-aged-shoppers-more-likely-than-young-adults-buy-clothes-online) |
| Streets of cities | 3,267 cities with every road, from OpenStreetMap, taken on 1 May 2020. | [index-large-cities](https://github.com/anvaka/index-large-cities) |
| Movements | 2,548 recorded human movements, free to use, from Carnegie Mellon University. The jumps, flips and dances in the app are made from them. | [CMU](http://mocap.cs.cmu.edu) |

Where the pictures and maps in the app come from is in the [licenses](../code/app/licenses.txt).

## Added on 30 December 2026

**Fees and returns.** What others take, what comes back and who has to deal with it: [what is possible](possible-or-not.md#we-are-between-the-buyer-and-the-store-is-that-a-problem).

**Games that are played for years**

- **Clash of Clans:** since 2012. People stay because of their clan.
- **World of Warcraft, houses:** about 50 houses are one neighborhood, with tasks for everybody and a shared bar that fills up every month.
- **PUBG Mobile, Home:** your own house with levels, and since January 2025 two players build next to each other.
- **Heartopia:** more than 130 million dollars and about 37 million downloads until August 2026.

**Dances since 2020.** Many have a known author: Savage (Keara Wilson), WAP (Brian Esperon), Renegade (Jalaiah Harmon), Say So (Haley Sharpe). That is why we don't copy them.

**Movement.** Microsoft's Rocketbox library also has 471 recordings of real movement, with hands and fingers, under the MIT license. Our new poses and nine dances are built on them.

## Added on 31 December 2026

### How games make a season

| What | How others do it |
| --- | --- |
| **How long** | Mostly 2 to 3 months. Fortnite's pass runs [about 10 to 12 weeks](https://igitems.com/post/fortnite-battle-pass-cost-tiers-and-is-it-worth-it) |
| **One theme for everything** | Fall Guys: [one theme goes through the levels and the costumes](https://www.pushsquare.com/news/2020/08/interview_fall_guys_devs_on_ps_plus_post-launch_support_and_craig_charles) |
| **Where the theme comes from** | From playing. The makers of Fall Guys tried a round where you climb castle walls, it was fun, and [the season became medieval](https://gamedeveloper.com/design/q-a-designing-for-seasons-in-bumbling-platform-royale-i-fall-guys-i-) |
| **What they sell** | A pass for about 9 dollars, and single looks in a shop. Whoever plays through Fortnite's pass [gets enough coins back for the next one](https://www.fortnite.com/battle-pass?code=CV&lang=en-US) |
| **A fashion game** | Dress to Impress had [14 updates in 12 months, 3 of them big](https://allthings.how/dress-to-impress-updates/). Its summer in Brazil ran [from 4 July to 29 August](https://allthings.how/dress-to-impress-events-schedule/) |
| **How fashion does it** | The people who predict colors work [two years ahead](https://wgsn.com/en/blogs/wgsn-coloro-how-key-colours-are-chosen). They pick [50 colors for a season, and five become the key colors](https://apparelnews.net/news/2023/jun/08/wgsn-and-coloro-unlock-their-keys-to-color) |

**Our plan for a season. Elliot has not decided yet**

- **10 weeks. One mood, five colors, one world.** Example: "After the rain", with wet streets, silver, moss green and a yellow coat.
- **Weeks 1 to 9:** a new small theme every week, all in the same mood. Three times the closet falls from the sky, and people make themes for the next season.
- **Week 10:** the big final, the look back, and the building days of the group.
- **What we sell:** a pass for the season with lights, poses and things for the house. Never votes and never real clothes that are only there for a few days, so nobody has to buy in a hurry.
- **The theme** comes from three places: what people wear more and more in the app, what they made in the closet game, and what is new in fashion. We choose it half a year before.

### How fashion ads show clothes

- **The pose fits the piece.** Jackets are worn open with a hand in the pocket or closed with a hand at the button. Skirts and dresses have to move, so the model walks. Jeans are shown from the side and from behind. Only walking shows [how a piece moves](https://stylitics.com/resources/blog/ai-pose-control-for-fashion/).
- **One star, and the rest is quiet.** One piece has the color, everything around it steps back.
- **Calm bodies.** Weight on one leg, shoulders down. The [hands and feet](https://www.profoto.com/at/en/studio-solutions/tips-tricks/5-tips-on-posing-your-model-during-a-photoshoot) decide if a picture looks still or full of movement, so the hands always have something to do: pocket, hip, collar.
- **Real customers** next to models. The Showroom has both.

**Four ideas that could be better. Elliot has not decided yet**

| Idea | What you see |
| --- | --- |
| **A. One piece, three people** | The same jacket on three bodies and three ages. You pick the one who looks most like you |
| **B. The honest walk** | The person walks towards you, turns, sits down. You see how the cloth really falls |
| **C. Now you** | You hold your finger on the screen, and the ad turns into you, in that piece |
| **D. With your closet** | The ad shows the piece together with three things you already own |

Claude would start with B and C.
