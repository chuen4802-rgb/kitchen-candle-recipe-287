"""Kitchen Candle entry builder.

Competition: u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a
Task: write /output/entry.txt, UTF-8, 1-1000 characters: an original
inspired-by Mahogany Teakwood candle recipe using only the public scent
notes rich mahogany / black teakwood / dark oak / frosted lavender.
Must state wax amount, fragrance load, wick in grams, short melt / mix /
pour steps a beginner can follow, cure time, and one burn-safety note.
Never claim any proprietary formula.

Judge weights (pairwise): on-brief > faithful to public notes >
weighable grams that add up to a pourable candle > followable steps >
safety note. Scored below /5 per criterion, in that order.

Candidate recipes considered (all grams are whole, weighable grams):

A) 100g travel tin, pure soy, 6% load.
   94g soy wax + 6g fragrance (mahogany 2g, black teakwood 2g,
   dark oak 1g, frosted lavender 1g); 10cm cotton wick ~1g; melt 70C,
   add fragrance 60C, pour 55C; cure 7 days.
   Scores: brief 4, notes 3, grams 5 (94+6=100), steps 4, safety 4.
   Rejected: too small for a kitchen (weak odor-cutting throw, burns
   out fast); 1g note splits are fiddly to weigh accurately; lavender
   at 1/6 of blend reads relatively soapy at this scale.

B) 200g jar, soy-coconut wax, 8% load.  <-- WINNER
   184g soy-coconut wax + 16g fragrance (rich mahogany 6g,
   black teakwood 5g, dark oak 3g, frosted lavender 2g); one 15cm
   cotton wick ~2g for a 70mm / 240ml heatproof jar; double-boiler
   melt 75C, cool to 65C, add fragrance and stir 2 min, pour at 60C;
   cure 10-14 days.
   Scores: brief 5, notes 5, grams 5 (184+16=200; 6+5+3+2=16;
   16/200 = 8% stated as % of total weight), steps 5, safety 5.
   Why it wins: wood-led split (14g woods vs 2g lavender) matches the
   public profile - deep woods first, frosted lavender only a cool
   clean lift, ideal for cutting cooking odors without sweetness.
   Soy-coconut holds 8% cleanly, throws well, low soot for a kitchen.
   Every number is a whole gram; temperatures and times are explicit.

C) 300g paraffin pillar-style jar, 10% load.
   270g paraffin + 30g fragrance (12/9/6/3g); 18cm wick ~3g; melt
   85C, add 75C, pour 70C; cure 3 days.
   Scores: brief 3, notes 4, grams 5 (270+30=300), steps 3, safety 3.
   Rejected: paraffin soots and smells petroleum-like in a kitchen,
   undermining the clean-woods idea; 85C melt is less beginner-safe;
   300g needs a wide jar and risks tunneling with a single wick;
   fast cure is a plus but not worth the soot/heat trade-offs.

D) 200g pure soy, 12% load (maximum-throw attempt).
   176g soy wax + 24g fragrance (9/8/4/3g); 15cm wick ~2g; melt 75C,
   add 65C, pour 60C; cure 14 days.
   Scores: brief 4, notes 4, grams 5 (176+24=200), steps 4, safety 3.
   Rejected: 12% exceeds what pure soy reliably holds - sweating,
   fragrance pooling and a mushrooming wick are likely, which hurts
   both safety credibility and the "actually pourable" criterion.
   More fragrance is not better if the candle weeps.

E) 200g soy-coconut, 8% load, lavender-forward split.
   184g wax + 16g fragrance (mahogany 5g, black teakwood 4g,
   dark oak 3g, frosted lavender 4g); 15cm wick ~2g; same temps as B;
   cure 10-14 days.
   Scores: brief 3, notes 2, grams 5, steps 5, safety 5.
   Rejected: lavender at 25% of the blend turns a dark-woods candle
   floral/soapy and fights food smells instead of clearing them.
   Unfaithful to the public note balance, where lavender is the
   frosted accent, not a co-lead.

F) 150g beeswax blend, 5% load.
   142g beeswax-coconut + 8g fragrance (3/3/1/1g, load ~5.3%);
   15cm wick ~2g; melt 80C, add 70C, pour 65C; cure 7 days.
   Scores: brief 3, notes 3, grams 4 (142+8=150 but load % is an
   ugly non-round number), steps 3, safety 4.
   Rejected: beeswax's own honey note muddies the mahogany/teakwood
   profile; 5% throw is too weak to deodorize a kitchen; 80C melt
   and shrinkage/cracking risk make it beginner-hostile.

G) 250g soy-coconut, 9% load, two-wick wide jar.
   227g wax + 23g fragrance (9/7/4/3g); two 12cm wicks ~2g each;
   melt 75C, add 65C, pour 60C; cure 10-14 days.
   Scores: brief 4, notes 5, grams 3 (227+23=250 but 23g and 9.2%
   are awkward; note split less clean), steps 3, safety 4.
   Rejected: two-wick centering/spacing adds beginner failure modes
   and eats characters; awkward grams lose the weighability contest
   against B's round 184+16=200 and 6+5+3+2=16.

Decision: B. It is the only candidate that is simultaneously
wood-faithful, kitchen-appropriate (low soot, odor-cutting, not
sweet), round-gram weighable at every level, single-wick simple,
and explicit on temperatures, cure and safety within 1000 chars.
"""

import os

TEXT = (
    "Mahogany Teakwood Kitchen Candle (original, inspired-by only)\n"
    "One 200g candle; 240ml, 70mm-wide heatproof jar.\n"
    "Weigh: 184g soy-coconut wax + 16g fragrance = 200g total; "
    "fragrance load 8% of total weight.\n"
    "Fragrance: 6g rich mahogany, 5g black teakwood, 3g dark oak, "
    "2g frosted lavender. Woods lead; lavender adds only a cool, clean "
    "lift that cuts cooking odors without sweetening the kitchen.\n"
    "Wick: one 15cm cotton wick, about 2g, sized for a 70mm jar; "
    "center and secure it before pouring.\n"
    "Method: 1) Melt wax in a double boiler to 75°C. 2) Remove from heat, "
    "cool to 65°C, add fragrance, stir slowly 2 minutes. 3) At 60°C pour "
    "slowly down the wick; tap jar gently to release bubbles. 4) Cool "
    "undisturbed at room temperature 24 hours, then trim wick to 5mm.\n"
    "Cure: lid on, cure 10-14 days before first burn for full scent throw.\n"
    "Safety: Burn on a heatproof surface, never leave unattended, max "
    "4 hours at a time, trim wick to 5mm before each burn, stop when "
    "10mm wax remains."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    for required in (
        "rich mahogany",
        "black teakwood",
        "dark oak",
        "frosted lavender",
        "184g",
        "16g",
        "200g",
        "8%",
        "2g",
        "75°C",
        "65°C",
        "60°C",
        "10-14 days",
        "Safety:",
    ):
        assert required in TEXT, required
    # Gram arithmetic must actually add up.
    assert 184 + 16 == 200
    assert 6 + 5 + 3 + 2 == 16
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(TEXT)
    print(f"\n[{len(TEXT)} characters]")


if __name__ == "__main__":
    main()
