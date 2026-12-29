# Decisions and notes

Newest first. Each entry has the date, what was decided, and why.

## 2026-12-29, second list

Elliot tried version 5 and said it looks cheap. Version 6 is the answer: the look was built new, and these parts were added.

**Decided by Elliot**

- **Clothes have to be yours.** Nobody may scan clothes in a dressing room and add them to their closet. You show your room first, and new clothes have to be photographed there.
- **You can buy through us.** If a store ships, you order inside the app. What you buy is in your closet by itself, marked Original.
- **You walk into stores with your character.** You try clothes on there, on the character only, and they stay in the store. Everyone in the store sees everyone else.
- **Nothing made by AI is allowed:** no photos, videos or profiles. The app has its own detector.
- **Your own room,** with a bed and a closet. It is made from your photo or video. When you go to sleep, your character lies in that bed.
- **Cars are in, up to two.** You drive your own car on the map, and other people who drive with the app see it. For now he calls this part "Waze".
- **"Close friends only"** as a choice for who sees something.
- **The look:** much more real, much more detail, "I want to grab it". Detailed 3D, real materials, reflections, glow, color grading, light from the surroundings, particles and light beams.
- **The background moves again,** like the wormhole in an early version, but better.
- **Far more colors,** our own ones that people recognize.
- **Real clothes** on the app, like on the website of a shop.
- **The fire has to be real:** flashing, with sparks and movement.
- **The comments above the head are back,** joined with the lines of version 5.
- **People have to move like people,** not like robots.
- **The map has to be realistic enough to use for driving,** with the real buildings.

**Chosen by Claude. Elliot can change any of it**

- **No bikinis, also not for close friends.** The characters can carry a real person's face, so a picture like that could be made of somebody who never agreed to it. A close friend can take a screenshot too. The covered beachwear is there, and "Close friends only" works for every outfit.
- **The driving part is called "Drive".** Waze is Google's brand, so we can't use the name in public.
- **Our colors:** a strong, bright blue, with orange, pink, aqua and yellow. No other big app has that mix. See [research](research.md).
- **Tel Aviv is the first city with every real street and house.** The other 17 follow when we have the data or a map service.
- **How the clothes check works:** see [what is possible](possible-or-not.md). Clothes that don't match your room are not lost. They wait, hidden, until you show them at home.
- **A car needs a live video as proof.** The number plate is never shown to anybody. Your car is not visible in the first and last 300 meters of a trip.
- **Friends meet at the beach of Tel Aviv** now, with small colored houses.
- **The example clothes** are photos we are allowed to use in the demo. Real stores will bring their own.

**No answer yet, so not built:** selling poses, and a song on every post.

## 2026-12-29

Elliot tried version 4 and sent a long list. Version 5 is the answer to it.

**What was wrong**

- **The app stopped after a few minutes.** In our tests version 4 kept about 18 MB for every outfit you swiped past and never gave it back, so a phone fills up. Version 5 was built new around this. It keeps a few people in memory and gives the rest back. In a test with 112 outfits and every part of the app, the memory rose at first and then stayed level.

**Decided by Elliot**

- **A closet you fill yourself.** Scan clothes all day, piece by piece or a whole pile. The app mixes outfits from what you own. Every outfit is in the closet too.
- **You decide who sees what:** your closet, your days, and how far back. You can hide the days and show only the clothes you pick.
- **A calendar of every day's outfit.**
- **The AI is a person you talk to,** not a button with "AI" on it. A bro, a bestie or someone you describe, with a girl's or a boy's voice. It stops at once when you start talking.
- **A fashion library** of the whole world and all of history, inside the app.
- **Your light gets richer with your rank,** like the rewards for Conqueror in PUBG Mobile, with new ones every season.
- **"Dress me" is in, his way.** You sign up for it. Ideas come to you alone, you say yes or no, and you see where to buy it. Your public character only wears it after you scanned the real thing. This replaces "Dress a stranger".
- **Shops and small creators can pay** to have clothes shown on a mannequin.
- **No more space backgrounds with things flying in.** All places are new: calm, colorful, bright, and steady behind the person.
- **Tap a person's light** to see who they are and whether they are in a battle, and vote right there.
- **The map is as detailed as we can make it,** and you can walk or drive to a place inside the app.
- **Every hashtag leads somewhere.** A city flies you to the globe. Everything else opens its own page. Sport is split into exact ones, such as #Soccer outfit.
- **What I'm doing** floats above your head, also sleeping.
- **A page for what is trending, and walls where people talk all the time:** one for every city, every country and the globe.
- **Hold a comment to translate it.**
- **Your light is never at your home, and it is optional.** Friends may see an area or a street if you allow it, never the house.
- **Shops belong inside the city.** The list by distance is only shown when the app knows where you are.
- **"Follow me" is a game now,** see "Light trail" in the [game design](../plans/game-design.md).
- **Who reaches the top 100 of the globe can't hide the outfits,** but can hide the face.
- **Photos of clothes must be real,** not AI or a green screen. Choosing from your own closet is always allowed.

**Chosen by Claude. Elliot can change any of it**

- The seven lights: Spark, Glow, Prism, Aura, Halo, Crown, Legend. Season 1 is called "Glass garden" and ends on 28 February 2027.
- The companion is called Nova until you change it.
- The thirteen places, the 18 poses, and all prices in demo coins.
- Paid outfits never count as votes, and always say "Paid".
- **No bikinis or underwear on the characters.** They look real and can carry a real person's face, so someone could use it to undress another person. There is covered beachwear instead, with an ocean deck around it.
- **Clothes from a faith or a ceremony** are shown and explained in the library, but can't be tried on.

