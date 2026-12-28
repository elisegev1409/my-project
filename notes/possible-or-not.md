# What is possible, and how

Answers to Elliot's questions from 28 December 2026. "In the app" means you can try it in the demo now.

| Question | Possible? | In the app | How it works |
| --- | --- | --- | --- |
| Comments as lines above the person, liked ones in front | Yes | Yes | Every comment hangs on its own line of light. Swipe to travel through them. Likes pull a comment to the front, dislikes push it back. |
| A program that finds and removes bad comments | Yes | Yes | See [the comment guard](#the-comment-guard). |
| The character walks when you walk and stands when you sit | Yes | Yes | You choose Standing, Walking or "Follow me". Phones can tell apps when someone starts walking. ([Android](https://developer.android.com/develop/sensors-and-location/location/transitions), [iPhone](https://developer.apple.com/documentation/coremotion/cmmotionactivity)) In the demo it measures the movement of the phone, only while the page is open. |
| Your own page theme with a song and a see-through hologram | Yes | Yes | Ten seconds, with ten songs made for this app, or your own music file. Famous songs need a license before launch. |
| Spin the character | Yes | Yes | Hold and move sideways, in the feed, pages, battles and your own screen. |
| Your real clothes on the character right away | Yes | Yes | See [the scanner](#the-scanner). |
| Jewelry from a photo | Yes, as the next step | No | Shops already place rings, earrings and necklaces from one photo. ([Perfect Corp](https://www.perfectcorp.com/business/blog/retail/ai-jewelry), [Photta](https://www.photta.app/blog/best-ai-jewelry-model-tools-2026)) Those are still pictures. On a moving 3D character every piece needs a small 3D model, so it is real work. Needs a close photo of the piece. |
| Makeup from a photo | Yes | Partly | "Use my face" already takes the face as it is in the photo, so makeup comes along. Picking a lipstick by itself would be new work. |
| Shoes from a photo | Partly | Color only | The scanner copies the color. The real shape needs a 3D model per shoe, or a deal with shops. |
| Live video with the phone camera | Yes | A demo only you can see | Real live video needs servers, people who check it, and costs money for every minute watched. |
| Live video with Meta glasses | Yes, in a phone app | No | Meta lets phone apps receive video from its glasses. ([UploadVR](https://www.uploadvr.com/meta-wearables-device-access-toolkit-public-preview/), [Meta](https://developers.meta.com/wearables/faq/)) A web page can't do it, so this comes with the store app. |
| Stop screenshots | Half | No | Android apps can block them. ([Android](https://developer.android.com/security/fraud-prevention/activities)) An iPhone app is only told after it happened. ([Apple forum](https://developer.apple.com/forums/thread/824922)) A web page can't block them, and another phone can always take a photo of the screen. |
| A safe way to share outside the app | Yes | Yes | "Share outside" makes a picture of your own look only. The guard reads your words first. If you talk about someone else, it stays inside. |
| Everyone as a light on the globe, and going into a city | Yes | Yes, with pretend people | 18 cities with real coastlines and main roads. The buildings are a drawing. |
| Shops with logo, address, clothes, and a button to Google Maps or Waze | Yes | Yes, with pretend shops | 54 made-up shops on real streets. Everything from a shop is marked "Paid". |

## The scanner

1. **One photo from the front.** The phone finds your body and puts the clothes on the character right away.
2. **"Is it this?"** AI looks at the photo and names each piece. It can also search online shops for the real thing, and you say which one it is.
3. **The back.** Add a photo from behind, and AI checks that it is the same outfit. Or the app fills in the back and asks if it looks right.
4. **"Ready to launch?"** You turn the character and say yes. Only then it is saved or posted.

What it copies well: colors, prints, stripes, logos and where one piece ends and the next begins. What it does not copy: a very different shape, such as a wide coat or a long dress. Those keep the shape of the body you picked.

Your face goes on point by point, with 468 points, and the skin of the whole body follows your own skin tone.

## The AI for design, clothes and themes

- You say what you want in your own words. The AI knows your city, what you wear now, the theme of the week, your next opponent, and what you wrote about your culture.
- It picks from 21 real fabrics and any color, and writes what to look for in a real shop, with a link.
- It also designs the light show: how you arrive, what streams off you, the colors and the song.
- Traditional fabrics are treated with respect, never as a costume.
- **Cost:** in the demo it uses the Claude plan of the person who opens it. In the finished app we would pay for every question, so there should be a number of free ones per day.

## The comment guard

1. The phone checks the comment against simple rules: insults in several languages, phone numbers, links.
2. AI reads everything the rules let through. It also catches insults hidden in jokes, spelling tricks or other languages.
3. A cruel comment burns away before anyone sees it, and the writer gets a kinder way to say it.
4. An honest opinion about clothes stays. So does a joke about yourself.

No guard is perfect. The finished app also needs a report button, a block button and real people who look at reports. Apple requires filtering, reporting and blocking. ([Apple](https://developer.apple.com/app-store/review/guidelines/))

## Location, kept safe

- Off, or "my area": others see a light somewhere in your city, never a street.
- Exact places are for shops, not for people.
- Friends can see more only if you pick them, and only for a limited time.
- "Meet friends here" sends the street of the shop, not where you are.
- Why so careful: in six dating apps, researchers could work out where people were, even though the apps only showed a rough distance. See [research](research.md).
