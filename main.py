import os

# Inspired-by (not the proprietary formula): bitter black coffee kept dark
# against vanilla, white florals lifted by pear and pink pepper, patchouli
# and cedar as the dry base. Grams, steps, cure and patch test in <1000.
TEXT = """Midnight Counter (30ml, ~18% oils)
Base: vanilla absolute 1.8g, patchouli 0.7g, cedarwood 0.9g.
Heart: jasmine absolute 0.8g, orange blossom 0.6g.
Top: coffee CO2 extract 1.2g, pear accord 0.5g, pink pepper 0.15g.
Carrier: perfumer's alcohol to 30ml; dipropylene glycol 1ml to dissolve absolutes.
Mix base in a dark glass bottle, add heart, then top last so the bitter coffee stays dark against the vanilla, not sweet-cafe. Add DPG, then alcohol, cap and shake 1 minute.
Macerate cool and dark 3 weeks, shaking every 2 days; rest 1 more week after first spray test. Coffee softens, vanilla rounds, florals lift. Too sweet: +0.1g coffee; too bitter: +0.2g vanilla, then cure 1 week more.
Patch test: one spray on inner elbow, wait 24h; stop if red or itchy. Keep from eyes, broken skin, children and flames; coffee and spice oils can irritate, so dilute further if needed.
"""


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
