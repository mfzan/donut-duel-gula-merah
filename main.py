#!/usr/bin/env python3
"""Donut Duel entry: Gula Merah-Santan Glazed Donuts.

A yeast-raised donut with an Indonesian palm-sugar and coconut-milk
glaze, toasted coconut, and a pinch of sea salt. Prints the full recipe
to stdout. Deterministic: same output on every run.
"""

RECIPE = """DONUT DUEL: GULA MERAH-SANTAN GLAZED DONUTS
================================================
Soft, pillowy yeast donuts dipped in a warm palm-sugar and coconut-milk
glaze, scattered with toasted coconut and a pinch of flaky sea salt.
Sweet, salty, a little smoky — the donut you make tonight and crave
again tomorrow. Makes 12 donuts. Total time: about 2 hours 30 minutes
(mostly hands-off proving).

INGREDIENTS
-----------
For the dough:
  - 500 g bread flour (about 4 cups, spooned and levelled)
  - 7 g instant yeast (1 packet / 2 1/4 teaspoons)
  - 60 g caster sugar (1/4 cup)
  - 8 g fine sea salt (1 1/2 teaspoons)
  - 1 large egg, at room temperature (about 50 g)
  - 250 ml whole milk, lukewarm (1 cup) — see note below
  - 60 g unsalted butter, softened (4 tablespoons)
  - 1 teaspoon vanilla extract
  - Neutral oil for frying (sunflower or vegetable), about 1 litre

For the gula merah-santan glaze:
  - 150 g gula merah (palm sugar), finely chopped (about 3/4 cup packed)
  - 60 ml coconut milk (1/4 cup), full-fat, well shaken
  - 15 g unsalted butter (1 tablespoon)
  - 1 pinch flaky sea salt, plus more to finish

To finish:
  - 40 g desiccated coconut, toasted until golden (about 1/2 cup)

METHOD
------
1. Warm the milk to 35-38 C (95-100 F) — warm to the touch, never hot.
   Hot milk kills the yeast; cold milk just slows it down.

2. In a large bowl, whisk the flour, yeast, sugar and salt. Make a well
   in the centre and add the egg, vanilla and warm milk. Mix with a wooden
   spoon until a shaggy dough forms, then tip it onto a clean counter.

3. Knead for 8-10 minutes until smooth and elastic. The dough should
   pass the windowpane test: stretch a small piece thin — it should
   become translucent without tearing. Then knead in the soft butter a
   little at a time until fully absorbed and the dough is silky.

4. Shape into a ball, place in a lightly oiled bowl, cover with a damp
   cloth or cling film, and prove in a warm spot for 45-60 minutes, until
   doubled in size. Beginner cue: poke the dough with a floured finger —
   if the dent springs back slowly and only halfway, it is ready. If it
   springs back at once, give it 10 more minutes; if it collapses, it
   has over-proved — reshape and prove 20 minutes.

5. Gently deflate the dough and roll it out on a lightly floured surface
   to 1.5 cm (about 5/8 inch) thick. Cut 12 rounds with an 8 cm cutter
   and punch a 2.5 cm hole in the centre of each (a small cutter, a
   piping tip, or a bottle cap works). Re-roll the scraps once only.

6. Place the rings on squares of baking paper on a tray, cover loosely,
   and prove again for 30-40 minutes until puffy — they should look
   swollen and jiggle slightly when you shake the tray. Under-proved
   donuts fry dense; over-proved ones collapse in the oil.

7. While they prove, make the glaze: melt the gula merah, coconut milk
   and butter in a small saucepan over low heat, stirring, until the
   sugar dissolves completely — about 3-4 minutes. Do not boil it hard
   or the glaze turns grainy. Stir in the pinch of salt, take off the
   heat, and keep warm. It should coat a spoon in a thin, glossy ribbon.

8. Heat the oil in a deep, heavy pan to 170-180 C (340-355 F). No
   thermometer? Drop in a small cube of bread: it should turn golden in
   about 60 seconds. Or dip a wooden chopstick in — steady streams of
   tiny bubbles mean the oil is ready. Too cool and the donuts drink
   oil; too hot and they brown outside while staying raw inside.

9. Slide in 3-4 donuts at a time, paper and all (peel the paper off
   once the donut floats free). Fry 60-90 seconds per side until deep
   golden brown, flipping once with chopsticks or tongs. Lift out and
   drain on a wire rack over paper towels for 2 minutes.

10. While still warm, dip the top of each donut into the warm glaze,
    let the excess drip off for a few seconds, and set on the rack.
    Scatter over the toasted coconut and a tiny pinch of flaky sea salt
    before the glaze sets — about 2 minutes.

11. Eat within a few hours, while the glaze is still slightly tacky and
    the crumb is soft. Leftovers keep 1 day in an airtight tin; warm
    10 seconds in the microwave to bring the glaze back.

WHY THIS WORKS
--------------
The dough sits at roughly 65% hydration once milk, egg and butter are
counted, which is exactly the soft, enriched range a fried donut needs:
rich enough to stay tender, firm enough to hold its ring in hot oil.
Gula merah brings a deep caramel note that white-sugar glaze never
reaches, coconut milk keeps it silky instead of brittle, and the salt
on top is what makes people reach for a second one.

TIPS FOR FIRST-TIMERS
---------------------
- Measure the flour by weight. A cup of flour can vary by 30 g, and
  that is the difference between a pillowy donut and a tough one.
- Fry one test donut first. Cut it open: the crumb should be even,
  pale and springy, with no raw streak in the middle.
- If the glaze thickens as it cools, warm it gently for 30 seconds and
  stir — never add cold water, or it will seize.
"""


def main() -> None:
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
