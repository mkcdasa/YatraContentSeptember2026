# Brand-wide constants for Punya Kshetras / Hare Krishna Golden Temple collateral.
# Nothing here is yatra-specific: per-yatra text lives in the work folder's package.py.
#
# Colour tokens (defined in assets/style.css :root):
#   --plum #3A1452  --plum2 #5B1F7E  --plum3 #2A0D3D   deep purple backgrounds, headings
#   --coral #E8445A --red #D42A2F    --orange #F28C28  call-to-action gradients, badges
#   --gold #E7B24A  --gold2 #F6D58B                    accents, script titles on dark
#   --cream #FFF7EA (page) --ink #2A2131 (text) --muted #6E6077 --line #EADFCB --green #1F6B4F (ticks, meals)
# Fonts: Playfair Display (headings), Great Vibes (script), Poppins (body), Montserrat (labels);
# Noto Sans/Serif Telugu, Devanagari, Kannada, Tamil for translations (assets/fonts/indic).

CONTACT=dict(phone="95053 88886",web1="www.punyakshetras.com",web2="www.hkmhyderabad.org",social="@punyakshetras",
  social_line="Facebook · Instagram · YouTube · X: @punyakshetras · HareKrishnaGoldenTemple",
  email="booking@punyakshetras.com",cancel_email="connect@hkmhyderabad.org",
  address="Swayambhu Sri Lakshmi Narasimha Swamy Kshetram, Road #12, near Anti Corruption Bureau office, NBT Nagar, Banjara Hills, Hyderabad, Telangana 500034")
ORG_LINE="Punya Kshetras is the pilgrimage service of Hare Krishna Golden Temple, Banjara Hills, Hyderabad. Every yatra is led by devotees, with kirtan, japa and the glories of each holy place narrated along the way, sattvic food, careful planning and special attention to elders."
WITH_LINE="with ISKCON Hare Krishna Devotees"
CTA="Book Now →"
BACK_TAGLINE="Pilgrimage is reconnection with God"
PRABHUPADA_QUOTE=("The holy places all over the earth are meant for purifying the polluted consciousness of the human being by an atmosphere surcharged with the presence of the Lord's unalloyed devotees. If anyone visits a holy place, he must search out the pure devotees residing in such holy places, take lessons from them, try to apply such instructions in practical life and thus gradually prepare oneself for moksha.","Srimad Bhagavatam 1.13.10, Purport")

# ---- Marketing highlights shown on every yatra (cover, poster, price card, Why page, back page) ----
LEGACY_LINE="Srila Prabhupada's ISKCON Global (International Society for Krishna Consciousness) – many decades of legacy in serving pilgrims. Every yatra is led by ISKCON devotees."
LEGACY_SHORT="Srila Prabhupada's ISKCON Global · many decades of legacy · led by ISKCON devotees"
EARLY="Early bird offer for the first 20 registrations – call 95053 88886 for details"
ORIENT="Free orientation before you decide – on Zoom, Google Meet or in person, with the complete yatra details"
ORIENT_SHORT="Free orientation · Zoom, Google Meet or in person"
# Standard promise points (master template points 3-4, 13-14, 19-21, 25-28, 34-36). Shown on the brochure promise page.
YATRIS="10,000+ yatris served over more than a decade"
TRUSTED="Trusted by business leaders, doctors, lawyers, IAS officers, government officials, school founders, software engineers and senior citizens"
PROMISE=[("Safety & support",["24×7 medical support and medical aid; we try to arrange a doctor with the group","Travel insurance included","24×7 helpline throughout the yatra","WhatsApp group for each batch","Senior-citizen friendly – special care for senior citizens"]),
("Comfort & care",["Pony, palki and porter arranged well in advance – paid separately","Same-gender room sharing; single occupancy at extra cost","Escorted group flights from different cities","Welcome at the destination airport"]),
("Easy booking",["Part payment and instalment plans","Special offers for families, groups and referrals","Early bird offer for the first 20 registrations","Free orientation before you decide","Big groups: a special batch on any dates of your choice"]),
("Gifts & memories",["Welcome kit with lots of goodies","Take-home prasadam and goodies","Photo albums, videos, shorts and reels","Participation certificate"])]
CARE_SHORT="24×7 medical support · Senior-citizen friendly · Travel insurance · 24×7 helpline · Welcome kit & take-home prasadam"
PREMIUM="Premium Yatra"
PREMIUM_PKG="Premium Package"
import os as _os
STAMP_CSS="\n".join(l for l in open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"..","assets","style.css")).read().split("\n") if l.startswith(".pstamp"))
def stamp(main=PREMIUM_PKG, top="★", style="", bottom="★ ★ ★"):
    "Premium seal stamp (gold rosette + ribbons); CSS .pstamp in assets/style.css"
    import html as _h
    return (f'<div class="pstamp" style="{style}"><div class="pkr"></div><div class="pkb"></div><div class="pko"><div class="pki">'
            f'<span class="pkt">{_h.escape(top)}</span><span class="pkm">{_h.escape(main)}</span><span class="pkx">{_h.escape(bottom)}</span></div></div></div>')
