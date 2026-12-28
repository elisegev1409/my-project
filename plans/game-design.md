# Game design: Popularity Battles

This is the main design now. Numbers marked * are starting guesses to test with real players.

## In one sentence

Dress a character that looks like you, get matched against someone of your rank anywhere on Earth, and get everyone you know to vote for you before the time runs out.

## What Elliot asked for

- Played sitting down, on a phone. No running or moving around.
- The same thrill as posting on TikTok or Instagram and seeing how it did.
- Short, with a reason to come back about every 15 minutes.
- Battles like the Popularity Battle in PUBG Mobile, where people help you win.
- Matched by rank. A high rank never meets a low rank.
- Rankings for city, country and the whole world, going up and up.
- A character you dress yourself, with your face scanned onto it if that is possible.
- Clothes taken from a photo: the app finds the shirt and pants and puts them on the character.
- Seasons that last a couple of months, then restart.
- **A swipe feed of outfits**, like TikTok and Instagram. Likes there add to your popularity.
- **A calendar.** Tap a day to see what you wore, the likes, how the battle went, and which styles people like most.
- **Realistic characters**, as real as possible. No cartoons.
- **The look:** black, with strips of light in every color coming in from the sides. Futuristic, colorful, fast and swipeable.
- **Battles between anyone:** two neighbors or two strangers, not only for the ranking. A ranking of likes too.
- **Getting votes is the game.** Players post on TikTok, share stories, and make WhatsApp groups to help each other. Stories grow out of that inside the app.
- **Snipes are not ours.** Players may arrange them among themselves, but the app does not offer, run or allow them. See [Snipes](#snipes).

## Two kinds of battle

People need time to post and gather votes, so 15 minutes alone is too short for a real campaign.

| | Quick battle | Big battle |
| --- | --- | --- |
| Length | 15 minutes* | 24 hours* |
| Who votes | Strangers, swiping between two characters | Everyone you can bring, plus strangers |
| What it is for | Something to do any time | The main event, and most of the ranking points |

You can play quick battles while your big battle runs. Checking your big battle is also a reason to come back.

## How a big battle works

1. **Match.** Same rank, and a similar number of votes usually brought. Someone with 100,000 followers meets someone like them, not you.
2. **Campaign.** You share a vote link anywhere. It opens in the browser, with no download, so every battle also brings in new players.
3. **Crews.** Groups inside the app that help each other get votes. A vote counts the moment it is given. The app has no way to store votes for later.
4. **Blackout.** In the last hours the score is hidden, only for suspense.
5. **Reveal.** Both counts go up side by side, and someone wins.

## Snipes

A snipe is when a group floods someone with votes at the last moment to help them win. Players do it for other players. It has nothing to do with the app.

- The app has no snipe button, and never sells, runs or promotes snipes.
- Our rules do not allow them.
- They will probably happen anyway. Around PUBG Mobile, outside sellers offer last-minute popularity for real money, although the game restricts boosting. ([seller listing](https://www.playerauctions.com/pubg-mobile-items/292538034i!10x-50k-card--500k-pubg-mobile-popularity-for-last/), [marketplace note](https://gameboost.com/pubg-mobile/items))
- **Suggested, waiting for Elliot's yes:** act against fake accounts and sellers, not against the player who received the votes. Otherwise someone could send a rival a snipe just to get them banned.

## The stories inside the app

The app writes a headline from what really happened, and makes it a card to share:

- **Rivalry:** the third battle between the same two people.
- **Underdog:** a small town beats a capital.
- **Comeback:** behind all day, won at the end.

## The feed

- One outfit fills the screen. Swipe up for the next, double tap to like.
- **Battle** challenges that person. **Try on** puts their clothes on your character.
- Likes and battle votes both make you more popular, and each has its own ranking.
- The feed is made of rounds that end, not an endless scroll.

## Theme of the week

- One theme for the whole world. It closes Sunday at 18:00 UTC*, the same moment everywhere.
- The next theme is shown a week ahead, so people can prepare or buy clothes.
- You enter with one look, and likes decide the ranking.
- First two themes: "Liquid chrome", then "Neon rain".

## Every vote is a light

- Each vote flies across the screen as a strip of light in the voter's color and lands on the person it is for. The score goes up when it lands.
- A big group of votes fills the whole screen.
- In the blackout every light is white and goes to the middle, so nobody can count.
- You choose the color of your own light.

## Entrances

Both people make an entrance before a battle. You can skip it. The winner gets a victory move, and the other person applauds.

| Entrance | How you get it |
| --- | --- |
| Light walk | Free |
| Glitch, Portal, Nano swarm, Meteor | Bought with coins (300, 500, 700, 900*) |
| Aurora | Reach Country rank |
| Zero gravity | Reach World rank |
| Crown of light: wings, a crown and your name in gold | Reach Legends rank |

The last three can never be bought. Coins buy looks and entrances only, never votes.

## The AI stylist

- You ask in your own words, and it designs cloth, colors, light lines and shoes on your character.
- It knows your rank, your light color, the theme of the week and your next opponent.
- If you scanned your real clothes, it can keep them and style around them.
- It uses real AI inside Claude. In the finished app we would connect our own AI service, which costs money per use.

## The calendar

- Every day shows the outfit you wore, or several.
- Tap a day: likes, battle result, and wear it again.
- It works out what people like on you: which style, which color, and whether the likes come from your city, your country or the world.

## The character

| Part | Possible now? | How |
| --- | --- | --- |
| Realistic people | Yes | Our app uses Microsoft's Rocketbox library, which is free for commercial use under the MIT license. ([Rocketbox](https://github.com/microsoft/Microsoft-Rocketbox)) |
| Your face on the character | Yes | Works in our app: one photo, three dots. Services such as Avaturn and MetaPerson also shape the head to match, with paid plans at $800 a month. ([comparison](https://neocortex.link/blog/best-avatar-creators-for-games)) |
| Your clothes from a photo | Yes, color and pattern | Works in our app. The cut stays the character's own. |
| The exact garment in 3D | Getting there | Tools such as Meshy make 3D clothing from reference photos. ([Meshy](https://www.meshy.ai/topics/ai-3d-in-practice/ai-3d-models-virtual-try-on)) Quality and price need testing. |

### Finding the real garment online (Elliot's idea)

1. You take a front photo.
2. The app finds each garment and searches shops for the closest match. Fashion image search services already exist. ([overview](https://fetchfashion.ai/en/blog/best-ai-fashion-search-tools-2026/))
3. It shows the best few: "Is it one of these?" You confirm.
4. If it is not sure, it asks for a side photo.
5. It builds the 3D garment from the shop's pictures and yours, and saves it so the next person with the same shirt gets it at once.

To solve: permission to use shop pictures, and logos. A deal with shops could solve both and earn money, because players could buy what they see.

## Where the thrill comes from

- **Suspense:** the votes stay hidden until the end.
- **Surprise:** a new prompt and a new opponent every time.
- **Status:** your light gets higher, and everyone can see it.
- **Belonging:** your wins also lift your city and your country.

## The climb

| League | You play against | To move up |
| --- | --- | --- |
| 1. City | People of your rank, starting here | Finish the week in your city's top group |
| 2. Country | The best from every city | Finish the week in your country's top group |
| 3. World | The best from every country | Reach the top 100 |
| 4. Legends | The top 100 on Earth | Stay there until the season ends |

- **Matching:** same rank, or one step away at most. If nobody is free, wait for the next round rather than make an unfair match.
- **Points:** the winner takes some of the loser's points. Beating someone above you earns more.
- **City and country tables:** use the average of each place's best 100* players, so a small town can beat a big city.
- **On the globe:** every city is a tower of light. It grows as its players win.

## Seasons (2 months*)

- **Climb** for most of the season.
- **Last week:** World Finals. The last eight battle live on the globe while everyone votes.
- **Restart:** everyone's rank goes back to the start. You keep your character, your clothes and a badge for the highest place you reached.
- Each season has its own theme, look and special clothes.

## Lines we do not cross

1. **People vote on the character and its style, never on the real person.** Likes and votes are for outfits, and there are only votes for, never against. This matters more now that the characters look real. Apple removes apps built on "hot-or-not" style voting on real people. ([App Review Guidelines, 1.2](https://developer.apple.com/app-store/review/guidelines/))
2. **Swapping votes is fine, selling them is not.** "You vote for me, I vote for you" is part of the game. Paying cash for votes ranks wallets, attracts scammers and fake accounts, and kills trust in the ranking. We can sell looks instead: light colors, trails and season themes. Elliot suggested letting players charge each other, so this is still his call.
3. **Every round has an end.** No endless scroll. On 17 December 2026 the EU fined TikTok 1.91 billion euros over addictive design, and ordered an end to infinite scroll. TikTok says it will appeal. ([NPR](https://www.npr.org/2026/12/17/g-s1-160040/eu-fines-tiktok), [Engadget](https://www.engadget.com/2349011/tiktok-fined-2-billion-by-the-eu-for-its-addictive-design/)) That law's strictest rules are for very large platforms, but it shows the direction.
4. **Missing a round costs nothing.** No lost streaks. Reminders are off at night.
5. **Losing is gentle.** Only you see your own losses.
6. **One person, one vote per battle.** Votes count only from a confirmed phone number. Fake votes are the biggest threat to this game.
7. **Only your own face.** A live selfie check, so nobody uses someone else's face. The photo is deleted once the character is made. Face scans count as highly sensitive data under Israel's privacy law. ([ASIS](https://www.asisonline.org/security-management-magazine/latest-news/today-in-security/2025/january/Israel-amenment-13-IPPL/))
8. **No brand logos.** They are removed from scanned clothes. Hermes won a US case over digital versions of its bag. ([Loyola](https://blogs.luc.edu/ipbytes/?p=3209)) Official brand clothes could be a way to earn money later.
9. **Every character is checked** before anyone sees it, with report and block buttons. Adults only at first.
10. **Only your city is used.** No live tracking, which removes most of the location danger.

## What already exists

| | PUBG Mobile Popularity Battle | TikTok LIVE battle | Ours |
| --- | --- | --- | --- |
| Length | A new opponent every 3 days | About 5 minutes, live | 15 minutes or 24 hours |
| Who can play | Players of the shooter game | People who can go live | Anyone with a phone |
| What decides it | Popularity gifts | Gifts and likes | One vote per person |
| Matching | Evenly matched | You invite someone | By rank and reach, automatic |

Sources: [PUBG Mobile 4.0 notes](https://liquipedia.net/pubgmobile/Version_4.0), [TikTok battles guide](https://streamer.guide/guides/tiktok-live-battles)

## Biggest questions

- Can we stop fake votes without making voting annoying?
- Will people get tired of friends asking for votes? A limit on big battles per week may help.
- Will people still care after the first week? The climb and seasons are there for this.

## Ideas kept for later

New suggestions are in [ideas](ideas.md) and [communication ideas](communication-ideas.md). None of them is built until Elliot says yes.

- **Crews of eight** (from "The Eight"): a small team that backs you and battles other teams.
- **World moment:** once a week the whole planet plays one round together.
- **Photo rounds:** the same prompt for the whole world, with people voting on photos.
- **Exact 3D clothes** once the technology is reliable.
