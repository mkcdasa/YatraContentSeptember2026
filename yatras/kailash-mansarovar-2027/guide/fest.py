import datetime as D, json
F = {
3:{4:"Vijaya Ekadashi",5:"Shukra Pradosh Vrat",6:"Maha Shivaratri",8:"Somavati Amavasya, Magha Amavasya",10:"Phulera Dooj",15:"Meena Sankranti",18:"Amalaki Ekadashi",20:"Shani Pradosh Vrat",21:"Holika Dahan",22:"Holi, Phalguna Purnima (Gaura Purnima)",24:"Bhai Dooj",25:"Bhalachandra Sankashti",27:"Ranga Panchami",28:"Sheetala Saptami",30:"Sheetala Ashtami"},
4:{2:"Papamochani Ekadashi",4:"Ravi Pradosh Vrat",6:"Phalguna Amavasya",7:"Ugadi, Gudi Padwa, Chaitra Navratri begins",9:"Matsya Jayanti, Gangaur",11:"Lakshmi Panchami",12:"Yamuna Chhath",14:"Mesha Sankranti (Solar New Year)",15:"Rama Navami",17:"Kamada Ekadashi",18:"Ravi Pradosh Vrat",20:"Hanuman Jayanti, Chaitra Purnima",24:"Vikata Sankashti"},
5:{2:"Varuthini Ekadashi",4:"Bhauma Pradosh Vrat",6:"Chaitra Amavasya",8:"Parashurama Jayanti",9:"Akshaya Tritiya",12:"Ganga Saptami",14:"Sita Navami",15:"Vrishabha Sankranti",16:"Mohini Ekadashi",17:"Soma Pradosh Vrat",18:"Narasimha Jayanti",19:"Kurma Jayanti",20:"Buddha Purnima, Vaishakha Purnima",21:"Narada Jayanti",23:"Ekadanta Sankashti"},
6:{1:"Apara Ekadashi",2:"Budha Pradosh Vrat",4:"Vat Savitri Vrat, Shani Jayanti, Vaishakha Amavasya",13:"Ganga Dussehra",14:"Nirjala Ekadashi, Gayatri Jayanti",15:"Mithuna Sankranti",16:"Budha Pradosh Vrat",18:"Vat Purnima Vrat, Jyeshtha Purnima",22:"Krishnapingala Sankashti",30:"Yogini Ekadashi"},
7:{1:"Guru Pradosh Vrat",4:"Jyeshtha Amavasya, Ashadha Navratri begins",5:"Jagannath Rathyatra",14:"Devshayani Ekadashi",15:"Guru Pradosh Vrat",16:"Karka Sankranti",18:"Guru Purnima, Vyasa Puja, Ashadha Purnima",22:"Gajanana Sankashti",29:"Kamika Ekadashi (Smarta)",30:"Kamika Ekadashi (Vaishnava)",31:"Shani Pradosh Vrat"},
8:{2:"Somavati Amavasya, Ashadha Amavasya, Surya Grahan",4:"Hariyali Teej",6:"Nag Panchami",7:"Kalki Jayanti",12:"Shravana Putrada Ekadashi",13:"Varalakshmi Vrat",14:"Shani Pradosh Vrat",17:"Raksha Bandhan, Shravana Purnima, Simha Sankranti, Chandra Grahan",20:"Kajari Teej, Heramba Sankashti",25:"Krishna Janmashtami",28:"Aja Ekadashi",29:"Ravi Pradosh Vrat",31:"Shravana Amavasya (Pithori Amavasya)"},
9:{3:"Varaha Jayanti, Hartalika Teej",4:"Ganesh Chaturthi, Rishi Panchami",6:"Balarama Jayanti",7:"Lalita Saptami",8:"Radha Ashtami, Mahalakshmi Vrat begins",11:"Parsva Ekadashi",12:"Vamana Jayanti",13:"Soma Pradosh Vrat",14:"Anant Chaturdashi, Ganesh Visarjan",15:"Bhadrapada Purnima",16:"Pitru Paksha begins",17:"Vishwakarma Puja, Kanya Sankranti",19:"Vighnaraja Sankashti",23:"Mahalakshmi Vrat ends",26:"Indira Ekadashi",27:"Soma Pradosh Vrat",29:"Sarva Pitru Amavasya",30:"Navratri begins (Ghatasthapana)"},
10:{1:"—"}}
FEST={}
for m,d in F.items():
  for day,n in d.items():
    if n!="—": FEST[D.date(2027,m,day)]=n