GROUP_BATCH="Big group? Request a special batch on any dates of your choice"
SENIOR="Senior-citizen friendly – special care for senior citizens"
SATSANG="Lively satsang and katha · stories from the Puranas and Vedas · Q&A sessions · melodious bhajans · divine dance · Vedic games and prizes · sthala purana in multiple languages"
ISKCON_FULL="ISKCON – International Society for Krishna Consciousness"
PAY_SHORT="Part payment & instalments · Family, group & referral offers · Travel insurance included"

# Central Government gazetted holidays (DoPT O.M. 16 Jul 2026). Shown as a small line under batch dates.
HOLIDAYS={"2027-01-26":"Republic Day","2027-03-10":"Id-ul-Fitr","2027-03-23":"Holi","2027-03-26":"Good Friday",
 "2027-04-15":"Ram Navami","2027-04-19":"Mahavir Jayanti","2027-05-17":"Bakrid","2027-05-20":"Buddha Purnima",
 "2027-06-16":"Muharram","2027-08-15":"Independence Day","2027-08-25":"Janmashtami","2027-10-02":"Gandhi Jayanti",
 "2027-10-09":"Dussehra","2027-10-29":"Diwali","2027-11-14":"Guru Nanak Jayanti","2027-12-25":"Christmas"}
def offline(start, days):
    """'2 Sat/Sun · Holi Tue 23 Mar' for a batch starting on ISO date `start` lasting `days` days ('' if none)."""
    import datetime as _d
    b=_d.date.fromisoformat(start); ds=[b+_d.timedelta(i) for i in range(days)]
    wk=sum(x.weekday()>=5 for x in ds); hol=[f"{HOLIDAYS[x.isoformat()]} {x:%a %d %b}" for x in ds if x.isoformat() in HOLIDAYS]
    parts=([f"{wk} Sat/Sun"] if wk else [])+hol
    return " · ".join(parts)
def wdates(start, days):
    """'Sat 13 – Tue 16 Mar 2027' (weekday on both ends)."""
    import datetime as _d
    b=_d.date.fromisoformat(start); e=b+_d.timedelta(days-1)
    return f"{b:%a %d %b} – {e:%a %d %b %Y}" if b.month!=e.month else f"{b:%a %d} – {e:%a %d %b %Y}"

WHY=[("ISKCON Global legacy","Srila Prabhupada's ISKCON Global – many decades of serving pilgrims; every yatra led by ISKCON devotees"),
("Free orientation","Zoom, Google Meet or in-person session with the complete yatra details before you decide"),
("Sattvic food","Pure-vegetarian meals planned for every day; no onion-garlic on request"),
("Pre-approved stays","Hotels checked and approved by Punya Kshetras, not booked blind"),
("Comfortable transport","Clean, well-kept vehicles with experienced hill drivers"),
("Senior-citizen friendly","Special care for senior citizens – escorts, unhurried pace, help at every step"),
("Narration by devotees","Sthala purana and the glories of each holy place, in Telugu, Hindi and English"),
("Family-like yatra","Kirtan, japa and satsang every day with ISKCON Hare Krishna devotees"),
("No hidden charges","All-inclusive: stays, meals and transfers in one clear package price"),
("Early bird offer","Special offer for the first 20 registrations – call 95053 88886 for details")]
EXPERIENCES=["Melodious bhajans & kirtans","Sthala purana narrations","Comfortable stay","Relaxed itinerary","Special care for seniors","Sattvic food"]

# Package extra_terms are inserted after "Rescheduling".
TERMS=[
("Booking & payment","Seats are confirmed only after the advance is received. Full and final payment is due before departure; yatris cannot join the tour otherwise. We accept bank transfer, UPI, cheque and cash; card payments carry 2% extra."),
("Cancellation by yatri","Requests must be sent in writing to {cancel_email}. More than 45 days before travel: 30% of tour cost retained, 70% refunded. 45 to 30 days: 50% retained. Less than 30 days, no-show, or after the tour starts: no refund. Refunds are paid after 30 days of cancellation."),
("Rescheduling","Allowed once, subject to availability, on payment of 10% of the tour cost, if requested at least 7 days before travel. Later requests are treated as a cancellation."),
("Medical","Please tell us about any medical condition or special need at the time of booking. Consult your doctor before the yatra. Punya Kshetras is not liable for medical emergencies; evacuation costs are borne by the yatri."),
("Government levies","Any increase in taxes, temple or government charges after booking is payable by the yatris before departure."),
("Conduct","We may cancel the participation of any yatri who is unruly, intoxicated or unsafe to travel, without refund."),
("Cancellation by us","If we cancel the yatra, the amount paid is refunded in full; no compensation is payable for consequential loss."),
("Disputes","Subject to the jurisdiction of courts in Hyderabad, Telangana. Booking implies acceptance of these terms.")]
FAQ_COMMON=[
("What ID do I need?","Original Aadhaar or passport for every yatri, for hotels, temple registration and flights."),
("What food is served?","Pure-vegetarian meals throughout; no onion-garlic food on request.")]
COMMON_DOS=["Carry original photo ID at all times","Report 10 minutes before every departure","Stay with your buddy; wear the group scarf","Use cloak rooms before darshan"]
COMMON_DONTS=["No phones, cameras or leather goods in darshan areas","Don't buy prasad from touts","Don't wear new shoes","Don't leave the group without telling the leader"]

