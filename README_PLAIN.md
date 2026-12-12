# Four new ideas tested in the cancer-spread model (plain version)

*Speculative computer modeling only. No medical claims or advice. These are sandbox tests. Nothing was changed in your main model; each idea waits for your go-ahead.*

**What I did.** I made a safe copy of the model (same 3D body, same 7 organs, same seeds as the big forward run). First I checked that the copy gives exactly the same answers as the original, and it did, tank by tank. Then I added your four ideas and ran 1,200 matched "patients" (tanks) for each of 11 setups.

**1. Why cells are sleeping (cause tags).** Every sleeping cell now carries a label for why it sleeps: not enough supply (blood and oxygen), the cell's own pause button (cell-cycle arrest), or the immune system holding it down. About 59% of sleeping time is the cell's own pause button, 21% supply and 20% immune. The pause-button sleepers are also the hardest to get rid of.

**2. Holding vs. clearing.** The hold rule S* still stops every visible tumor (0%), but it barely clears anything (+0.5 points, not reliable) and leaves *more* sleeping cells (+3.8 points). It hides cells. Active removal (an extra clean-up of sleeping cells) clears +1.75 points. Supply-cut clears +0.4. All three together give 0% visible tumors and +4.2 points fully cleared [+2.6 to +5.7], and the sleeping pool shrinks back to normal.

**The "together is more than the sum" part (Universal Decomposition).** Hold + removal clears 1.1 points more than the two add up to separately. All three together clear 1.5 points more. Holding cells still seems to make them easier to remove. Supply-cut and removal just add up, with no bonus. The parts always add back up exactly.

**3. Growing from the edges (frontier).** Letting tumors grow only from their outer edge changed tumor *sizes* (more very big ones) and slightly lowered sleeping cells. It did not change who got a visible tumor or who was cleared, not even in one matched patient.

**4. Is it just randomness? (1/f neutral baseline).** I built a "nothing special is happening" version: every cell is the same, every step is a fixed chance, and organs are chosen only by blood flow.
- **Real signals:** organ preference, sleeping cells "remembering" (they're 4× likelier to wake early than late; random gives about 1.8×), and the stubborn sleeping pool.
- **Not special:** the month-to-month wobble looks the same in the random version (about 1/f), and so do tumor sizes in the normal model.
- **Not a computer glitch:** splitting the work up differently gave identical results in 100 of 100 checks.

*Jargon in one line each:* **paired seeds** = every setup sees the same simulated patients. **95% CI** = the range the true value very likely sits in. **"stuck"** = the effect is real in the whole set and in both halves. **1/f** = a pattern where slow swings are bigger than fast ones.

**Worth adopting?** Cause tags and active removal look worth adding (useful and reliable). Supply-cut is small. Frontier growth matters only if tumor size matters. Keep the neutral baseline as a standing check. Your call on each, and on whether to put this on GitHub.
