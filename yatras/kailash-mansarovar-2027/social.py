# Kailash Manasa Sarovar 2027 – social posters (engine/social.py). Build:
#   bash .claude/skills/punya-kshetras-brand/engine/social.sh yatras/kailash-mansarovar-2027
# Facts come from guide/content.py (prices, batches, full-moon dates). Keep them in step when content changes.
import datetime as _d
PREFIX = "Kailash-2027-Social"
YATRA = "Kailash Manasa Sarovar Yatra 2027"
_W = lambda md: _d.date(2027, int(md[:2]), int(md[3:])).strftime("%a")
_M = lambda md: _d.date(2027, int(md[:2]), int(md[3:])).strftime("%d %b").lstrip("0")
HELI = "05-13 05-31 06-12 06-22 07-04 07-14 08-12 08-25 09-11 09-24".split()
HELI_FULL = "05-13 06-12 07-14 08-12 09-11".split()
OVER = "05-14 05-30 06-13 06-28 07-13 07-29 08-11 08-25 09-10 09-20".split()
OVER_FULL = "05-14 06-13 07-13 08-11 09-10".split()
_cards = lambda L, F: [(_W(x), _M(x), "Full moon" if x in F else "", x in F) for x in L]
STAMP = {"main": "Premium Package", "top": "5-Star", "bottom": "★★★★★"}

POSTERS = [
 dict(name="Kailash-Hero", layout="hero", theme="midnight", photo="kailash2.jpg", pos="50% 45%", stamp=STAMP,
      kicker="Yatra 2027 · Now booking", title="Kailash", script="Manasa Sarovar Yatra",
      line="Darshan of the eternal abode of Lord Shiva – with ISKCON Hare Krishna devotees",
      chips=["🚁 Helicopter", "🚌 Overland", "🌍 NRI batches"]),
 dict(name="Helicopter-Route", layout="split", theme="himalaya", photo="kailash2.jpg", pos="50% 40%", stamp=STAMP, photo_share=.46,
      kicker="By helicopter · 11N / 12D", title="The shortest route to Kailash",
      points=[("🚁", "Simikot ⇄ Hilsa by helicopter"), ("🏨", "5-star hotels, Lucknow & Nepalgunj"),
              ("🔱", "Rudrabhishekam at Mansarovar"), ("🛡️", "Visa, permit & insurance included")],
      price=("₹3,59,000", "per person · ex Lucknow\n+ 5% GST + 2% TCS")),
 dict(name="Our-Yatris", layout="mosaic", theme="maroon", photos=["j_t5.jpg", "j_t12.jpg", "j_a35.jpg", "j_s7.jpg", "j_t3.jpg"], stamp=False,
      kicker="Our yatris · June 2026", title="Your own group", script="never mixed with any other"),
 dict(name="10000-Yatris", layout="stat", theme="tulsi", photos=["j_a36.jpg", "j_s3.jpg", "j_t8.jpg"], stamp=False,
      kicker="Trusted for over a decade", number="10,000+", label="yatris served",
      line="Srila Prabhupada's ISKCON Global – many decades of legacy in serving pilgrims"),
 dict(name="Prabhupada-Quote", layout="quote", theme="saffron", photo="../brand/prabhupada.jpg", pos="50% 25%", stamp=False,
      quote="The holy places all over the earth are meant for purifying the polluted consciousness of the human being.",
      source="Srila Prabhupada · Srimad Bhagavatam 1.13.10, Purport"),
 dict(name="Helicopter-Batches", layout="dates", theme="midnight", stamp=STAMP,
      kicker="Helicopter · all 10 batches", title="Choose your dates", dates=_cards(HELI, HELI_FULL),
      note="✨ Gold = full-moon batch · ₹3,59,000 + 5% GST + 2% TCS"),
 dict(name="Overland-Batches", layout="dates", theme="lotus", stamp=STAMP,
      kicker="Overland · all 10 batches", title="Choose your dates", dates=_cards(OVER, OVER_FULL),
      note="✨ Gold = full-moon batch · ₹2,99,000 ex Kathmandu + 5% GST + 2% TCS"),
 dict(name="Early-Bird", layout="offer", theme="maroon", photo="j_t11.jpg", stamp=STAMP,
      kicker="Limited offer", big="Early [bird] offer", line="For the first 20 registrations on every Kailash 2027 batch",
      ticket=("First 20 registrations", "Call 95053 88886 for details")),
 dict(name="Kailash-Story", layout="hero", theme="midnight", size="story", photo="j_t11.jpg", pos="50% 40%", stamp=STAMP,
      kicker="Yatra 2027", title="Kailash", script="Manasa Sarovar Yatra", line="Helicopter · Overland · NRI batches · May – Sept 2027"),
 dict(name="Rudrabhishekam-Square", layout="hero", theme="maroon", size="square", photo="j_a35.jpg", pos="50% 60%", stamp=False,
      kicker="For every yatri", title="Rudrabhishekam", script="at Lake Mansarovar"),
]
