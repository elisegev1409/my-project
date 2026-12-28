# Code

| Folder | What it is |
| --- | --- |
| [app](app/index.html) | The app, version 3 |
| [tools](tools/shot.py) | Scripts that prepare the 3D people, their outfits and pictures |
| [demo](demo/index.html) | The first cartoon demo. Kept for history. |

To run the app on a computer, open a terminal in `code/app`, run `python3 -m http.server`, then open `http://localhost:8000`. The AI stylist only answers when the app is open inside Claude. Elsewhere it gives quick picks.

## The app

| File | What it does |
| --- | --- |
| `app.js` | Screens, battles, theme, stylist, calendar, globe |
| `stage.js` | The live 3D stage: people, cloth, light, camera |
| `show.js` | Entrances, victory moves, the battle stage |
| `lights.js` | Votes that fly in as light |
| `data.js` | Cities, demo people, outfits, themes, entrances |
| `p` | 13 people and their movements |
| `img` | Pictures of the demo people |

An outfit is a short recipe: material, colors, pattern and light lines. The same recipe is used for the live 3D, the still pictures and the AI stylist.

## The tools

They need Blender as a Python module and the Rocketbox library. `limb.py` finds the clothes on each person, `look.py` holds the outfits, `shot.py` makes the pictures, `pack.py` makes the files in `p`, `pictures.py` and `thumbs.mjs` make the files in `img`.

The other players, votes, coins and past calendar days are pretend. Photos stay on the device, unless you ask the AI stylist to style your scanned clothes. The 3D people are from Microsoft Rocketbox (MIT license), see [licenses](app/licenses.txt).