**Asked first, not built:** cars on your page, selling poses, Spotify or YouTube, a song on a post, and "clothes that are not online are not allowed". Answers are in [what is possible](possible-or-not.md).

## Still open

- A name for the driving part, instead of Waze.
- Selling extra poses: yes or no?
- A song on every post: yes or no?
- **The map of the whole world.** Elliot asked on 29 December 2026 whether every city and street is in, because a lot of what comes next needs it. The answer is no: only Tel Aviv is complete. How it can be done is in [what is possible](possible-or-not.md). Claude suggests doing it before anything else that needs places, such as stores and driving.
- Do people also have to show their room before they post, or only for clothes?
- Ideas 7 to 10, and which [mini-games](../plans/mini-games.md) to build.
- How shops pay, and how much.
- How players get coins: by winning, with real money, or both. In the demo it is only winning.
- Who gets punished for a snipe. Suggested: fake accounts and sellers, not the player who received the votes.
- Keep the blackout near the end of a battle, now that it is only for suspense?
- May players charge each other money for votes? Elliot suggested it. Claude advises swaps only. See [game design](../plans/game-design.md).
- The other lines we do not cross. Waiting for Elliot's yes.
- What to build next: real accounts and real votes between friends is suggested.

## 2026-12-28

- **Everything for this project is stored in this GitHub repository.** That covers notes, plans and code, so it is all in one place.
- **The repository is private.** Only the owner and people they invite can see it.
- **The project is a worldwide social phone game with a live globe.** Players opt in to appear on it. It has to be fun and connecting, not a dopamine trap.

- **It is played sitting down, in short rounds about every 15 minutes.** The thrill should feel like posting on TikTok or Instagram, not like exercise.
- **The core is popularity battles, as in PUBG Mobile.** Two strangers of similar rank, and other people decide who wins.
- **Rankings go up from city, to country, to the world.** Seasons are likely.

- **People battle with a character, not a photo post.** They dress it themselves, with clothes and a face taken from photos.
- **Getting people to vote is the game.** Posting on TikTok, stories and WhatsApp groups are all welcome. This replaces the earlier idea that strangers' votes should count most. Fairness now comes from matching people with a similar reach.
- **Seasons last a couple of months, then restart.**

- **The cartoon design is out.** Characters must look as realistic as possible.
- **The look is black with strips of light in many colors**, like the versus screen in PUBG Mobile.
- **The app has a swipe feed of outfits and a calendar of what you wore.**
- **Battles are for anyone**, also friendly ones, not only for the ranking. Likes get a ranking too.

- **Snipes are not ours.** Players may arrange them among themselves, but the app does not offer, run or allow them. This corrects an earlier note. The snipe button is out of the app, and votes now count right away.
- **New ideas are suggested first.** Elliot says yes or no, and only then are they built.

- **Every vote is a light.** Approved and built. Each vote flies in as a strip of light and lands on the person it is for. In the blackout all lights are white.
- **Theme of the week, not of the day.** A day is too short to prepare or buy clothes. It closes Sunday at 18:00 UTC, and the next theme is announced a week ahead. Claude chose that time and the first themes, "One color, head to toe" and "Denim on denim".
- **Entrances: some are bought, some are earned.** Earned ones only come with a high rank and can't be bought, so people know it is a high-ranked player. Claude chose the eight entrances and their prices in demo coins.
- **An AI stylist is part of the app.** It designs a whole outfit from what you ask for.
- **Battles, entrances and effects have to look very futuristic.**

- **Clothes are real clothes, not futuristic ones.** Everyone wears what they really wear. The futuristic part is the theme you come in with: fire blowing back from the character, lightning, a ball of light, holograms. This corrects the futuristic outfits from earlier the same day. The visors are gone too, because they looked like glowing red eyes.
- **Comments are lines of light above the person** (the hive). People like or dislike them, and liked ones come to the front.
- **A guard removes insults, threats and shaming**, in any language. Nobody may be put down for who they are.
- **Everyone chooses who they are:** she, he, they or their own words, and their culture. Every body can wear everything. Skin follows the person's own photo.
- **Everyone has a page theme:** ten seconds, a song, and the character as a see-through hologram. You can come in with a bestie, partner, bro, coworker and others.
- **The character shows if you are walking or standing.**
- **You can turn every character** by holding and moving sideways.
- **Friends have a small world** with houses and closets. You decide who may come in.
- **Every page has its own moving background**, with more light and not only black.
- **Leagues go city, country, continent, globe.** The top 100 of each earns an entrance. Claude chose which: City lights, Aurora, Zero gravity, Crown of light. Continents are Africa, Asia, Middle East, Europe, North America, South America, and Claude added Oceania. Istanbul is counted in the Middle East for now.
- **A second ranking where everybody has a place.** Claude designed it as "Your 30".
- **The globe:** every person is a light. You can go into a city and see people and shops.
- **Shops can pay to be shown**, with logo, address and clothes. Claude added: everything paid is marked "Paid".
- **New clothes go on the character right away.** The app asks "is it this one?", asks about the back, and asks again before it goes live.
- **City and style names are hashtags** that open a feed.
- **Pictures leave the app only through "Share outside",** and only about yourself.
- **"Dress a stranger" is not built.** Elliot wants people to sign up to get ideas instead. (Built his way on 29 December.)
