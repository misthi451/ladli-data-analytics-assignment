"""Skill for All funnel analysis (synthetic example data only).
Replace the sample counts with LMS/GA4 extracts joined by learner_id.
"""
import pandas as pd

# Synthetic cohort counts by channel: registrations -> starters -> completions -> certificates
data = pd.DataFrame([
    {"channel": "Institution partner", "registrations": 12000, "starters": 8400, "completions": 5040, "certificates": 4788},
    {"channel": "Social media", "registrations": 20000, "starters": 9000, "completions": 3600, "certificates": 3240},
    {"channel": "WhatsApp referral", "registrations": 6000, "starters": 4200, "completions": 2940, "certificates": 2793},
    {"channel": "Organic search", "registrations": 8000, "starters": 4800, "completions": 2880, "certificates": 2592},
])
for a, b in [("registrations","starters"),("starters","completions"),("completions","certificates")]:
    data[f"{a}_to_{b}_pct"] = (100 * data[b] / data[a]).round(1)
data["overall_success_pct"] = (100 * data["certificates"] / data["registrations"]).round(1)
print(data.to_string(index=False))
print("\nBiggest gap:", data.loc[data["starters_to_completions_pct"].idxmin(), "channel"], "starter-to-completion conversion")
print("Best overall success:", data.loc[data["overall_success_pct"].idxmax(), "channel"])
# Next steps in production: cohort by week/state/language/device, drop-off lesson,
# median days per stage, cost per certificate by channel, A/B test reminders.
