# Code

| Folder | What it is |
| --- | --- |
| [app](app/index.html) | The app, version 5 |
| [tools](tools/all-places.sh) | Scripts that prepare the 3D people, places, cities and pictures |
| [tests](tests/press-everything.mjs) | Scripts that play through the app and look for errors |
| [demo](demo/index.html) | The first cartoon demo. Kept for history. |

To run the app on a computer, open a terminal in `code/app`, run `python3 -m http.server 8123`, then open `http://localhost:8123`. The AI and the companion's voice only work when the app is open inside Claude. Elsewhere it uses simple rules.

## The app

| File | What it does |
| --- | --- |
| `stage.js` | The live 3D stage: people, cloth, light, shadows, turning. It keeps few people in memory and gives everything back |
| `core.js`, `start.js` | What the app remembers, windows, tabs, starting up |
| `feed.js`, `page.js`, `battle.js` | The feed, a person's page with closet and days, the battle |
| `show.js`, `fx.js`, `lights.js` | How people arrive, living fire and other trails, votes as light |
| `talk.js` | Comments on soft lines of light, and the comment guard |
| `live.js` | Live battles to help in, hashtag pages, trending, comment walls, news |
| `world.js`, `world3d.js`, `marks.js`, `lights-world.js` | The globe, the 18 cities, known buildings, walking and driving there |
| `friends.js` | The square, who's where, talking, meeting up |
| `me.js`, `closet.js`, `days.js`, `art.js` | The Me tab, the closet, the calendar, the pictures of clothes |
| `scan.js`, `scanui.js`, `faces.js` | Reads a photo: finds the body, face and clothes, and puts them on the character |
| `dress.js` | Getting dressed by others, promotion for shops and creators, going live, sharing outside |
| `lib.js`, `libdata.js` | The fashion library: 228 styles in 20 groups |
| `pal.js` | The companion: talks, listens, stops when you speak, dresses you from your closet |
| `poses.js`, `places.js`, `cloth.js`, `song.js`, `data.js`, `meta.js` | Poses, places, fabrics, songs, demo people and shops, facts about the 3D people |
| `people`, `places`, `pics` | 21 people with their movements and the 18 cities, 13 places, pictures |
| `m_*.js`, `tf-bundle.js` | The scanner models. They load only when someone scans. |

## The tests

They need `npm install playwright` and Chrome, and the app running on port 8123.

| Test | What it answers |
| --- | --- |
| `press-everything.mjs 5` | Does anything break when everything is pressed at random for five minutes? |
| `going-down.mjs 250` | Does everything still answer after 250 outfits down the feed? |
| `long-evening.mjs 14` | Does the memory stay level when every part is used again and again? |
| `memory-per-part.mjs`, `memory-inside.mjs` | Which part uses memory, and what is it made of? |
| `no-3d.mjs` | Does it work on a phone without 3D, and does it come back when the phone takes the 3D away? |
| `city-speed.mjs`, `tab-speed.mjs`, `sharpness.mjs` | How fast is it on a weak machine, and does it help itself? |
| `ai-and-voice.mjs` | Do the companion, the voice, the guard and translating work, with stand-ins for the AI? |
| `scans.mjs`, `scans-closet.mjs` | Do photos end up in the closet and on the body? |
| `strict-rules.mjs` | Does it work under the strict rules of the hosted page? Start `strict-rules.py` first. |
| `screens.mjs`, `world.mjs`, `go-there.mjs` | Pictures of every screen, to look at |

## The tools

They need Blender as a Python module and the Rocketbox library. The folders at the top of each script are those of the computer they were made on.

- **People:** `rb.py`, `limb.py`, `pack.py`, `meta.py`, `face-points.mjs`
- **Places:** `kit.py`, `scenes.py`, `light.py`, `all-places.sh`. **Rank lights:** `emblems.py`
- **Cities:** `streets.py` holds the main streets, parks, shops and buildings entered by hand. `water.py` cuts out the real coast and rivers. `city.py` builds the rest.
- **Pictures:** `pictures.mjs`, `arrivals.mjs`. **Bundles:** `v.js`, `tf.js`, `models.py`

## What is pretend

The other players, votes, comments, shops, coins, viewers and past days are pretend. Photos stay on the device. The AI sees a photo only to name the clothes or check that it is real, after you allow it. Credits are in [licenses](app/licenses.txt).
