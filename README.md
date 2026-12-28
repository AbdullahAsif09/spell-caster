# Spell Caster

A wizard duel you play with your voice and your imagination. Say any spell you can think of and AI turns your words into a working spell. Your rival gets 15 seconds to say what would stop it, and Judge Hoot, an AI owl, decides if it works.

## Start

1. Install Python 3.8 or newer if you don't have it.
2. Get a free Groq key from https://console.groq.com/keys. Rename the file `.env.example` in this folder to `.env`, paste your key after `GROQ_API_KEY=`, and save. A Gemini key also works, after `GEMINI_API_KEY=`. If both are filled in, Groq is used.
3. Open a terminal in this folder and run `python server.py` (on some computers, `py server.py` or `python3 server.py`).
4. The game opens at http://localhost:8000. Use Google Chrome.

Never share or upload `.env`. If you leave the key blank, the server asks for it and saves it in `gemini-key.txt`, so keep that private too.

## Put it online

The game can run on [Vercel](https://vercel.com)'s free Hobby plan. `vercel.json` has the settings: Vercel serves the page, and `api/index.py` runs the AI part of `server.py`.

1. Push this folder to a GitHub repository. `.gitignore` keeps `.env` out of it.
2. In Vercel, choose **Add New > Project** and import the repository. Leave the build settings as they are.
3. Under **Environment Variables**, add `GROQ_API_KEY` with your own Groq key, then deploy.

Good to know:

- All visitors share your key's free limit. Each visitor gets about 60 AI requests in 24 hours, enough for 3 duels, and then plays with the word list. Add `VISITOR_LIMIT` in Vercel to raise or lower it. The count is kept in memory, so it starts again whenever Vercel restarts the server part.
- After you change an environment variable, redeploy to apply it.
- "Duel a friend" is still for two people at the same computer.

## Play

**Say a spell to attack. Say an idea to defend.** You can speak or type.

1. **Your turn:** say any spell. Judge Hoot decides from your words if it is an attack, a shield or a curse, and scores how creative it is. More creative spells are stronger.
2. **Your rival's turn to think:** they say what would stop it. The spell card gives no hints.
3. **Judge Hoot rules:** Blocked, Half blocked, Barely helps or No effect, and says why. If a spell is fully blocked, the defender takes 1 energy from the caster.

Each wizard has 5 hearts and 3 energy. You lose at 0 hearts or 0 energy, so a duel is short:

- **Attack:** takes 2 hearts, or 3 if Judge Hoot scores its creativity 8 or more.
- **Shield:** stops the next heart you would lose.
- **Curse:** takes 1 heart now and 1 more on the next turn.
- **Energy:** if your spell is fully blocked, the defender takes 1 of your energy. You can hold up to 5. Being hit never costs energy.
- **Power up:** before you cast, press **Power up** to spend 1 energy and take 1 more heart. You need at least 2 energy.
- **Sudden death:** after 4 turns, every hit costs 1 more heart and every blocked spell costs 1 more energy. After 8 turns it is 2 more. In sudden death a shield costs energy too.
- Claiming an instant win backfires and costs you 1 energy.

When the duel ends, The Daily Owl prints a short, funny report of it, written by AI.

**Extra:** open **More options** on the start screen and tick "Draw a shape in the air" to pick the kind of spell with your hand or mouse. Triangle is an attack, circle is a shield and zigzag is a curse.

### Professor Fizzle's style

Choose it under **More options** on the start screen. It starts on Funny everyday things, and changes how he plays when you duel him:

- **Funny everyday things:** silly attacks, such as angry crows
- **Real magic fight:** fire, ice, storms and creatures
- **Riddles** and **Logic and maths questions:** the right answer blocks his attack. You get 35 seconds
- **Mix of everything:** a surprise each turn

## Where the AI is

| Part | How it works |
|---|---|
| Seeing your hand (extra) | MediaPipe hand tracking, in the browser |
| Hearing your spell | Chrome speech recognition (Google) |
| Turning any words into a spell | The AI model (Groq or Gemini) picks the emoji, element, effect, creativity, weaknesses and announcer line |
| Judge Hoot, the referee | The AI model decides if the idea would really stop the spell. He judges players and Professor Fizzle in the same way |
| Professor Fizzle, the solo opponent | The AI model invents his spells, riddles and counters. The logic questions are made by ordinary code |
| The Daily Owl report at the end | The AI model writes a headline and a short story about the duel |
| Reading the shape, hearts, turns, graphics | Ordinary code |

If the AI is slow, offline or out of free requests, the game switches to a built-in word list for that spell and carries on. The spell card always says which one made it.

A small **AI** light at the bottom right of a duel shows how the last AI request went: green for the best model, yellow or orange when a backup model answered, and red when the AI did not answer. Hover over it to read why and how many free requests are left. It costs no extra requests.

## 2-minute demo

Before you start, run the server and check that the start screen says "AI is on".

1. Say: "You can cast any spell you can think of, and an AI owl is the referee."
2. Click **Duel a friend** and ask a colleague to play against you. Alone, click **Duel Professor Fizzle**.
3. Cast something no game would expect, like "my landlord on rent day". Point at the card the AI made.
4. Your rival says what would stop it, for example "I moved out last night". Wait for Judge Hoot's stamp and his reason.
5. On a later turn, press **Power up** and say: "This costs energy. If my spell is blocked, my rival takes my energy."
6. Finish the duel and read The Daily Owl's report out loud.
7. Hand it over: "Now you invent one."

The free AI limit is 100 requests a day for each model, and a duel uses roughly 15 to 20. Do not play many duels just before a demo, and record a backup video in case the Wi-Fi fails.
