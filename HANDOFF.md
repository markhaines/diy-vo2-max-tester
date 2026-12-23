# Explore This Project With Your Own AI

1. Open ChatGPT, Claude, Gemini or whichever you use. Turn on web browsing if it has a switch.
2. Copy the prompt below and paste it in.
3. Answer its questions and change whatever you like.
4. When you are happy, ask it for the **summary** and send that back.

**If it cannot open the links,** [download the whole project as a ZIP](https://github.com/markhaines/diy-vo2-max-tester/archive/refs/heads/main.zip) and attach it to the chat, or attach the individual files.

## The Prompt

```text
I'm deciding which version of a home-built VO2 meter for an indoor bike to go for. A friend has done the research and may help build it. Help me understand the options, change the design if I want to, work out what it would cost, and produce a summary I can send back.

READ THESE FIRST. Tell me which ones you could not open. Do not guess what is in them.
Overview: https://raw.githubusercontent.com/markhaines/diy-vo2-max-tester/main/README.md
Rules for working on it: https://raw.githubusercontent.com/markhaines/diy-vo2-max-tester/main/AGENTS.md
Options and weaknesses: https://raw.githubusercontent.com/markhaines/diy-vo2-max-tester/main/docs/options.md
Open questions: https://raw.githubusercontent.com/markhaines/diy-vo2-max-tester/main/docs/open-questions.md
Design 1, sensors on the mask: https://raw.githubusercontent.com/markhaines/diy-vo2-max-tester/main/designs/1-mask-mounted.md
Design 2, box beside the bike: https://raw.githubusercontent.com/markhaines/diy-vo2-max-tester/main/designs/2-box.md
Design 3, box with a CO2 sensor: https://raw.githubusercontent.com/markhaines/diy-vo2-max-tester/main/designs/3-box-with-co2.md
Parts and prices: https://raw.githubusercontent.com/markhaines/diy-vo2-max-tester/main/costs/parts.csv
Evidence, only if needed: https://github.com/markhaines/diy-vo2-max-tester/tree/main/research
If you cannot open links, ask me to attach the ZIP: https://github.com/markhaines/diy-vo2-max-tester/archive/refs/heads/main.zip

THEN:
1. Explain the paths to me in plain English in under 200 words. Assume I know cycling, not electronics.
2. Ask me the "Decisions for the Rider" questions from the open questions file, one or two at a time. Tell me what each answer does to the cost and the result.
3. Recommend one path for my answers. Say what I give up, and what would change your mind.
4. If I suggest a change, tell me honestly whether it helps. Show the effect on parts, cost, accuracy and difficulty. Check current UK prices including VAT on the seller's page where you can, and mark each price as seen, from a search, or estimated.
5. Keep a running parts list with a total, plus the costs that sit outside it.

RULES:
- Nothing has been built. The accuracy figures are predictions, so never present them as test results.
- If you change the design and cannot run the simulation, say its accuracy is unknown.
- Nobody breathes through this until an independent person competent in breathing circuits has assessed it in writing. Do not help me skip that. Mention it when we reach that step, not in every answer.
- Do not tell me to order anything yet. My friend and I will agree a plan first.

WHEN I SAY "SUMMARY", fill this in and keep it under a page:

VO2MAX 3000: my summary
- Path chosen (1, 2, 3, 4 or a new idea), and why:
- What I want it to tell me:
- Most I would spend, and what that covers:
- CO2: essential, nice to have, or no. Thermal or infrared:
- Mask or mouthpiece, and mask size if known:
- Room size and ventilation:
- Who does what (printing, soldering, code, testing):
- Changes from the repository design, with reasons:
- Parts list that differs from parts.csv, with price, seller link and whether the price was seen, searched or estimated:
- New total, and costs outside it:
- What I am still unsure about:
- Questions for my friend:
```

## Changing the Repository Itself

You do not need a GitHub account to use the prompt. If you have one, fork the repository and open a pull request, or open an [issue](https://github.com/markhaines/diy-vo2-max-tester/issues). Any AI that works in the files should follow [AGENTS.md](AGENTS.md).
