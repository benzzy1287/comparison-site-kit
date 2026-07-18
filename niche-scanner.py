#!/usr/bin/env python3
"""
comparison-site niche scanner — turn "which niche to build next" from a hunch
into a scored ranking.

Usage:
  python3 niche-scanner.py            # print the ranked queue
  python3 niche-scanner.py --json     # JSON output

Scoring philosophy:
- The model wins on a data moat + compounding, so favor niches with: high affiliate
  value + complex pricing (a calculator is actually useful) + enough competitors to
  compare + content not yet saturated (nobody has aggregated the full price curves).
- The key counter-intuitive lever = low saturation. However high the commission, if
  there are already ten thousand comparison sites (VPN, hosting), the marginal ranking
  opportunity is ~0.
- Mark every data point verified / unverified; unverified affiliate rates MUST be
  pulled live from the official source before building (never fabricate).

NOTE: the CANDIDATES below are GENERIC PLACEHOLDERS to show the format. Replace them
with your own niches and your own honest scores.
"""
import json
import sys

# Scoring weights (sum to 100)
WEIGHTS = {
    "affiliate_density": 30,   # commission density: value per sale x recurring?
    "pricing_complexity": 20,  # more complex pricing (tiers/hidden/mixed models) = calculator more useful
    "competitor_count": 15,    # need 3+ to sustain a comparison matrix
    "low_saturation": 25,      # * reverse: less comparison content = more opportunity (anti-VPN filter)
    "data_moat": 10,           # is the full price curve still un-aggregated (hardest asset to copy)
}

# Placeholder registry — replace with your own candidates.
CANDIDATES = [
    {
        "niche": "example-category-A (complex pricing, underserved)",
        "status": "candidate",
        "competitors": ["VendorA", "VendorB", "VendorC", "VendorD", "VendorE"],
        "affiliate": "e.g. 30%+ recurring [unverified — verify before building]",
        "affiliate_density": 9, "pricing_complexity": 9, "competitor_count": 8,
        "low_saturation": 8, "data_moat": 9,
        "note": "Illustrative high-fit niche: rich pricing + full curve nobody aggregated yet.",
    },
    {
        "niche": "example-category-B (high commission, saturated)",
        "status": "candidate (red flag)",
        "competitors": ["VendorF", "VendorG", "VendorH", "VendorI"],
        "affiliate": "very high [known-high]",
        "affiliate_density": 10, "pricing_complexity": 5, "competitor_count": 8,
        "low_saturation": 1, "data_moat": 2,
        "note": "Textbook trap: highest commission but thousands of comparison sites already. "
                "High affiliate != good niche.",
    },
    {
        "niche": "example-category-C (moderate everything)",
        "status": "candidate",
        "competitors": ["VendorJ", "VendorK", "VendorL", "VendorM", "VendorN"],
        "affiliate": "some programs [unverified]",
        "affiliate_density": 6, "pricing_complexity": 7, "competitor_count": 9,
        "low_saturation": 4, "data_moat": 5,
        "note": "Middle of the pack: consider as an extension page of a stronger site rather than standalone.",
    },
]


def score(c):
    s = 0.0
    for k, w in WEIGHTS.items():
        s += (c.get(k, 0) / 10.0) * w
    return round(s, 1)


def main():
    as_json = "--json" in sys.argv
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    if as_json:
        print(json.dumps([{**c, "score": score(c)} for c in ranked], ensure_ascii=False, indent=2))
        return
    print("=" * 72)
    print("comparison-site niche scan — probe queue (ranked by model fit)")
    print("weights: affiliate 30 / pricing-complexity 20 / low-saturation 25* / competitors 15 / data-moat 10")
    print("=" * 72)
    for i, c in enumerate(ranked, 1):
        tag = "RED-SEA" if "red flag" in c["status"] else "candidate"
        print(f"\n{i}. [{score(c):>4.1f}] {tag}  {c['niche']}")
        print(f"    competitors: {', '.join(c['competitors'][:5])}")
        print(f"    affiliate:   {c['affiliate']}")
        print(f"    breakdown: affiliate {c['affiliate_density']} / pricing {c['pricing_complexity']} "
              f"/ low-sat {c['low_saturation']} / competitors {c['competitor_count']} / moat {c['data_moat']}")
        print(f"    read: {c['note']}")
    print("\n" + "=" * 72)
    print("next: take the top un-built candidate -> verify affiliate rates live -> fill niche.yaml -> apply the kit")
    print("reminder: high affiliate != good niche. Low saturation (*) is the most counter-intuitive, "
          "most important call.")
    print("")
    print("Two judgment calls the score doesn't capture but can override the ranking:")
    print("  A. Data extraction cost: statically-published pricing > slider/dynamic quotes. Slider niches are")
    print("     easy to misread, and the iron rule forbids unreliable data. On a tie, prefer static-pricing niches.")
    print("  B. Strategic funnel: can the audience feed an existing product of yours? If so, a weak affiliate can")
    print("     be offset by cross-sell. When you override the score, write the reason down so the choice stays auditable.")


if __name__ == "__main__":
    main()
