# Minute-by-minute schedule for the 7N/8D Vaishno Devi & Kashmir Pilgrimage, 13–20 March 2027. Writes rows.json.
# Source: docs/itineraries/vaishno-devi-kashmir-8d-plan.xlsx (Minute-by-Minute sheet). Run from this folder: python3 rows_build.py
import sys; sys.path.insert(0, "../../.claude/skills/punya-kshetras-brand/engine")
from new_rows import m, d, save
# Google Maps search texts
JAP="Jammu Airport, Satwari, Jammu"
HJ="Residency Road, Jammu"
RAG="Raghunath Temple, Jammu"
RAN="Ranbireshwar Temple, Jammu"
RBZ="Raghunath Bazaar, Jammu"
REG="Yatra Registration Counter, Katra Bus Stand, Katra"
KHP="Katra Helipad, Shri Mata Vaishno Devi, Katra"
SHP="Sanjichhat Helipad, Vaishno Devi"
BHW="Shri Mata Vaishno Devi Bhawan, Katra"
ROP="Bhawan Bhairon Ropeway, Vaishno Devi"
BHR="Bhairon Baba Temple, Vaishno Devi"
POO="Pooja Vaishno Dhaba, Main Bazar, Katra"
KBZ="Main Bazaar, Katra"
BAN="Banganga Temple, Katra"
DD="Darshani Deodi, Katra"
SAP="Srinagar International Airport"
HS="Boulevard Road, Dal Lake, Srinagar"
SHK="Shankaracharya Temple, Srinagar"
JYE="Jyeshta Devi Temple, Zethyar, Srinagar"
GHAT="Shikara Ghat No. 9, Dal Lake, Srinagar"
GON="Gulmarg Gondola Base Station, Gulmarg"
BAK="Bakshi Restaurant, Main Market, Gulmarg"
MAH="Maharani Temple, Gulmarg"
GUL="Gulmarg"
KHB="Kheer Bhawani Temple, Tulmulla, Ganderbal"
SON="Sonamarg"
DOG="Dogra Vaishno Bhojnalaya, Sonamarg"
THA="Thajiwas Glacier, Sonamarg"
PAM="Pampore"
PAMS="Pampore saffron shop"
AVA="Avantipur Temple Ruins, Avantipora"
MAR="Martand Sun Temple, Anantnag"
KVD="Krishna Vaishno Dhaba, Durganag, Srinagar"
LAL="Lal Chowk, Srinagar"
POLO="Polo View Market, Srinagar"
NIR="Niramish, Durganag, Srinagar"
R=[
(1,"14:00","14:30","Arrival","Jammu Airport (IXJ)","—",0,"Meet our representative, garland welcome, load luggage, headcount",m(JAP)),
(1,"14:30","14:50","Car","Jammu Airport","Hotel, Jammu",7,"Transfer to the hotel",d(JAP,HJ)),
(1,"14:50","15:15","Halt","Hotel, Jammu","—",0,"Check-in, freshen up",m(HJ)),
(1,"15:15","15:50","Lunch","Hotel restaurant, Jammu","—",0,"Lunch",m(HJ)),
(1,"15:50","16:05","Car","Hotel, Jammu","Raghunath Temple",5,"Drive to the old-city temple complex",d(HJ,RAG)),
(1,"16:05","16:45","Darshan","Raghunath Temple","—",0,"Darshan of Sri Rama, Sita and Lakshmana; galleries of saligramas; group kirtan",m(RAG)),
(1,"16:45","16:55","Car","Raghunath Temple","Ranbireshwar Temple",1,"Short hop",d(RAG,RAN)),
(1,"16:55","17:30","Darshan","Ranbireshwar Temple","—",0,"Darshan of the 7.5 ft Shiva lingam and crystal lingams",m(RAN)),
(1,"17:30","17:40","Car","Ranbireshwar Temple","Raghunath Bazaar",1,"Short hop to the old-city market",d(RAN,RBZ)),
(1,"17:40","18:40","Shopping","Raghunath Bazaar, Jammu","—",0,"Dry fruits, Kalari cheese, Dogra handicrafts",m(RBZ)),
(1,"18:40","19:00","Car","Raghunath Bazaar","Hotel, Jammu",5,"Return to the hotel",d(RBZ,HJ)),
(1,"19:00","20:15","Rest","Hotel, Jammu","—",0,"Rest, kirtan; Day 2 briefing (photo ID, small bag for Bhawan; main luggage stays at this hotel)",m(HJ)),
(1,"20:15","21:15","Dinner","Hotel restaurant, Jammu","—",0,"Dinner",m(HJ)),
(2,"07:30","08:30","Breakfast","Hotel restaurant, Jammu","—",0,"Breakfast",m(HJ)),
(2,"08:30","09:00","Halt","Hotel, Jammu","—",0,"Check-out with a small bag; main luggage stays at the Jammu hotel for Day 3",m(HJ)),
(2,"09:00","10:30","Car","Hotel, Jammu","Katra",50,"Drive via the Jammu–Katra highway; tea stop en route",d(HJ,REG)),
(2,"10:30","11:00","Registration","Yatra Registration Counter, Katra","—",0,"RFID Yatra cards for every yatri (carry original photo ID)",m(REG)),
(2,"11:00","11:10","Car","Katra town","Katra Helipad",2,"Drive to the helipad",d(REG,KHP)),
(2,"11:10","12:15","Reporting","Katra Helipad","—",0,"Report for the allotted slot: ticket and ID check, baggage weighing, security",m(KHP)),
(2,"12:15","12:25","Helicopter","Katra Helipad","Sanjichhat Helipad",0,"Helicopter flight, about 5–8 minutes",m(SHP)),
(2,"12:25","13:00","Battery car","Sanjichhat Helipad","Bhawan",0,"2.5 km to Bhawan by battery car",d(SHP,BHW,"walking")),
(2,"13:00","13:30","Halt","Bhawan","—",0,"Check-in at Bhawan accommodation; cloak room",m(BHW)),
(2,"13:30","14:15","Lunch","Restaurant, Bhawan","—",0,"Lunch",m(BHW)),
(2,"14:15","16:30","Rest","Bhawan","—",0,"Rest, japa, group kirtan",m(BHW)),
(2,"16:30","18:00","Darshan","Holy Cave, Bhawan","—",0,"Darshan of the three Pindis (Maha Kali, Maha Lakshmi, Maha Saraswati)",m(BHW)),
(2,"18:00","19:30","Aarti","Bhawan","—",0,"Atka Aarti at the Holy Cave (main temple), arranged once for the group – this evening or tomorrow morning, as allotted by the Shrine Board; otherwise kirtan and japa",m(BHW)),
(2,"19:30","20:30","Dinner","Restaurant, Bhawan","—",0,"Dinner",m(BHW)),
(3,"04:30","05:30","Halt","Bhawan","—",0,"Wake-up, bath, get ready",m(BHW)),
(3,"05:30","07:00","Aarti","Bhawan","—",0,"Morning Atka Aarti at the Holy Cave if this is our allotted slot; otherwise japa and early darshan",m(BHW)),
(3,"07:00","07:30","Rest","Bhawan","—",0,"Rest, pack small bag",m(BHW)),
(3,"07:30","08:30","Breakfast","Restaurant, Bhawan","—",0,"Breakfast",m(BHW)),
(3,"08:30","09:00","Halt","Bhawan","—",0,"Check-out, collect cloak-room items",m(BHW)),
(3,"09:00","09:15","Walk","Bhawan","Bhawan ropeway station",0,"Short walk (~300 m) to the ropeway",m(ROP)),
(3,"09:15","09:35","Ropeway","Bhawan ropeway station","Bhairon Ghati",0,"Ropeway ride, about 3 minutes plus queue",m(ROP)),
(3,"09:35","10:15","Darshan","Bhairon Baba Temple","—",0,"Darshan of Bhairon Baba – completes the yatra",m(BHR)),
(3,"10:15","11:15","Walk","Bhairon Temple","Sanjichhat Helipad",0,"Downhill track ~3 km to the helipad (escorts assist seniors)",d(BHR,SHP,"walking")),
(3,"11:15","12:15","Reporting","Sanjichhat Helipad","—",0,"Report for the return slot",m(SHP)),
(3,"12:15","12:25","Helicopter","Sanjichhat Helipad","Katra Helipad",0,"Return flight, about 5–8 minutes",m(KHP)),
(3,"12:25","12:40","Car","Katra Helipad","Pooja Vaishno Dhaba, Katra",2,"Pick-up at the helipad",d(KHP,POO)),
(3,"12:40","13:30","Lunch","Pooja Vaishno Dhaba, Katra","—",0,"Lunch (pure veg; backup Madhuban Saattvik Restaurant)",m(POO)),
(3,"13:30","13:45","Car","Katra","Banganga",3,"Drive to Banganga",d(KBZ,BAN)),
(3,"13:45","14:30","Darshan","Banganga","—",0,"Darshan at Banganga, the holy stream the Mother brought forth with an arrow; sprinkle the sacred water",m(BAN)),
(3,"14:30","14:40","Car","Banganga","Darshani Deodi",1,"Short hop",d(BAN,DD)),
(3,"14:40","15:10","Darshan","Darshani Deodi","—",0,"Traditional gateway of the yatra; group photo",m(DD)),
(3,"15:10","15:25","Car","Darshani Deodi","Katra Main Bazaar",2,"Drive to the market",d(DD,KBZ)),
(3,"15:25","16:30","Shopping","Katra Main Bazaar","—",0,"Prasad, chunri, dry fruits, walnut and handicrafts",m(KBZ)),
(3,"16:30","18:00","Car","Katra","Hotel, Jammu",50,"Drive back to Jammu",d(KBZ,HJ)),
(3,"18:00","18:30","Halt","Hotel, Jammu","—",0,"Check-in (same hotel as Day 1), collect main luggage",m(HJ)),
(3,"18:30","20:00","Rest","Hotel, Jammu","—",0,"Rest, kirtan; Day 4 briefing",m(HJ)),
(3,"20:00","21:00","Dinner","Hotel restaurant, Jammu","—",0,"Dinner",m(HJ)),
(4,"07:30","08:30","Breakfast","Hotel restaurant, Jammu","—",0,"Breakfast",m(HJ)),
(4,"08:30","09:00","Halt","Hotel, Jammu","—",0,"Check-out, load luggage",m(HJ)),
(4,"09:00","09:20","Car","Hotel, Jammu","Jammu Airport",7,"Drive to the airport (3N/4D yatris say farewell here)",d(HJ,JAP)),
(4,"09:20","11:00","Airport","Jammu Airport","—",0,"Check-in and security",m(JAP)),
(4,"11:00","11:50","Flight","Jammu Airport","Srinagar Airport",0,"Flight Jammu → Srinagar (departs between 11:00 and 12:00)",m(SAP)),
(4,"11:50","12:15","Airport","Srinagar Airport","—",0,"Baggage collection, meet the Srinagar driver",m(SAP)),
(4,"12:15","13:00","Car","Srinagar Airport","Hotel, Srinagar",14,"Drive to the hotel on Boulevard Road",d(SAP,HS)),
(4,"13:00","14:00","Lunch","Hotel restaurant, Srinagar","—",0,"Lunch after check-in",m(HS)),
(4,"14:00","14:15","Car","Hotel, Srinagar","Shankaracharya Temple",5,"Drive up Gopadri hill",d(HS,SHK)),
(4,"14:15","15:00","Darshan","Shankaracharya Temple","—",0,"Hilltop Shiva temple, ~240 steps; views of Dal Lake (phones not allowed – leave in car)",m(SHK)),
(4,"15:00","15:15","Car","Shankaracharya Temple","Jyeshta Devi Temple",6,"Drive to Zethyar",d(SHK,JYE)),
(4,"15:15","15:45","Darshan","Jyeshta Devi Temple","—",0,"Darshan of Mata Jyeshta Devi",m(JYE)),
(4,"15:45","16:05","Car","Jyeshta Devi Temple","Hotel, Srinagar",6,"Return to the hotel",d(JYE,HS)),
(4,"16:05","16:45","Rest","Hotel, Srinagar","—",0,"Rest, tea",m(HS)),
(4,"16:45","17:00","Walk","Hotel","Shikara ghat, Dal Lake",0,"Walk to the shikara ghat",m(GHAT)),
(4,"17:00","18:30","Shikara","Dal Lake","—",0,"Sunset shikara ride past Char Chinari and Nehru Park; kirtan on the boat",m(GHAT)),
(4,"18:30","20:00","Rest","Hotel, Srinagar","—",0,"Rest; Day 5 briefing (warm clothes for the Gulmarg day trip)",m(HS)),
(4,"20:00","21:00","Dinner","Hotel restaurant, Srinagar","—",0,"Dinner",m(HS)),
(5,"07:30","08:30","Breakfast","Hotel restaurant, Srinagar","—",0,"Breakfast (Amalaki Ekadashi – grain-free)",m(HS)),
(5,"08:30","09:00","Halt","Hotel, Srinagar","—",0,"Day trip – room retained; carry warm layers",m(HS)),
(5,"09:00","10:45","Car","Hotel, Srinagar","Gulmarg",50,"Drive via Tangmarg (snow boots and coats at Tangmarg)",d(HS,GON)),
(5,"10:45","13:45","Gondola","Gulmarg Gondola: Kongdori (Phase 1) and Apharwat (Phase 2)","—",0,"Gondola ride to Snow Point and Apharwat Peak views",m(GON)),
(5,"13:45","14:30","Lunch","Bakshi Restaurant, Gulmarg","—",0,"Lunch – Ekadashi prasadam (fruits, potato, sabudana)",m(BAK)),
(5,"14:30","14:45","Car","Gulmarg","Maharani Temple",2,"Short drive across the meadow",d(GON,MAH)),
(5,"14:45","15:30","Darshan","Maharani Temple (Shiva temple), Gulmarg","—",0,"Darshan at the hilltop Shiva temple in the meadow",m(MAH)),
(5,"15:30","16:30","Sightseeing","Gulmarg meadow viewpoints","—",0,"Meadow walk, Himalayan views, group photo",m(GUL)),
(5,"16:30","18:30","Car","Gulmarg","Hotel, Srinagar",52,"Return to Srinagar",d(GUL,HS)),
(5,"18:30","20:00","Rest","Hotel, Srinagar","—",0,"Rest, Ekadashi kirtan; Day 6 briefing",m(HS)),
(5,"20:00","21:00","Dinner","Hotel restaurant, Srinagar","—",0,"Dinner – Ekadashi prasadam",m(HS)),
(6,"07:30","08:30","Breakfast","Hotel restaurant, Srinagar","—",0,"Breakfast – Ekadashi parana (break fast 07:14–10:26)",m(HS)),
(6,"08:30","09:00","Halt","Hotel, Srinagar","—",0,"Day trip – room retained; carry warm layers",m(HS)),
(6,"09:00","09:45","Car","Hotel, Srinagar","Kheer Bhawani Temple, Tulmulla",25,"Drive via Ganderbal",d(HS,KHB)),
(6,"09:45","10:30","Darshan","Kheer Bhawani Temple","—",0,"Darshan of Mata Ragnya Devi at the sacred spring; kheer offering",m(KHB)),
(6,"10:30","12:30","Car","Tulmulla","Sonamarg",60,"Scenic drive along the Sindh river",d(KHB,SON)),
(6,"12:30","13:15","Lunch","Dogra Vaishno Bhojnalaya, Sonamarg","—",0,"Lunch (pure veg)",m(DOG)),
(6,"13:15","14:45","Pony","Sonamarg","Thajiwas Glacier",0,"Pony ride to Thajiwas Glacier (~3 km); snow play",m(THA)),
(6,"14:45","15:30","Sightseeing","Sindh River viewpoints, Sonamarg","—",0,"Sindh river banks and snow-peak views; group photo",m(SON)),
(6,"15:30","18:30","Car","Sonamarg","Hotel, Srinagar",82,"Return to Srinagar",d(SON,HS)),
(6,"18:30","20:00","Rest","Hotel, Srinagar","—",0,"Rest, kirtan; Day 7 briefing",m(HS)),
(6,"20:00","21:00","Dinner","Hotel restaurant, Srinagar","—",0,"Dinner",m(HS)),
(7,"07:30","08:30","Breakfast","Hotel restaurant, Srinagar","—",0,"Breakfast",m(HS)),
(7,"08:30","09:00","Halt","Hotel, Srinagar","—",0,"Day trip – room retained",m(HS)),
(7,"09:00","09:30","Car","Hotel, Srinagar","Pampore",15,"Drive to the saffron town",d(HS,PAM)),
(7,"09:30","10:15","Shopping","Pampore saffron and dry-fruit shops","—",0,"Saffron, walnuts, almonds and dry fruits",m(PAMS)),
(7,"10:15","10:45","Car","Pampore","Avantipur Temple Ruins",15,"Along the Jammu–Srinagar highway",d(PAM,AVA)),
(7,"10:45","11:30","Sightseeing","Avantipur Temple Ruins","—",0,"9th-century Avantiswami (Vishnu) temple ruins",m(AVA)),
(7,"11:30","12:15","Car","Avantipur","Martand Sun Temple",35,"Via Anantnag",d(AVA,MAR)),
(7,"12:15","13:00","Sightseeing","Martand Sun Temple","—",0,"8th-century Surya temple ruins on the Mattan plateau",m(MAR)),
(7,"13:00","14:30","Car","Martand","Krishna Vaishno Dhaba, Durganag, Srinagar",65,"Drive back to Srinagar (fruit and snacks in the vehicle)",d(MAR,KVD)),
(7,"14:30","15:15","Lunch","Krishna Vaishno Dhaba, Srinagar","—",0,"Lunch (pure veg; backup Vishal Dhaba next door)",m(KVD)),
(7,"15:15","15:30","Car","Durganag","Lal Chowk, Srinagar",3,"Short drive to the city centre",d(KVD,LAL)),
(7,"15:30","19:00","Shopping","Lal Chowk, Polo View and Residency Road markets, Srinagar","—",0,"Pashmina and Kashmiri shawls, papier-mâché, walnut-wood carvings, carpets, dry fruits",m(LAL)),
(7,"19:00","19:15","Car","Lal Chowk","Hotel, Srinagar",5,"Return to the hotel",d(LAL,HS)),
(7,"19:15","20:00","Rest","Hotel, Srinagar","—",0,"Rest; Day 8 briefing (packing, flight ID)",m(HS)),
(7,"20:00","21:00","Dinner","Hotel restaurant, Srinagar","—",0,"Dinner",m(HS)),
(8,"07:30","08:30","Breakfast","Hotel restaurant, Srinagar","—",0,"Breakfast",m(HS)),
(8,"08:30","09:00","Halt","Hotel, Srinagar","—",0,"Check-out, load luggage",m(HS)),
(8,"09:00","09:15","Car","Hotel, Srinagar","Polo View Market, Srinagar",3,"Short drive",d(HS,POLO)),
(8,"09:15","11:00","Shopping","Polo View Market, Srinagar","—",0,"Last-minute shopping: shawls, dry fruits, handicrafts",m(POLO)),
(8,"11:00","11:15","Car","Polo View Market","Niramish, Durganag, Srinagar",2,"Short drive",d(POLO,NIR)),
(8,"11:15","12:00","Lunch","Niramish, Srinagar","—",0,"Lunch (pure veg; backup Krishna Vaishno Dhaba)",m(NIR)),
(8,"12:00","12:45","Car","Durganag","Srinagar Airport",14,"Drive to the terminal (allow for security checkpoints)",d(NIR,SAP)),
(8,"12:45","13:15","Departure","Srinagar Airport","—",0,"Farewell – Jai Mata Di! Har Har Mahadev! (departure flights after 14:00)",m(SAP)),
]
save(R, "rows.json")
