# Indicative 3-day schedule for the Haridwar Ardh Kumbh Yatra (any batch, 14 Jan – 20 Apr 2027). Writes rows.json.
import sys; sys.path.insert(0, "../../.claude/skills/punya-kshetras-brand/engine")
from new_rows import m, d, save
DED="Dehradun Airport (Jolly Grant)"; HTL="Hotel near Har Ki Pauri, Haridwar"; HKP="Har Ki Pauri, Haridwar"
DAK="Daksheshwar Mahadev Temple, Kankhal, Haridwar"; NAR="Prachin Narayani Shila Mandir, Haridwar"; MAY="Maya Devi Temple, Haridwar"
KUS="Kushavarta Ghat, Haridwar"; BHM="Bhimgoda Kund, Haridwar"; MAN="Mansa Devi Temple Ropeway, Haridwar"; CHA="Chandi Devi Udan Khatola Ropeway, Haridwar"
SAP="Saptarishi Ashram, Sapt Sarovar, Haridwar"; GAN="Gangeshwar Mahadev Mandir, Haridwar"; AKH="Kumbh Mela Akhada area, Haridwar"
R=[
(1,"12:00","12:30","Arrival","Dehradun Airport","—",0,"Welcome by our team; load luggage",m(DED)),
(1,"12:30","13:45","Car","Dehradun Airport","Hotel, Haridwar",40,"Drive to Haridwar",d(DED,HTL)),
(1,"13:45","14:30","Lunch","Hotel, Haridwar","—",0,"Check-in and lunch",m(HTL)),
(1,"14:30","15:00","Car","Hotel, Haridwar","Kankhal",5,"Drive to Kankhal",d(HTL,DAK)),
(1,"15:00","15:45","Darshan","Daksheshwar Mahadev, Kankhal","—",0,"Daksha Yajña Sthali – where Sati Devi gave up her body",m(DAK)),
(1,"15:45","16:00","Car","Kankhal","Narayani Shila",3,"Short drive",d(DAK,NAR)),
(1,"16:00","16:30","Darshan","Prachin Narayani Shila Mandir","—",0,"Darshan of the sacred Narayani Shila",m(NAR)),
(1,"16:30","16:45","Car","Narayani Shila","Maya Devi Temple",2,"Short drive",d(NAR,MAY)),
(1,"16:45","17:30","Darshan","Maya Devi Shaktipeeth","—",0,"Darshan at the ancient Shaktipeeth, presiding deity of Haridwar",m(MAY)),
(1,"17:30","18:00","Walk","Maya Devi Temple","Kushavarta Ghat",0,"Walk to Kushavarta",d(MAY,KUS,"walking")),
(1,"18:00","18:40","Darshan","Kushavarta Ghat","—",0,"Vidura–Maitreya Saṁvāda Sthali; Bhāgavatam kathā by the Ganga",m(KUS)),
(1,"18:40","19:10","Car","Kushavarta","Bhimgoda Kund",3,"Drive to Bhimgoda",d(KUS,BHM)),
(1,"19:10","19:40","Darshan","Bhimgoda Kund","—",0,"Sacred kund associated with Bhima",m(BHM)),
(1,"19:40","20:00","Car","Bhimgoda","Hotel, Haridwar",2,"Return to the hotel",d(BHM,HTL)),
(1,"20:00","21:00","Dinner","Hotel restaurant, Haridwar","—",0,"Dinner; kirtan",m(HTL)),
(2,"05:00","05:30","Walk","Hotel","Har Ki Pauri",0,"Early walk to the ghat",d(HTL,HKP,"walking")),
(2,"05:30","07:00","Snan","Har Ki Pauri (Gangadwara)","—",0,"Sankalpita Vedic Kumbha Snāna – holy dip in Mother Ganga with Vedic sankalpa",m(HKP)),
(2,"07:00","08:30","Homa","Har Ki Pauri area, Haridwar","—",0,"Maha Kumbha Yajña / Homa",m(HKP)),
(2,"08:30","09:15","Breakfast","Hotel restaurant, Haridwar","—",0,"Breakfast",m(HTL)),
(2,"09:15","09:30","Car","Hotel","Mansa Devi ropeway",2,"Drive to the ropeway",d(HTL,MAN)),
(2,"09:30","11:30","Ropeway","Mansa Devi Temple (Bilva Tirtha)","—",0,"Ropeway up the Bilva hill; darshan of Mansa Devi",m(MAN)),
(2,"11:30","12:30","Satsang","Hotel, Haridwar","—",0,"Vishnu Sahasranāma Pārāyaṇa",m(HTL)),
(2,"12:30","13:30","Lunch","Hotel restaurant, Haridwar","—",0,"Lunch",m(HTL)),
(2,"13:30","14:30","Rest","Hotel, Haridwar","—",0,"Rest",m(HTL)),
(2,"14:30","15:00","Car","Hotel","Chandi Devi ropeway",5,"Drive across the Ganga",d(HTL,CHA)),
(2,"15:00","17:00","Ropeway","Chandi Devi Temple (Nila Parvata)","—",0,"Ropeway up the Nila Parvata; darshan of Chandi Devi",m(CHA)),
(2,"17:00","17:30","Car","Chandi Devi ropeway","Har Ki Pauri",5,"Drive to the ghat",d(CHA,HKP)),
(2,"17:30","19:00","Aarti","Har Ki Pauri","—",0,"Evening Ganga Ārati at Har Ki Pauri",m(HKP)),
(2,"19:00","20:00","Satsang","Hotel, Haridwar","—",0,"Upanyāsam on Gaṅgā Māhātmya; kirtan",m(HTL)),
(2,"20:00","21:00","Dinner","Hotel restaurant, Haridwar","—",0,"Dinner",m(HTL)),
(3,"07:30","08:30","Breakfast","Hotel restaurant, Haridwar","—",0,"Breakfast",m(HTL)),
(3,"08:30","09:00","Halt","Hotel, Haridwar","—",0,"Check-out, load luggage",m(HTL)),
(3,"09:00","09:20","Car","Hotel","Gangeshwar Mahadev",4,"Short drive",d(HTL,GAN)),
(3,"09:20","09:50","Darshan","Gangeshwar Mahadev Mandir","—",0,"Darshan",m(GAN)),
(3,"09:50","10:10","Car","Gangeshwar Mahadev","Sapta Sarovar",4,"Drive to Sapta Sarovar",d(GAN,SAP)),
(3,"10:10","11:00","Darshan","Sapta Sarovar (Saptarishi Ashram)","—",0,"Where the Ganga divided into seven streams for the Saptarishis",m(SAP)),
(3,"11:00","12:30","Sightseeing","Kumbh Mela Akharas","—",0,"Tour of the akharas and sadhu camps of the Kumbh",m(AKH)),
(3,"12:30","13:15","Lunch","Hotel restaurant, Haridwar","—",0,"Lunch",m(HTL)),
(3,"13:15","14:45","Car","Haridwar","Dehradun Airport",40,"Drive to the airport",d(HTL,DED)),
(3,"14:45","15:15","Departure","Dehradun Airport","—",0,"Farewell – return flights after 4 pm",m(DED)),
]
save(R,"rows.json")
