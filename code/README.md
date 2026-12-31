# Code

| Folder | What it is |
| --- | --- |
| [app](app/index.html) | The app, version 9 |
| [tools](tools) | Scripts that prepare the people, clothes, places, cities, cars and pictures. `tools/v9` has the newest ones, `tools/v8` and `tools/v7` the ones before |
| [tests](tests/press-everything.mjs) | Scripts that play through the app and look for errors |
| [demo](demo/index.html) | The first cartoon demo. Kept for history. |

To run the app on a computer, open a terminal in `code/app`, run `python3 -m http.server 8123`, then open `http://localhost:8123`. The AI, the companion's voice and meeting real people only work when the app is open inside Claude. Elsewhere it uses simple rules and pretend people.

## The app

| File | What it does |
| --- | --- |
| `stage.js` | The live 3D stage: people, cloth, light, shadows, turning. It keeps few people in memory and gives everything back |
| `film.js` | The camera: glow, reflections, soft background, light beams, film colors |
| `tunnel.js` | The tunnel of light behind the people. It never stops moving and takes over each person's colors |
| `set.js`, `furn.js`, `room.js`, `store.js`, `garage.js` | Places that are really built in 3D: a bedroom, a store, a garage, with their furniture |
| `worlds9.js`, `sets2.js`, `club.js` | The 14 worlds a post can stand in: desert, pool, crystals, paper, studio, club, stadium, alley, court, sneaker vault, arches, balloons, flowers, dressing room |
| `stores9.js` | 54 store marks drawn by us, and the world that is built out of a logo, also out of your own |
| `garm.js`, `looks.js` | The clothes: sewn garments on the body, cloth that moves, prints, buttons, stitches, and which cut fits to what |
| `shoes9.js` | Kinds of shoes and the shoe studio |
| `feel9.js` | "Feel it": stroking a piece, the shaking, the sound, the wind |
| `ads9.js` | The Showroom: paid posts, real photos and videos, "Put it on me", the world of your own store |
| `plans.js`, `wx.js` | The calendar with friends, and the weather |
| `street.js`, `houses.js` | Streets with seven kinds of houses, your own house and garden, living together, and the place of the group with its building days |
| `home.js` | The home page, and choosing a world |
| `core.js`, `start.js` | What the app remembers, windows, tabs, starting up, meeting people who are here right now |
| `feed.js`, `page.js`, `battle.js` | The feed with its seven lists, a person's page with closet and days, the battle over three days |
| `algo.js` | The algorithm: the order of the feed, what it learns, the three dots, "Why did you wear this?", the shop feed |
| `buy.js` | Pressing the clothes, the store's own page, following a parcel there and back |
| `storm.js` | Style storms and the world tour |
| `season8.js` | What lifts you in the feed, the game that makes the themes of the next season, the look back at the end |
| `rank.js` | The ranking: who meets whom, what a battle is worth, the season, the tables of cities and countries |
| `watch.js` | One live battle seen up close, with help buttons |
| `signals.js` | Signals, public gatherings, sleeping as "Do not disturb", the question about the age |
| `together.js` | Two people who really touch: hug, fist bump, high five |
| `moves.js`, `eyes.js` | The big moves with their effects, and fire out of the eyes |
| `fun.js`, `pals.js` | Things to do with friends: dance, ball, fireworks together, photo. Dress code, the bubble, saying something, questions on a signal, music lists |
| `mroom.js` | Music rooms with a host |
| `meet.js` | Meeting somebody in a city: writing, a call without a face, sealed notes, and the strict guard |
| `biz.js` | Promoting clothes for a sum, and models |
| `show.js`, `fx.js`, `lights.js` | How people arrive, fire that is really calculated, other trails, votes as light |
| `talk.js` | Comments on lines of light above the head, and the comment guard |
| `live.js` | Live battles to help in, hashtag pages, trending, comment walls, news |
| `world.js`, `world3d.js`, `city3.js`, `cities.js`, `marks.js`, `lights-world.js` | The globe with the beams of the battles, 1,000 cities, traffic, known buildings, walking and driving there. `city3.js` grows the houses along the real streets |
| `cars.js`, `drive.js` | Cars, your garage, the way with directions and voice, other drivers |
| `shopin.js` | Walking into a store, trying on, ordering |
| `friends.js` | The beach, who's where, talking, plans |
| `me.js`, `closet.js`, `days.js`, `rooms.js` | The Me tab, the closet, the calendar, your own room |
| `real.js`, `art.js`, `cloth.js` | The list of real pieces, pictures of clothes, fabrics |
| `scan.js`, `scanui.js`, `faces.js` | Reads a photo: finds the body, face and clothes, and puts them on the character |
| `really.js`, `mine.js` | Is this photo real, or AI? Are these clothes yours, and in your room? |
| `dress.js` | Getting dressed by others, the guard against joke outfits, going live, sharing outside |
| `lib.js`, `libdata.js` | The fashion library: 228 styles in 20 groups |
| `pal.js` | The companion: talks, listens, stops when you speak, dresses you and designs your room |
| `poses.js`, `places.js`, `song.js`, `data.js`, `data6.js`, `meta.js` | Poses, old still places, songs, demo people, clothes and shops, facts about the 3D people |
| `people`, `wear`, `wear3`, `places`, `pics` | 21 people with their movements and the streets of 1,000 cities, 242 pieces of clothing with 46 kinds of shoes, the 47 sewn cuts for both bodies, places and house fronts, small pictures |
| `m_*.js`, `tf-bundle.js`, `car.js`, `garb.js` | The scanner, the AI detector, the car and the sewn clothes. They load only when somebody needs them |

