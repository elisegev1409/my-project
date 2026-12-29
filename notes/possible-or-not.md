# What is possible, and how

Answers to Elliot's questions. "In the app" means you can try it in the demo now.

## Questions from 29 December 2026

### Is every piece of clothing online? Do we have a copy of every one?

**No, nobody has that.** Google comes closest. It lists more than [50 billion products](https://blog.google/products-and-platforms/products/shopping/google-shopping-ai-mode-virtual-try-on-update/) and can show billions of clothes on a [photo of you](https://blog.google/products/shopping/google-shopping-ai-mode-virtual-try-on-update/). Those are flat pictures, not 3D clothes, and other apps can't simply take them. Old clothes, handmade clothes and many small shops are not online at all.

**So the rule "not online means not allowed" would shut out many people,** such as someone wearing a jacket from their grandmother. Better: your own photo is what counts, and the online match only adds the name and where to buy it. This rule is not in the app.

### How do we get the sides, the back, under the arms and between the legs?

| Part | How |
| --- | --- |
| Front | From your photo |
| Back | From a second photo, or filled in with the same fabric after you say it is right |
| Sides | The edges of the front and back photo meet there, and the fabric between them is continued |
| Under the arms, between the legs | No photo shows this. The app continues the same fabric and color |

A stripe or a print may not line up exactly at the side. For a perfect copy we would need the pattern from the brand, or many photos from all around the piece.

### Cars on your page, up to two

**Possible, and it fits as a background. But it is not what the app is about.** People vote on style, and a car shows money. That can make people without one feel smaller, which goes against "nobody is put down".

- **Suggested:** cars are only a background on your page, never in a battle, and never worth points.
- **How to know it is their car:** for newer cars the owner signs in to the car's own account and says yes, for example through [Smartcar](https://smartcar.com/docs/connect). The app then gets the [make, model and number of the car](https://smartcar.com/docs/api-reference/permissions.md). For other cars: a photo of the registration next to a live photo of the car.
- **Never shown:** the license plate, and where the car is.
- **Not built.** Waiting for Elliot's yes or no.

### Poses from fashion shows, and selling them

**Possible.** 18 are in the app for free, from "Hand on hip" to "Couture turn". They were made for this app.

**Selling more is fine.** A single pose is [not protected by copyright](https://copyright.nova.edu/dance). Movements are different: a piece of a dance only two seconds long [went to court](https://news.bloomberglaw.com/us-law-week/revived-fornite-suit-could-spawn-rare-choreography-copyright-law) after Fortnite sold it, and [ended in a settlement](https://news.justia.com/choreographer-settles-copyright-lawsuit-concerning-fortnite-dance-emote). So: make our own, never copy a known dance or a model's famous walk, and never use a model's name without a contract.

Suggested: the natural ones stay free, and special walks and turns cost coins.

### Music: Spotify, YouTube, or a song on every post

| Way | Answer |
| --- | --- |
| **Spotify inside the app** | No. Spotify does [not allow it in games](https://developer.spotify.com/policy/complying/), plays only [for people who pay for Premium](https://developer.spotify.com/partner/documentation/policy), and a new app may have only [five users](https://developer.spotify.com/documentation/web-api/concepts/quota-modes) until Spotify approves it for more. |
| **YouTube inside the app** | Not for listening while you swipe. The video has to stay [on the screen, at least 200 by 200 dots](https://developers.google.com/youtube/terms/required-minimum-functionality). An app that kept playing [in the background was rejected](https://issues.apache.org/jira/browse/CB-11935) by Google Play. |
| **People play their own music next to the app** | Yes. The app only has to stay silent. That works today with the sound switched off. |
| **A song on every post** | Yes, this is the good one. Companies such as [Feed.fm](https://www.feed.fm/clips) rent out short pieces of famous songs for apps like ours, with the licenses arranged. It costs money every month. Until then: songs made for this app. |

### How do we know a photo is real, and not AI or a green screen?

No program can tell for sure from one picture. Meta's own detector [missed 55%](https://cybernews.com/ai-news/metas-ai-detector-misses-some-cropped-images/) of its AI pictures after they were cropped. So we use several checks together:

1. **Live camera instead of an old photo,** with two small moves the app picks at random, such as "turn to the left". In the app now.
2. **Marks inside the file** that say it was made by AI. In the app now.
3. **AI looks at the picture** for strange edges and backgrounds. In the app now.
4. **For the real app:** a service that checks a [short video of the face](https://aws.amazon.com/rekognition/face-liveness/) for screens, masks and fake videos.

Clothes from your own closet are always allowed, because they were checked when they went in.

### An AI you talk to, with a voice

**Yes, in the app now.** It listens, answers out loud and stops at once when you start speaking. In this demo the voice works in the Chrome browser, not inside the Claude app on a phone. There you type. In the finished app it works everywhere, and we pay for every minute someone talks, so there should be a number of free minutes a day.

### A map with every street and house

**Yes, with a map service.** Now the water, main streets, shop streets and known buildings are where they really are, and the small streets and houses are a sketch. A map service such as Google Maps or Mapbox has the real streets and very many real buildings, for a price per visit.

### "If I tell you in one command to build it, can you bring me an app right away?"

**The app itself: yes.** Claude Code can write a [real app for iPhone and Android](https://www.mobiloud.com/blog/how-to-build-a-mobile-app-with-claude/), with accounts, votes and comments. You say it once, and I build it, test it and give it to you to try.

**In the stores the same day: no.** These parts need you, or time:

- An account at Apple and one at Google, in your name and paid by you.
- Google asks new personal accounts for a [test with 12 people for 14 days](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en) first.
- Apple wants [a filter, a report button and a block button](https://developer.apple.com/app-store/review/guidelines/), and people who answer the reports.
- Servers, music, maps and voices cost money every month.
- A lawyer for privacy, because of faces, places and young people.

## Questions from 28 December 2026

| Question | Possible? | In the app | How it works |
| --- | --- | --- | --- |
| Comments as lines above the person, liked ones in front | Yes | Yes | Every comment hangs on its own line of light. Swipe to travel through them. Likes pull a comment to the front, dislikes push it back. |
| A program that finds and removes bad comments | Yes | Yes | See [the comment guard](#the-comment-guard). |
| The character walks when you walk and stands when you sit | Yes | Yes | You choose Standing, Walking or the game "Light trail". Phones can tell apps when someone starts walking. ([Android](https://developer.android.com/develop/sensors-and-location/location/transitions), [iPhone](https://developer.apple.com/documentation/coremotion/cmmotionactivity)) In the demo it measures the movement of the phone, only while the page is open. |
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
| Everyone as a light on the globe, and going into a city | Yes | Yes, with pretend people | 18 cities with the real coast, main streets and known buildings. Small streets and houses are a sketch. |
| Shops with logo, address, clothes, and a button to Google Maps or Waze | Yes | Yes, with pretend shops | 54 made-up shops on real streets. Everything from a shop is marked "Paid". |

## The scanner

1. **One photo from the front.** The phone finds your body and puts the clothes on the character right away.
2. **"Is it this?"** AI looks at the photo and names each piece. It can also search online shops for the real thing, and you say which one it is.
3. **The back.** Add a photo from behind, and AI checks that it is the same outfit. Or the app fills in the back and asks if it looks right.
4. **"Ready to launch?"** You turn the character and say yes. Only then it is saved or posted.

What it copies well: colors, prints, stripes, logos and where one piece ends and the next begins. What it does not copy: a very different shape, such as a wide coat or a long dress. Those keep the shape of the body you picked.

Your face goes on point by point, with 468 points, and the skin of the whole body follows your own skin tone.

## The companion

- You say what you want in your own words, out loud or typed. It knows your city, what hangs in your closet, the theme of the week, your next opponent, and what you wrote about your culture.
- It dresses you from your own closet only. If something is missing, it says which one piece would help.
- It can open any part of the app for you.
- It never comments on your body, skin, age, religion or gender. Traditional clothes are worn with pride, never as a costume.
- **Cost:** in the demo it uses the Claude plan of the person who opens it. In the finished app we would pay for every question, so there should be a number of free ones per day.

## The comment guard

1. The phone checks the comment against simple rules: insults in several languages, phone numbers, links.
2. AI reads everything the rules let through. It also catches insults hidden in jokes, spelling tricks or other languages.
3. A cruel comment burns away before anyone sees it, and the writer gets a kinder way to say it.
4. An honest opinion about clothes stays. So does a joke about yourself.

No guard is perfect. The finished app also needs a report button, a block button and real people who look at reports. Apple requires filtering, reporting and blocking. ([Apple](https://developer.apple.com/app-store/review/guidelines/))

## Location, kept safe

- Off, or on. When it is on, your light stands a few streets away from where you really are, and never at your home.
- Exact places are for shops, not for people.
- Friends can see your area, or your street if you choose that. Never a house, and never its name or number.
- "Meet friends here" sends the street of the shop, not where you are.
- Why so careful: in six dating apps, researchers could work out where people were, even though the apps only showed a rough distance. See [research](research.md).
