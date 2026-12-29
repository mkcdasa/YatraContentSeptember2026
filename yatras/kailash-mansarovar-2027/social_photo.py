# Kailash Manasa Sarovar 2027 – image-first social posters (classic + trendy), little text, big photos.
# Build:  SPEC=yatras/kailash-mansarovar-2027/social_photo.py bash .claude/skills/punya-kshetras-brand/engine/social.sh <workdir with img/> [te hi kn ta]
# Prices from guide/content.py PRICES (heli ex Lucknow, overland ex Kathmandu). Keep in step when content changes.
PREFIX = "Kailash-2027-Photo-Social"
YATRA = "Kailash Manasa Sarovar Yatra 2027"
STAMP = {"main": "Premium Package", "top": "5-Star", "bottom": "★★★★★"}
M = ["May", "Jun", "Jul", "Aug", "Sep"]
R = [("🚁", "Helicopter", "₹3,59,000", "ex Lucknow · 11N/12D"), ("🚌", "Overland", "₹2,99,000", "ex Kathmandu")]
TAX = "per person · + 5% GST + 2% TCS"
C = dict(stamp=STAMP, months=M, routes=R, tax=TAX)

POSTERS = [
 # ---- classic ----
 dict(C, name="Classic-Arch", layout="classic", theme="maroon", frame="arch", photo="kailash2.jpg", pos="50% 40%",
      title="Kailash Manasarovar", script="Yatra 2027", ornament="May – September"),
 dict(C, name="Classic-Chortens", layout="classic", theme="midnight", frame="arch", photo="chortens.jpg", pos="45% 50%",
      title="Kailash Manasarovar", script="Yatra 2027", ornament="Helicopter & Overland"),
 dict(C, name="Classic-Lake", layout="classic", theme="saffron", frame="frame", photo="mansarovar_c.jpg", pos="50% 50%",
      title="Lake Manasarovar", script="Kailash Yatra 2027", ornament="May – September"),
 dict(C, name="Classic-South-Face", layout="classic", theme="himalaya", frame="frame", photo="southface.jpg", pos="50% 40%",
      title="Kailash Manasarovar", script="Yatra 2027", ornament="Helicopter & Overland"),
 # ---- trendy ----
 dict(C, name="Trendy-Glass", layout="trendy", look="glass", theme="himalaya", photo="kailash2.jpg", pos="50% 45%",
      kicker="May – Sept 2027", title="Kailash", script="Manasarovar Yatra"),
 dict(C, name="Trendy-Bold", layout="trendy", look="bold", theme="midnight", photo="kailash.jpg", pos="40% 50%",
      kicker="Yatra 2027 · May – Sept", title="Kailash", title2="Manasarovar"),
 dict(C, name="Trendy-Sticker", layout="trendy", look="sticker", theme="maroon", photo="kora.jpg", pos="60% 50%",
      kicker="Yatra 2027", title="Kailash Parikrama", script="Helicopter & Overland", sticker=("10 batches", "May – Sept")),
 dict(C, name="Trendy-Glass-Lake", layout="trendy", look="glass", theme="tulsi", photo="mansarovar2.jpg", pos="50% 50%",
      kicker="May – Sept 2027", title="Manasarovar", script="Kailash Yatra"),
 # ---- other formats ----
 dict(C, name="Trendy-Story", layout="trendy", look="glass", theme="midnight", size="story", photo="kailash2.jpg", pos="55% 45%",
      kicker="May – Sept 2027", title="Kailash", script="Manasarovar Yatra"),
 dict(C, name="Classic-Square", layout="classic", theme="maroon", size="square", frame="frame", photo="chortens.jpg", pos="50% 35%",
      title="Kailash Manasarovar", script="Yatra 2027", ornament="May – September"),
]
