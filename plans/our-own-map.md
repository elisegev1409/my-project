# Our own driving app inside the app

> **On hold.** On 29 December 2026, late evening, Elliot asked what else the world could be if the driving app is dropped. Nothing is decided yet. The other ideas: [the world without the driving app](world-ideas.md).

Elliot asked on 29 December 2026: "I want to do a new one, advanced one. So tell me what I need to enable to do that." This page is the answer. The working name is **Drive**, because Waze belongs to Google.

**Short answer: yes, we can build it, with every city and every street on Earth, when the real app launches.** One part takes time and money: live traffic. Everything else is work I can do.

## What works in the demo today

- The middle of 1,000 cities with their real streets. Tel Aviv also has its real houses.
- You press a place and drive there in your own car: turns, voice, speed limits, red lights, four cameras.
- You see other people who drive with the app, and shops on your way.
- You can tell others about traffic, an accident or a free parking spot.

It is a trip you play. The demo doesn't follow where your car really is.

## What we need

| # | What | Why | Where it comes from |
| --- | --- | --- | --- |
| 1 | **A real phone app** for iPhone and Android | A page can't follow your position while you drive with the screen off | We build it. You need an Apple and a Google account |
| 2 | **The map of the whole world** | Every city, street, street name and house | [Overture](https://www.linuxfoundation.org/press/overture-maps-foundation-brings-planetary-scale-trusted-geospatial-data-to-new-nvidia-geonemo-agentic-ai-toolkit) and OpenStreetMap: 2.5 billion buildings, 94 million kilometers of roads. Free to use when we name them |
| 3 | **Our own server** | The world is too big for a phone. It sends only the part you look at | Rented, paid by the month |
| 4 | **A way finder** | Works out the best way, also for walking, bikes and motorcycles | Free programs exist, such as Valhalla or OSRM. Or a paid service |
| 5 | **Live traffic** | Without it people go back to Waze | Our own drivers, once there are enough. Until then we buy it |
| 6 | **Reports from drivers** | Accidents, closed roads, traffic, holes in the road | Our own drivers. AI checks if a report makes sense before others see it |
| 7 | **The AI** | See below | Our own AI service, paid per use |
| 8 | **Voices** in many languages | So you don't have to look | A paid voice service |
| 9 | **The screen of the car** | CarPlay and Android Auto | Apple checks every navigation app [before it may appear there](https://developer.apple.com/documentation/carplay/requesting-carplay-entitlements.md). One developer was [still waiting after two weeks](https://developer.apple.com/forums/thread/860940) in December 2026, so we ask early |
| 10 | **People who repair the map** | Streets change every day | Fans, like at Waze, and AI that finds mistakes |
| 11 | **A lawyer** | Position data is very private. Some countries don't allow warnings about speed cameras | Before the launch |

## What has to be in our app for it

- Your yes to use your position, also while the screen is off. Off until you switch it on.
- A driving view with nothing else: no feed, no votes, no comments while the car moves.
- "Find my car", your garage and your usual places. They stay on your phone.
- A button to tell what you see, by voice.
- The rule that nobody sees you in the first and last 300 meters.

## What the others have, and how ours can be better

Google is strong. Its Maps takes in [more than 5 million traffic updates every second](https://itbrief.news/story/google-maps-adds-ai-chat-3d-immersive-navigation), and drivers send [more than 10 million reports a day](https://blog.google/products-and-platforms/products/maps/ask-maps-immersive-navigation/). In 2026 both Google Maps and Waze got Google's AI: you can [talk to them](https://blog.google/waze/waze-updates-gemini-motorcycle-mode/), and Maps shows the way in 3D.

**So we don't win with traffic on the first day.** We start with zero drivers. We win with what they don't have:

- **It is fun.** Your own car, your friends' cars, your light on the road.
- **It knows your life.** "Drive me to Nia's party, and stop where they sell red boots my size."
- **It knows what you wear.** "It's 12 degrees at the beach tonight, take the jacket."
- **Drive together.** One signal, and everybody goes to the same place and sees each other coming.
- **AI that thinks ahead.** It learns when you usually leave, tells you before the jam starts, finds parking, and explains why it picked this way.
- **The world as it feels.** Morning, sunset, rain and your city in our own look.

## What it costs, as an example

[Mapbox](https://www.mapbox.com/pricing.md) sells the map, the way finder and the traffic together. The first 100 drivers and the first 1,000 trips a month are free. After that a driver costs $0.30 a month and a trip 8 cents, and less when there are many.

| Drivers | Trips each, per month | About, per month |
| --- | --- | --- |
| 100 | 10 | Nothing |
| 1,000 | 20 | $1,800 |
| 10,000 | 20 | $14,900 |

That is good for the start and too expensive for millions. Then we move to our own server with the free map, and pay mostly for computers.

## The order

1. **Launch the app without real navigation.** The whole world is in as a map, driving is play, and a button opens Google Maps or Waze for the real way.
2. **Real driving in one country,** with bought map and traffic. That tells us if people want it.
3. **Our own way finder and AI,** and the screen of the car.
4. **Our own traffic,** when there are enough drivers in a city.

**My advice: the battles come first.** Navigation is a second big product. The app has to be loved for its battles and its feed before people trust it with their way to work.

## Why the whole world isn't in the demo

- The demo is one page that is not allowed to load anything from outside, and it can hold 512 files.
- So the streets have to be inside the page. The middle of 1,000 cities is what fits well.
- The streets are from May 2020. That was the newest open collection I could reach from here.
- The houses outside Tel Aviv are not the real ones. The app grows them along the real streets, in the style of each country.
- Most small streets have no name yet, so the voice says "Turn right".
- No data was found for Beersheba, Eilat and Cape Town. Cape Town still has the old sketch.