# Yatri itinerary "A spiritually enriching yatra" boxes (package may prepend its own highlights).
SPECIAL=[("Kirtan & bhajans","Every day, on the road, at the temples and in the evenings"),
 ("Pastimes & sthala purana","The glories and history of each holy place, narrated by devotees"),
 ("Interactive sessions","Q&A, sharing of realisations and getting to know fellow yatris"),
 ("Cared for by devotees","Every detail managed by Hare Krishna Golden Temple devotees, with special care for seniors")]
MEMO="Filled with kirtans, bhajans, pastimes and sthala purana narrations – a truly memorable experience."
MEAL_TABLE_NOTE="All meals are included. Lunch restaurants are our probable choices near each temple and may change on the day for timing, crowd or quality. Tap any name or place for its Google Maps location. No onion-garlic food on request."
TIMING_NOTE="Timings are indicative and may change with flight slots, weather and darshan queues. Distances by road are approximate."

HELI='<svg viewBox="0 0 64 40" class="hico"><rect x="6" y="3" width="52" height="3" rx="1.5"/><rect x="30" y="5" width="4" height="7"/><path d="M14 22c0-6 6-11 16-11h6c8 0 14 6 14 13 0 4-3 7-7 7H24c-6 0-10-4-10-9z"/><path d="M14 21H3l-2-6h4l3 4h6z"/><path d="M22 34h28l2 3H20z"/></svg>'
PHONE_SVG='<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="{c}" style="{s}"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
PIN='<svg viewBox="0 0 24 24" class="pin"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
ICON=lambda p:f'<svg viewBox="0 0 24 24" fill="none" stroke="#D42A2F" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
ICONS=[ICON('<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>'),
ICON('<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'),
ICON('<path d="M2 18v-6a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v6"/><path d="M2 18h20M4 10V6h7v4"/>'),
ICON('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
ICON('<circle cx="9" cy="7" r="3"/><path d="M3 21v-2a5 5 0 0 1 10 0v2"/><path d="M17 11v10M17 11l3 3"/>'),
ICON('<path d="M3 12h18a9 9 0 0 1-18 0z"/><path d="M8 8c0-2 2-2 2-4M13 8c0-2 2-2 2-4"/>')]

# Brand images available to every package (merged into the package imgmap).
BRAND_IMG={"prabhupada":{"src":"brand/prabhupada.jpg"},"moments1":{"src":"img/moments1.jpg"},
 "moments2":{"src":"img/moments2.jpg"},"joined":{"src":"img/joined.jpg"}}
LANGS={"te":"Telugu","hi":"Hindi","kn":"Kannada","ta":"Tamil"}


# Srila Prabhupada's ISKCON Global logo (assets/brand/iskcon_global.png, ~2.6:1). Default centre logo (center_logo="iskcon_global").
def iskcon_global(h):
    hs = h if isinstance(h, str) else f"{h}px"
    return f'<span class="isk ig" style="display:inline-block;padding:0;background:none"><img src="brand/iskcon_global.png" style="height:{hs};display:block"></span>'

# Srila Prabhupada's ISKCON Banjara Hills logo, rebuilt as photo + lettering (crisp at any size).
# Used instead of the round seal when a package sets center_logo="iskcon".
def iskcon_logo(h, place=True):
    """HTML for the ISKCON Banjara Hills logo, h = photo height in px (or a CSS length string)."""
    hs = h if isinstance(h, str) else f"{h}px"
    return (f'<span class="isk" style="display:inline-flex;align-items:center;gap:calc({hs}*.08);padding:0;background:none">'
            f'<img src="brand/prabhu_head.png" style="height:{hs};display:block">'
            f'<span style="display:block;font-family:Montserrat;color:#9b2047;line-height:1;text-align:left">'
            f'<span style="display:block;font-weight:700;font-size:calc({hs}*.17);letter-spacing:.02em">SRILA PRABHUPADA\'S</span>'
            f'<span style="display:block;font-weight:800;font-size:calc({hs}*.46);letter-spacing:-.01em;transform:scaleX(.9);transform-origin:left">ISKCON</span>'
            + (f'<span style="display:block;font-weight:700;font-size:calc({hs}*.2);letter-spacing:.04em">BANJARA HILLS</span>' if place else '')
            + '</span></span>')
