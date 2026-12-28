# Code

| Folder | What it is |
| --- | --- |
| [app](app/index.html) | The app, version 4 |
| [tools](tools/pack.py) | Scripts that prepare the 3D people, maps, models and pictures |
| [tests](tests/whole-app.mjs) | Scripts that play through the app and look for errors |
| [demo](demo/index.html) | The first cartoon demo. Kept for history. |

To run the app on a computer, open a terminal in `code/app`, run `python3 -m http.server 8123`, then open `http://localhost:8123`. The AI parts only answer when the app is open inside Claude. Elsewhere it uses simple rules and quick picks.

## The app

| File | What it does |
| --- | --- |
| `app.js` | Feed, comments, pages, battles, world, friends |
| `you.js` | Your own screen: scanner, theme, AI stylist, closet, who you are, live |
| `stage.js` | The live 3D stage: people, cloth, light, camera, spinning |
| `cloth.js` | Real fabrics, drawn by the app: denim, flannel, knit, wax print and more |
| `show.js` | How people arrive, what streams off them, holograms, the battle stage |
| `talk.js` | Comments as lines of light, and the comment guard |
| `scan.js`, `faces.js` | Reads a photo: finds the body and face, puts the clothes and face on the character |
| `globe.js`, `geo.js` | The live globe and the 18 cities, with real coasts and main roads |
| `home.js` | The friends' square with the houses |
| `space.js` | The moving background of every page |
| `song.js` | Ten theme songs, played by the phone itself |
| `lights.js` | Votes that fly in as light |
| `data.js` | Cities, demo people, outfits, shops, themes, leagues |
| `p`, `img` | 13 people with their movements, and pictures |
| `m_*.js`, `tf-bundle.js` | The scanner models. They load only when someone scans. |

## The tools

`limb.py` and `pack.py` need Blender as a Python module and the Rocketbox library. They make the files in `p`. `pictures.mjs` and `example-photos.mjs` take the pictures in `img` from the 3D stage. `map.py` makes `geo.js`, `models.py` packs the scanner models, `face-points.mjs` and `faces.py` make `faces.js`. `v.js` and `tf.js` list what goes into the two bundles.

## What is pretend

The other players, votes, comments, shops, coins, viewers and past calendar days are pretend. Photos stay on the device. The AI sees a photo only to recognize the clothes, after you allow it. Credits are in [licenses](app/licenses.txt).