**The version online has fewer files.** `tools/v9/bundle.py` puts the many small scripts together into a few, because an artifact can hold 512 files at most. Nothing else changes.

Colors and buttons are in `skin.css`. `style.css` and `more.css` hold the layout.

## The tests

They need `npm install playwright` and Chrome, and the app running on port 8123.

| Test | What it answers |
| --- | --- |
| `press-everything.mjs 5` | Does anything break when everything is pressed at random for five minutes? |
| `going-down.mjs 250` | Does everything still answer after 250 outfits down the feed? |
| `long-evening.mjs 14` | Does the memory stay level when every part is used again and again? |
| `pictures-kept.mjs`, `memory-per-part.mjs`, `memory-inside.mjs` | Which part uses memory, and what is it made of? |
| `no-3d.mjs`, `no-3d-new-places.mjs` | Does it work on a phone without 3D, and does it come back when the phone takes the 3D away? |
| `two-phones.mjs` | Do two people see each other in a store and on the road? With a stand-in for the connection |
| `my-room-or-not.mjs folder` | Do clothes from my own room go in, and do clothes from another place wait? |
| `every-page.mjs` | Opens all 103 pages once: any errors, does anything stick out on the side? Also with `NO3D=1`, `W=360 H=640` and with pictures |
| `first-tips.mjs` | Does each small tip come at the right moment, and only once? |
| `ai-meeting-and-asking.mjs` | Does the guard stop bad messages, and are people under 18 kept out? With a stand-in for the AI |
| `home-button.mjs` | Does the Home button bring you home at once, from 15 different places? |
| `next-post-ready.mjs` | Is the next post with its world ready before you swipe? |
| `ads-with-real-files.mjs`, `own-logo.mjs`, `put-it-on-me.mjs` | Do a real photo, a real video and an own logo work? Put your own test files where the script says |
| `scan-a-jacket.mjs` | Does a jacket from a photo sit on the character, with its sleeves? |
| `hands.mjs`, `wrists.mjs`, `people-close-up.mjs`, `cloth-moving.mjs` | Pictures of hands, wrists, clothes from close by and cloth in motion, to look at |
| `worlds.mjs`, `store-worlds.mjs`, `feed-lists.mjs`, `walking-in-your-world.mjs`, `first-moment.mjs`, `pages-side-by-side.mjs` | Pictures of all worlds, of the worlds of the stores, of a feed list, of walking, of the first seconds, and of any pages next to each other |
| `whole-battle.mjs` | Plays one battle over three days, from the start to the next one |
| `houses.mjs`, `pictures-of-steps.mjs out steps/friends.js` | Pictures of the houses, and of any list of steps from the folder `steps` |
| `what-changed-online.py` | Which files are new or changed compared with the version online? |
| `from-the-old-version.mjs` | Does somebody who used the version before find everything again in the new one? |
| `new-parts-without-3d.mjs` | Do the parts that came with version 7 work on a phone without 3D? |
| `drive-anywhere.mjs out "New York:car:15"` | Drive or walk in any city, with pictures |
| `trees-on-the-road.mjs Paris` | Does any tree stand on a lane? |
| `standing-still.mjs Tokyo` | How long does the phone stand still while a city is built? |
| `where-the-time-goes.mjs Tokyo` | Which part of the code takes the time? |
| `hug.mjs`, `moves.mjs`, `eyes.mjs`, `friends-fun.mjs`, `globe.mjs` | Pictures of hugs, moves, eye fire, the beach and the globe, to look at |
| `driving.mjs` | Does the car stop at a red light? With pictures from all four cameras |
| `real-or-ai.mjs 30 folder` | How many pictures in a folder does the detector refuse? |
| `tab-speed.mjs`, `city-speed.mjs`, `sharpness.mjs` | How fast is it on a weak machine, and does it help itself? |
| `ai-and-voice.mjs` | Do the companion, the voice, the guard and translating work, with stand-ins for the AI? |
| `scans.mjs`, `scans-closet.mjs` | Do photos end up in the closet and on the body? |
| `strict-rules.mjs` | Does it work under the strict rules of the hosted page? Start `strict-rules.py` first. |
| `screens.mjs`, `any-screen.mjs`, `wide-screen.mjs`, `city-pictures.mjs` | Pictures of any screen or any spot in a city, to look at. For `city-pictures.mjs`, copy `city.html` into `app` as `c.html` first. For `moves.mjs`, copy `people.html` into `app` as `w.html` first |

