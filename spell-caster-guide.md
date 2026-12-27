# Spell Caster: developer guide

A wizard duel for two players on one laptop, or solo against an AI wizard. You say any spell, and AI turns your words into a working spell. Your rival says what would stop it, and Judge Hoot, an AI owl, rules on it. Drawing shapes in the air is an optional extra.

## 1. Set up in VS Code

You need Python 3.8 or newer, Google Chrome, a webcam and internet. There are no packages to install and no build step.

1. Extract the zip file.
2. In VS Code, choose **File > Open Folder** and pick the `spell-caster` folder. Put this guide in it too.
3. Open the terminal in VS Code (**Terminal > New Terminal**) and run:

   ```
   python server.py
   ```

   If that isn't found, try `py server.py` or `python3 server.py`.
4. Rename `.env.example` to `.env`. The server reads your free Groq key (from https://console.groq.com/keys) from `GROQ_API_KEY` in that file. A Gemini key in `GEMINI_API_KEY` also works. This guide says Gemini in places; with a Groq key, Groq does the same job. If it is blank, the server asks: paste the key, or press Enter to play without AI.
5. Open http://localhost:8000 in Chrome.

After you edit `spell-caster.html`, refresh the browser. After you edit `server.py`, press Ctrl+C in the terminal and run it again.

### Before using Git

The key is in `.env` (or `gemini-key.txt` if you typed it into the terminal). The `.gitignore` file keeps both out of Git:

```
.env
gemini-key.txt
__pycache__/
```

If the key ever gets pushed or shared, delete it where you made it (the Groq console or AI Studio) and create a new one.

## 2. Files

| File | What it does |
|---|---|
| `spell-caster.html` | The whole game: page, styles and code |
| `server.py` | Serves the game and talks to Gemini, so the key never reaches the browser |
| `.env` | Your key, as `GROQ_API_KEY=your-key` or `GEMINI_API_KEY=your-key` |
| `gemini-key.txt` | Only created if you type the key into the terminal instead |
| `README.md` | Short instructions for players |

## 3. How it works

```
Voice (Chrome) or typing   ->  spell text
                                   |
   game  ->  server.py  ->  AI (Judge Hoot)  ->  kind of spell and spell card
                                   |
   rival's idea, or Professor Fizzle's (AI)
                                   |
   game  ->  server.py  ->  AI (Judge Hoot)  ->  ruling
                                   |
                     hearts lost, animation, next turn

Extra: hand (MediaPipe) or mouse -> classify() -> shape picks the kind of spell
```

If Gemini fails or takes longer than 9 seconds, `interpret()` and `judge()` in the game use the built-in word list instead.

### Where the AI is

| Part | AI or code |
|---|---|
| Seeing the hand | AI: MediaPipe |
| Hearing the spell | AI: Chrome speech recognition |
| Turning words into a spell | AI: Gemini |
| Judging the counter | AI: Gemini |
| Professor Fizzle's spells and counters | AI: Gemini |
| The Daily Owl report at the end of a duel | AI: Gemini |
| Reading the shape, hearts, turns, graphics, sound | Ordinary code |

## 4. Finding things in spell-caster.html

Press Ctrl+F and search for these names.

| Search for | What it controls |
|---|---|
| `const EL=` | Elements: colours, weaknesses and backup announcer lines |
| `const LEX=` | The built-in word list, one line per emoji |
| `function interpret` | Builds a spell card from the word list |
| `function judge` | Judges a counter with the word list |
| `function classify` | Reads circle, triangle or zigzag, and scores neatness |
| `function aiCard` | Turns Gemini's answer into a safe spell card |
| `function figure`, `function wizard`, `function owl` | Draw the wizards and Judge Hoot |
| `function resize` | Paints the night sky, moon, castle, hills and ground, once |
| `function backdrop`, `function torch` | The moving parts: clouds, twinkling stars, torches and fireflies |
| `function showCard` | The spell card. The AI's ideas for stopping a spell are not shown |
| `async function report` | The Daily Owl: asks the AI for a headline and story when a duel ends |
| `function showRuling` | The panel with the ruling |
| `function kindOf` | Guesses attack, shield or curse when the AI does not answer |
| `function launch` | Animates the spell flying across |
| `function track` | Hand tracking and the pinch |
| `function listen` | Voice input |
| `function askText` | The typing box, timer and Speak button |
| `async function takeTurn` | The rules of one turn |
| `async function start` | Starts a duel and decides the winner |

In `server.py`:

| Search for | What it controls |
|---|---|
| `GROQ_MODELS`, `GEMINI_MODELS` | Which models are tried, in order |
| `LAST`, `def note_ai` | How the last AI request went. The game shows it as the small AI light (`function showAI` in the HTML) |
| `RULES` | The referee's personality and limits |
| `CHARACTER` | Professor Fizzle's personality |
| `SCORE` | The creativity scale. A score of 8 or more adds a heart to the spell |
| `PLAIN`, `MAGIC`, `RIDDLE_TOPICS` | What he says in each style. The styles themselves are `STYLES` in the HTML, and `LOGIC` there makes the logic questions without AI |
| `SPELL` and `JUDGE` | The fields Gemini must return |
| `def build` | The seven requests: `spell`, `counter`, `rival_spell`, `rival_counter`, `rival_quiz`, `answer`, `story` |

## 5. Rules and numbers

| Rule | Value | Where |
|---|---|---|
| Hearts each | 5. Lost when a spell hits you | `const HEARTS`, `function hurt` |
| Energy each | 3 to start, 5 at most. At 0 hearts or 0 energy you lose | `const ENERGY`, `const MAXE`, `function tire` |
| Power up | Costs 1 energy and adds 1 heart to the spell. Needs at least 2 energy | `takeTurn` (`const up`), `askText` |
| Time to say a spell | 40 seconds, or 30 with drawing on | `takeTurn` (`secs:40`, `secs:30`) |
| Time to counter | 15 seconds | `takeTurn` (`secs:15`) |
| Strength of a spell | 2 hearts, or 3 if its creativity is 8 or more. With drawing on, a shape drawn 85% neat also gives 3 | `aiCard` |
| Sudden death | After 4 turns everything costs 1 more, after 8 turns 2 more. A shield then costs that much energy, so a duel always ends | `const FINAL`, `const surge` |
| Strength with the word list | 2 hearts, or 1 for a repeated idea | `interpret` |
| Curse | 1 heart now, then 1 heart a turn: 1 turn for a 2-heart spell, 2 turns for a 3-heart spell | `takeTurn` |
| Shield | Stops the next heart, or the next 2 if powered up | `takeTurn` (`me.ward=card.power`) |
| Perfect counter | Blocks everything, and the defender takes 1 energy from the caster | `takeTurn` |
| Unfair spell, such as "I win instantly" | Backfires and costs 1 energy | `takeTurn` |
| Pinch starts and ends | 0.28 and 0.45 of palm length | `track` |

A counter's verdict decides how many hearts get through (`const lands`). For a 3-heart spell: `none` 3, `weak` 2, `half` 1, `blocked` 0. For a 2-heart spell: 2, 2, 1, 0.

## 6. Easy changes to try first

- **Make the referee funnier or stricter:** edit `RULES`.
- **Change the solo opponent:** edit `CHARACTER`, then search the HTML for `Professor Fizzle`.
- **Add a word to the backup list:** add a line inside `LEX`, such as `parrot,tota|🦜|beast`. Add `!` after `beast` for hunting animals.
- **Change the Surprise me ideas:** edit `const SPELLS`.
- **Make drawing easier to start:** raise `.28` slightly in `track`.

## 7. If something goes wrong

| Problem | Try |
|---|---|
| `AI TEST FAILED` in the terminal | Read the reason after it. For a wrong key, correct it in `.env` (or delete `gemini-key.txt`) and start again |
| Card says "From the word list, AI did not answer" | The terminal shows why. The daily limit or the internet are the likely causes |
| "Port 8000 is busy" | Close the other terminal running a server |
| Camera never asks | Use `http://localhost:8000`, not the file itself. Then check the icon beside the address |
| Hand drawing won't load | It needs internet to download the MediaPipe files |
| Voice doesn't work | Click **Check my voice** on the start screen and follow its message. Use Chrome. Typing always works |
| Game feels slow | Close other tabs, and check that Chrome's hardware acceleration is on |

## 8. What is tested and what isn't

**Tested with a stand-in AI and simulated input:** full duels in both modes and in every Professor Fizzle style, hearts, energy, Power up, sudden death, the end report, mouse drawing, a missing key, a rejected key, a used-up limit, and the AI failing during a duel. Earlier versions were also tested with simulated hand movement and speech.

**Tested on the real AI (Groq) on 26 December 2026:** single requests for spell cards, counters, Professor Fizzle's spells and the end report. None of the answers mentioned an office.

**Still to check on your laptop:**

- [ ] The server prints "AI works"
- [ ] One full duel against Professor Fizzle on the real AI
- [ ] One full duel against another person
- [ ] Judge Hoot's rulings feel fair and arrive quickly
- [ ] The Daily Owl report reads well
- [ ] Check my voice passes
- [ ] It works on the office Wi-Fi

A duel uses roughly 15 to 20 AI requests. On 26 December 2026 Groq allowed 100 free requests a day for each model. The server uses three models, best first, and moves to the next one when a limit is reached. The spell card always says when the AI did not answer. Check your limits at https://console.groq.com/settings/limits and save some for the demo.

## 9. Demo, about 2 minutes

1. Say: "You can cast any spell you can think of, and an AI owl is the referee."
2. Click **Duel a friend** and ask a colleague to play against you. Alone, click **Duel Professor Fizzle**.
3. Cast something no game would expect, like "my landlord on rent day". Point at the card the AI made.
4. Your rival says what would stop it, for example "I moved out last night". Wait for Judge Hoot's stamp and his reason.
5. On a later turn, press **Power up** and say: "This costs energy. If my spell is blocked, my rival takes my energy."
6. Finish the duel and read The Daily Owl's report out loud.
7. Hand it over: "Now you invent one."

Record a backup video in case the office Wi-Fi lets you down.

## 10. Ideas for later

- Let the AI choose from more animations, so every spell looks different
- "Objection!": a player argues with Judge Hoot's ruling
- A choice of AI rivals, each with a theme
- A tournament mode with a scoreboard
- Two laptops playing each other over the network
