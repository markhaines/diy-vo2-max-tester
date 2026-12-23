# Lactate in the Analysis

**A side project, separate from the hardware.** Blood lactate joins VO₂, power and heart rate in one session report. The rider already owns a handheld meter, so it adds no parts to the box. This is a plan: no analysis software exists yet.

## Why It Fits Design 2

A lactate step test uses 5-minute steady stages. [Design 2](../designs/2-box.md#the-calculation) needs the same, and reads VO₂ from the last 2 minutes. One ride can supply both.

| Part of each step | Used for |
|---|---|
| First 3 minutes | Settling. Logged, not reported |
| Last 2 minutes | Average VO₂, power and heart rate |
| 1-minute easy break | Finger-prick sample in the first 30 seconds. Left out of the VO₂ averages |

## What Goes In

| Data | Source |
|---|---|
| Raw box readings | The box's own log, over Wi-Fi or USB-C |
| Power and heart rate | FIT file from the training app, lined up with the box log by time |
| Lactate | Typed in: stage, mmol/L, and a flag for a suspect sample |
| Conditions | Food, caffeine, room temperature, strip batch |

Typing about a dozen numbers is enough to start. The meter's manual mentions PC software, but the connection has not been checked.

## What Comes Out

1. One chart against power: lactate, heart rate and VO₂, with the zones shaded.
2. LT1 and LT2 as power, heart rate, VO₂ and percentage of the highest VO₂ measured.
3. Oxygen cost at each power. This can show a change in efficiency that lactate alone cannot.
4. The same chart laid over earlier tests.

**Threshold rules.** LT1 is the lowest accepted lactate plus 0.5 mmol/L. LT2 is 4.0 mmol/L. Both are read by straight-line interpolation on the rising part of the curve. Other rules give other answers, so print the rule beside the result and never change it between tests. Suspect samples stay visible but are left out of the line.

## Limits

- **Lactate does not replace CO₂.** It shows thresholds. It does not give RER or fuel mix, and it does not correct VO₂.
- **RER is still assumed.** Relative to an assumed 1.0, a true RER of 0.85 changes VO₂ by about +3% and 1.10 by about -2% [calc]. Use one value throughout.
- **A long step test may not reach VO₂max.** Legs can give out first. Call the result "highest VO₂ measured". A true maximum needs its own supervised test.
- **A stage cut short is not steady.** Keep its lactate point, marked, and do not report a steady VO₂ for it.
- **The mask would stay on for over an hour.** Comfort, water in the hose and sensor drift over that time are untested. Starting at a higher power would shorten it.

## Order of Work

1. **Lactate, power and heart rate report.** Needs no box, so it can be built and checked against a past test now.
2. **Raw logger** for the box, with the bench tests.
3. **Add VO₂** to the same report, with its uncertainty.

The [safety gate](../designs/2-box.md#gate-before-anyone-wears-it) is unchanged. Until it is passed, lactate tests are done without the mask.