## The tools

**New in version 9**

- **The clothes** (`v9/clothes`): `garms.py` holds the sewing patterns, `sim.py` sews them and drops them on the body, `exp.py` writes them for the phone, `shoe.py` makes the shoes, `skin.py` the hands and the skin. The bodies come from MakeHuman (CC0).
- **The catalog:** `cuts9.py` says which piece has which cut, `photo.mjs` photographs all 242 pieces, `packwear9.py` packs the pictures.
- **Pictures of worlds, posts and poses:** `stills.mjs`, `post-pictures.mjs`, `posepics.mjs`, `entrances.mjs`.

**From version 8:** `life8.py` and `poses8.py` build the living poses out of recordings, `dance8.py` the dances, `strut8.py` the walk of the fashion show. `crowd.mjs`, `atlas8.py` and `atlasd.py` photograph our own 3D people for the audience and the club, `posepics.mjs` makes the small pictures of the poses. `chk/names.mjs` finds names that two scripts both use, and names that don't exist.

They need Blender as a Python module and the Rocketbox library. The folders at the top of each script are those of the computer they were made on.

- **People and movements:** `cmu.py` and `emotes.py` move recordings from Carnegie Mellon University to our people. `rb.py`, `limb.py`, `pack.py`, `meta5.py`, `moves6.py`, `packsmall.py`
- **Clothes:** `packwear.py` packs photos of real pieces. `garb.py` sews the robe, turban and others with its own cloth simulation, `packgarb.py` packs them
- **Cities:** `v7/streets` cuts 1,000 cities out of the open street data: `idx.cc` and `cut.cc` read it, `real.py` and `extra.py` make the streets, `water7.py` the coast, `packx.py` packs them. `tlv.py` turns the open map data of Tel Aviv into streets and houses. `facade.py` and `packfac.py` make the house fronts, `leaf.py` the leaves. `streets.py`, `water.py` and `city5.py` are for the other 17 cities
- **Cars:** `car6.py`, `carlod.py`
- **The detector:** `packsafe.py` packs the network, `safe_eval.py` measures it
- **Pictures:** `people-pictures.mjs`, `arrivals.mjs`, `place-pictures.mjs`. **Rank lights:** `emblems.py`

## What is pretend

The other players, votes, comments, shops, prices, orders, coins, viewers and past days are pretend. Real people see each other only in stores and on the road, and only while they have the page open. Photos stay on the device. The AI sees a photo only to name the clothes, or to check that it is real and yours, after you allow it. Credits are in [licenses](app/licenses.txt).
