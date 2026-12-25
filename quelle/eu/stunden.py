# Baut die 8 Präsentationen der Einheit Europäische Union (Geo Kl. 10)
import json,os
R='/home/user/praesentation/praesentationen/'
POS=json.load(open('/home/user/eu/pos.json'))
ST='img/eu_stumm_eu.svg'
def ende(nr,txt,nxt,notiz): return {"typ":"ende","bild":ST,"dim":0.5,"titel":"Mission geschafft!","unter":txt,"naechste":nxt,"notiz":notiz}
EU27=["Belgien","Bulgarien","Dänemark","Deutschland","Estland","Finnland","Frankreich","Griechenland","Irland","Italien","Kroatien","Lettland","Litauen","Luxemburg","Malta","Niederlande","Österreich","Polen","Portugal","Rumänien","Schweden","Slowakei","Slowenien","Spanien","Tschechien","Ungarn","Zypern"]
S={}
# ---------------- Stunde 1
S['geo10-eu-1-gemeinschaft']=("EU 1: Die EU – 27 Staaten, eine Gemeinschaft",[
 {"typ":"titel","bild":ST,"dim":0.45,"kicker":"Neue Einheit","heft":True,"titel":"Die Europäische Union","unter":"Stunde 1: 27 Staaten, eine Gemeinschaft",
  "notiz":"Neue Einheit, neue große Überschrift ins Heft: „Die Europäische Union“. Darunter kleiner: „27 Staaten, eine Gemeinschaft“. Kurz sagen, worum es in den nächsten Wochen geht: Was ist die EU, offene Grenzen, Euro, wie Autos in ganz Europa gebaut werden, arm und reich in Europa, wie die EU hilft."},
 {"typ":"abst","kicker":"Einstieg","frage":"Wie viele Staaten gehören heute zur EU?","optionen":["12","19","27","44"],"richtig":2,
  "notiz":"Schüler stimmen mit Handy/iPad ab (QR mit Q). Auflösung: 27 Staaten. 44 wäre ungefähr ganz Europa, 12 sind die Sterne auf der Flagge (die Zahl 12 steht für Vollständigkeit, nicht für Länder), 19 waren es beim Euro bis 2022."},
 {"typ":"text","kicker":"Warum gibt es die EU?","bild":ST,"dim":0.82,"titel":"Nie wieder Krieg","punkte":[
   "1945: Europa liegt nach dem Zweiten Weltkrieg in Trümmern.",
   "Idee: Wer zusammen Handel treibt, führt keinen Krieg gegeneinander.",
   "1957: Sechs Staaten gründen die Europäische Wirtschaftsgemeinschaft (EWG).",
   "1993: Aus der Gemeinschaft wird die Europäische Union (EU).",
   "Seitdem kommen immer mehr Staaten dazu."],"nacheinander":True,
  "fuss":"2012 bekam die EU den Friedensnobelpreis.",
  "notiz":"Punkte nacheinander aufdecken. Fragen: Wer von euren Großeltern hat noch Krieg erlebt? Zusammenhang deutlich machen: Länder, die voneinander abhängig sind (Handel), haben kein Interesse an Krieg. Gründer 1957: Deutschland (West), Frankreich, Italien, Belgien, Niederlande, Luxemburg (Römische Verträge)."},
 {"typ":"bild","kicker":"Karte","bild":"img/eu_erweiterung.svg","fit":"contain","titel":"Von 6 auf 27 Staaten",
  "notiz":"Karte kurz gemeinsam lesen. Dunkelblau = Gründer 1957. 2004 die größte Erweiterung: 10 Staaten, vor allem aus dem ehemaligen Ostblock. Grau = Großbritannien, 2020 ausgetreten (Brexit). Hellgrün = Beitrittskandidaten. Nächste Folie: Partnerauftrag zur Karte."},
 {"typ":"text","kicker":"Partnerarbeit · 3 Minuten","bild":"img/eu_erweiterung.svg","dim":0.85,"titel":"Lest die Karte zu zweit","punkte":[
   "1. Welche sechs Staaten haben die EU gegründet?",
   "2. In welchem Jahr kamen die meisten Staaten dazu?",
   "3. Wann ist Deutschlands Nachbar Polen beigetreten?",
   "4. Welches Land ist wieder ausgetreten?"],
  "notiz":"Partnerarbeit mündlich, Ergebnisse auf Zuruf. Lösung: 1. Deutschland, Frankreich, Italien, Belgien, Niederlande, Luxemburg. 2. 2004 (10 Staaten). 3. 2004. 4. Großbritannien (2020, Brexit). Karte bei Bedarf mit Pfeil links zurück zeigen."},
 {"typ":"karte","kicker":"Topografie","titel":"Die 27 Mitgliedstaaten","bild":"img/eu_staaten.svg","farbe":"teal","liste":[f"{i+1} {n}" for i,n in enumerate(EU27)],
  "notiz":"Erst nur die Karte zeigen: Partner raten mit dem Atlas, welches Land welche Nummer hat (Atlas: Europa politisch). Mit dem nächsten Klick kommen die Namen. Die Nummern sind alphabetisch. Wer will, schreibt die Liste ins Heft (prüfungsrelevant: Staaten Europas)."},
 {"typ":"text","kicker":"Steckbrief","heft":True,"bild":ST,"dim":0.82,"titel":"Die EU in Zahlen","chips":["27 Staaten","ca. 450 Mio. Einwohner","24 Amtssprachen","Hauptsitz: Brüssel"],
  "punkte":["Flagge: 12 goldene Sterne auf Blau","Europatag: 9. Mai"],
  "notiz":"Steckbrief ins Heft. Zahl: Eurostat 1.1.2026 rund 452 Mio. Einwohner, zum Vergleich Deutschland 83 Mio. Die 12 Sterne stehen für Einheit und Vollständigkeit, nicht für die Zahl der Länder. Brüssel ist Sitz der EU-Kommission, das Parlament tagt auch in Straßburg."},
 {"typ":"tipp","kicker":"Arbeitsphase","frage":"Wo liegt Brüssel, der Hauptsitz der EU?","bild":"img/eu_stumm.svg","ratio":POS['ratio'],"ziel":POS['bruessel'],"radius":4,"name":"Brüssel","info":"Brüssel ist die Hauptstadt von Belgien. Hier sitzen die EU-Kommission und der Rat der EU.",
  "notiz":"Schüler tippen auf ihrem Gerät auf die Karte (ohne Namen). Erst nur die Anzahl, mit Weiter-Klick alle Punkte und die Lösung. Wer nah dran war?"},
 {"typ":"text","kicker":"Nicht dabei","bild":ST,"dim":0.82,"titel":"Wer gehört (noch) nicht zur EU?","punkte":[
   "Norwegen, die Schweiz und Island wollen nicht beitreten, arbeiten aber eng mit der EU zusammen.",
   "Großbritannien ist 2020 ausgetreten (Brexit).",
   "Beitrittskandidaten: z. B. Montenegro, Albanien, Serbien, die Ukraine, Moldau, die Türkei.",
   "Montenegro könnte als Nächstes beitreten, vielleicht 2028."],"nacheinander":True,
  "notiz":"Stand Dezember 2026: 9 offizielle Beitrittskandidaten (Albanien, Bosnien und Herzegowina, Georgien, Moldau, Montenegro, Nordmazedonien, Serbien, Ukraine, Türkei), Kosovo möglicher Kandidat. Montenegro ist am weitesten, Ziel Beitritt 2028. Seit Kroatien 2013 ist kein Land dazugekommen. Island hat 2026 über die Wiederaufnahme der Gespräche abgestimmt."},
 {"typ":"text","kicker":"Definition","heft":True,"bild":ST,"dim":0.85,"titel":"Europäische Union (EU)",
  "kasten":"Die Europäische Union ist ein Zusammenschluss von 27 europäischen Staaten. Sie arbeiten in Wirtschaft und Politik eng zusammen, damit es in Europa Frieden und Wohlstand gibt.",
  "notiz":"Definition ins Heft. Langsam vorlesen, abschreiben lassen."},
 {"typ":"merke","kicker":"Merke","bild":ST,"heft":True,"farbe":"teal","punkte":[
   "Die EU wurde gegründet, damit es in Europa keinen Krieg mehr gibt.",
   "Aus 6 Gründerstaaten (1957) sind 27 Mitgliedstaaten geworden.",
   "Wer eng zusammenarbeitet und handelt, braucht einander und hält Frieden."],
  "notiz":"Merksätze vorlesen lassen, ins Heft."},
 ende(1,"+ Was ist die EU?  + 27 Staaten","Grenzenlos: Binnenmarkt und Schengen-Raum","Ausblick: Nächste Stunde fahren wir mit Familie Müller aus Schleiz in den Urlaub, ganz ohne Grenzkontrolle."),
])
# ---------------- Stunde 2
S['geo10-eu-2-binnenmarkt-schengen']=("EU 2: Grenzenlos – Binnenmarkt und Schengen-Raum",[
 {"typ":"titel","bild":"img/eu_schengen.svg","dim":0.55,"kicker":"Neue Überschrift","heft":True,"titel":"Grenzenlos in Europa","unter":"Stunde 2: Binnenmarkt und Schengen-Raum",
  "notiz":"Überschrift ins Heft: „Grenzenlos in Europa: Binnenmarkt und Schengen-Raum“. Kurze Wiederholung: Warum wurde die EU gegründet? Wie viele Staaten?"},
 {"typ":"text","kicker":"Einstieg","bild":"img/eu_stumm_eu.svg","dim":0.8,"titel":"Familie Müller fährt nach Kroatien","punkte":[
   "Von Schleiz geht es über Bayern, Österreich und Slowenien bis ans Meer.",
   "An keiner Grenze muss das Auto anhalten.",
   "Unterwegs bezahlen sie überall mit Euro.",
   "Tochter Lea telefoniert mit dem Handy so günstig wie zu Hause.",
   "Im Kofferraum: Wein aus Österreich, ohne Zoll."],"nacheinander":True,
  "fuss":"Die Großeltern erzählen: „Früher standen wir an jeder Grenze im Stau!“",
  "notiz":"Geschichte vorlesen, Punkte nacheinander. Frage: Was davon wäre ohne EU anders? Danach Abstimmung."},
 {"typ":"abst","kicker":"Einstieg","frage":"Was braucht Familie Müller an der Grenze zu Österreich?","optionen":["Reisepass und Visum","Nichts, es gibt meist keine Kontrolle (Ausweis aber dabeihaben)","Eine Zollerklärung für das Gepäck"],"richtig":1,
  "notiz":"Auflösung: Im Schengen-Raum gibt es meist keine Kontrolle. Den Personalausweis muss man trotzdem dabeihaben, weil es Stichproben gibt. Deutschland kontrolliert seit 2024 zeitweise wieder an seinen Grenzen, das ist aber eine Ausnahme."},
 {"typ":"mindmap","kicker":"Tafelbild","heft":True,"titel":"Die vier Freiheiten im Binnenmarkt","mitte":"EU-Binnenmarkt","aeste":[
   ["Personen","wohnen, arbeiten und studieren in jedem EU-Land","pink"],
   ["Waren","ohne Zoll und Grenzkontrolle von Land zu Land","ora"],
   ["Dienstleistungen","Firmen arbeiten auch in anderen EU-Ländern","teal"],
   ["Kapital","Geld überweisen und anlegen in der ganzen EU","yel"]],
  "notiz":"Tafelbild ins Heft, Ast für Ast. Zu jedem Ast ein Beispiel aus dem Alltag erfragen: Personen = polnische Pflegekraft im Altenheim in Schleiz; Waren = Paprika aus Spanien im Supermarkt; Dienstleistungen = tschechische Baufirma baut in Bayern; Kapital = Oma überweist Geld nach Italien ohne Gebühren."},
 {"typ":"zuord","kicker":"Arbeitsphase","frage":"Welche Freiheit steckt dahinter?","kategorien":[["Personen","wohnen, arbeiten","pink"],["Waren","Dinge kaufen","ora"],["Dienstleistungen","Arbeit von Firmen","teal"],["Kapital","Geld","yel"]],
  "karten":[["Max macht ein Praktikum in Österreich",0],["Eine Ärztin aus Rumänien arbeitet in Gera",0],["Der Supermarkt verkauft Tomaten aus Spanien",1],["Ein Thüringer Betrieb liefert Fenster nach Frankreich",1],["Eine polnische Spedition fährt Pakete in Deutschland aus",2],["Ein Handwerker aus Tschechien repariert ein Dach in Plauen",2],["Ein Rentner überweist Geld auf sein Konto in Spanien",3],["Eine deutsche Firma kauft Anteile an einer Fabrik in Polen",3]],
  "notiz":"Partner sortieren auf einem Gerät. Auflösung zeigt Prozent richtig je Karte. Schwierige Karten besprechen: Spedition und Handwerker = Dienstleistung, weil sie eine Arbeit erledigen und keine Ware verkaufen."},
 {"typ":"text","kicker":"Definition","heft":True,"bild":ST,"dim":0.85,"titel":"Binnenmarkt",
  "kasten":"Der EU-Binnenmarkt ist ein gemeinsamer Markt ohne Zölle und Grenzen. Menschen, Waren, Dienstleistungen und Geld können sich frei zwischen den EU-Staaten bewegen.",
  "notiz":"Definition ins Heft. Merkhilfe: „Binnen“ heißt „innen“, also ein Markt innerhalb der EU-Grenzen."},
 {"typ":"bild","kicker":"Karte","bild":"img/eu_schengen.svg","fit":"contain","titel":"Der Schengen-Raum",
  "notiz":"Karte auswerten: Was fällt auf? Norwegen, die Schweiz, Island und Liechtenstein sind dabei, obwohl sie nicht in der EU sind. Irland und Zypern sind in der EU, aber nicht im Schengen-Raum (Irland hat eine gemeinsame Reisezone mit Großbritannien, Zypern ist geteilt). Seit 2025 sind auch Bulgarien und Rumänien voll dabei. Island liegt oben links. Der Name kommt vom Dorf Schengen in Luxemburg, wo der Vertrag 1985 unterschrieben wurde."},
 {"typ":"text","kicker":"Definition","heft":True,"bild":"img/eu_schengen.svg","dim":0.85,"titel":"Schengen-Raum",
  "kasten":"Im Schengen-Raum gibt es an den Grenzen normalerweise keine Personenkontrollen. Dazu gehören 29 Staaten: 25 EU-Staaten sowie Norwegen, Island, die Schweiz und Liechtenstein.",
  "notiz":"Definition ins Heft. Wichtig: Dafür werden die Außengrenzen (z. B. Griechenland, Polen, Spanien) besonders kontrolliert."},
 {"typ":"vergleich","kicker":"Zusammenhang","heft":True,"bild":"img/eu_schengen.svg","dim":0.75,"titel":"Offene Grenzen: gut oder schlecht?","spalten":[
   ["Vorteile",["Reisen ohne Warten","Pendler kommen schnell zur Arbeit","Waren kommen schneller und billiger an"],"teal"],
   ["Probleme",["Auch Kriminelle kommen leichter über die Grenze","Außengrenzen müssen streng kontrolliert werden","manche Länder kontrollieren zeitweise wieder"],"pink"]],
  "kasten":"Partnerarbeit: Findet zuerst selbst je einen Punkt, dann vergleichen.",
  "notiz":"Erst 2 Minuten Partnerarbeit, dann aufdecken und ins Heft. Lebensweltbezug: Wer war schon in Tschechien oder Österreich? Musstet ihr anhalten?"},
 {"typ":"merke","kicker":"Merke","bild":ST,"heft":True,"farbe":"ora","punkte":[
   "Im Binnenmarkt gibt es keine Zölle: Waren, Menschen, Dienstleistungen und Geld bewegen sich frei.",
   "Im Schengen-Raum gibt es meist keine Grenzkontrollen.",
   "Deshalb ist Handel in der EU schnell und billig, und die Wirtschaft wächst."],
  "notiz":"Merksätze ins Heft."},
 ende(2,"+ Binnenmarkt  + Schengen-Raum","Der Euro und die EU in meinem Alltag","Ausblick: Nächste Stunde geht es um das Geld in der Tasche, den Euro, und darum, wo die EU in eurem Alltag steckt."),
])
# ---------------- Stunde 3
S['geo10-eu-3-euro-alltag']=("EU 3: Der Euro und die EU in meinem Alltag",[
 {"typ":"titel","bild":"img/eu_euro.svg","dim":0.55,"kicker":"Neue Überschrift","heft":True,"titel":"Der Euro und die EU in meinem Alltag","unter":"Stunde 3: Eurozone",
  "notiz":"Überschrift ins Heft. Wiederholung auf Zuruf: Was ist der Binnenmarkt? Was ist der Schengen-Raum?"},
 {"typ":"abst","kicker":"Einstieg","frage":"Mit welchem Geld bezahlst du im Urlaub in Polen?","optionen":["Euro","Złoty","Krone","Forint"],"richtig":1,
  "notiz":"Auflösung: Polen ist in der EU, hat aber eigenes Geld, den Złoty. Forint = Ungarn, Krone = Tschechien, Dänemark, Schweden. Überleitung: Nicht alle EU-Länder haben den Euro."},
 {"typ":"bild","kicker":"Karte","bild":"img/eu_euro.svg","fit":"contain","titel":"Wer bezahlt mit Euro?",
  "notiz":"Karte auswerten: 21 Staaten haben den Euro, 6 EU-Staaten haben eigenes Geld (Dänemark, Schweden, Polen, Tschechien, Ungarn, Rumänien). Neuestes Euro-Land: Bulgarien seit 1. Januar 2026. Dänemark will den Euro nicht, die anderen erfüllen die Bedingungen noch nicht oder wollen noch nicht. Auch einige Nicht-EU-Länder zahlen mit Euro, z. B. Montenegro und Kosovo."},
 {"typ":"text","kicker":"Definition","heft":True,"bild":"img/eu_euro.svg","dim":0.85,"titel":"Eurozone",
  "kasten":"Die Eurozone sind die EU-Staaten, die den Euro als gemeinsame Währung haben. Seit 2026 sind es 21 Staaten.",
  "chips":["1999: Euro als Buchgeld","2002: Euro-Scheine und Münzen","2026: Bulgarien ist Nr. 21"],
  "notiz":"Definition und Zeitleiste ins Heft. Vor 2002 hatte Deutschland die D-Mark. Fragt mal eure Eltern, ob sie noch D-Mark kennen."},
 {"typ":"vergleich","kicker":"Tafelbild","heft":True,"bild":"img/eu_euro.svg","dim":0.75,"titel":"Eine Währung für viele Länder","spalten":[
   ["Vorteile",["kein Geldwechseln im Urlaub","Preise lassen sich leicht vergleichen","Handel zwischen Firmen wird einfacher"],"teal"],
   ["Nachteile",["ein Land kann den Zins nicht mehr selbst festlegen","hat ein Land Schulden, trifft es alle (Griechenland 2010)","Umstellung war teuer"],"pink"]],
  "notiz":"Erst Vorteile von den Schülern sammeln (fällt leicht), dann Nachteile erklären. Griechenland-Krise 2010: Griechenland hatte zu viele Schulden, die anderen Euro-Länder mussten mit Krediten helfen."},
 {"typ":"text","kicker":"Wo steckt die EU in deinem Alltag?","bild":ST,"dim":0.82,"titel":"Das hat die EU bestimmt","chips":["Handy im EU-Ausland ohne Extrakosten (seit 2017)","ein Ladekabel für alle: USB-C (seit 2024)","Deckel bleibt an der Flasche (seit 2024)","Erasmus+: Austausch für Schüler und Azubis"],
  "punkte":["Reisen in der EU mit dem Personalausweis","Allergene müssen auf Lebensmitteln stehen"],
  "notiz":"Schüler sollen erst raten, was davon von der EU kommt. Roaming-Verordnung seit Juni 2017. USB-C-Pflicht für neue Handys seit 28.12.2024. Angebundene Deckel (tethered caps) seit 3.7.2024, Grund: weniger Plastikmüll in der Natur. Partnerfrage: Was davon findet ihr gut, was nervt euch?"},
 {"typ":"waage","kicker":"Arbeitsphase","frage":"Ist die EU gut für mich?","links":["Dafür","spricht für die EU"],"rechts":["Dagegen","spricht gegen die EU"],
  "args":["kostenlos telefonieren im EU-Ausland","Reisen ohne Grenzkontrolle","ein Ladekabel für alle Handys","sehr viele Regeln und Vorschriften","Deutschland zahlt mehr ein, als es zurückbekommt","Deckel an der Flasche nervt","in einem anderen EU-Land arbeiten oder studieren","seit über 75 Jahren Frieden zwischen den Mitgliedern"],
  "notiz":"Jeder Schüler entscheidet pro Begriff: dafür oder dagegen, und wie wichtig (1–3). Weiter-Klick: Begriffe wandern auf die Seite der Mehrheit, die Waage kippt. Danach kurz diskutieren: Wo seid ihr euch nicht einig?"},
 {"typ":"text","kicker":"Heftauftrag","heft":True,"bild":ST,"dim":0.85,"titel":"Mein Urteil","kasten":"Schreibe zwei Sätze ins Heft: „Die EU ist für mich gut / nicht so gut, weil …“",
  "punkte":["Nutze mindestens zwei Beispiele aus der Stunde.","Partnerarbeit: Lest euch eure Sätze gegenseitig vor."],
  "notiz":"Das ist die Beurteilung, die der Lehrplan verlangt (Einfluss der EU auf die Lebenswelt beurteilen). 3 Minuten schreiben, 2–3 Schüler lesen vor."},
 {"typ":"merke","kicker":"Merke","bild":ST,"heft":True,"farbe":"yel","punkte":[
   "21 der 27 EU-Staaten bezahlen mit dem Euro, das ist die Eurozone.",
   "Eine gemeinsame Währung macht Reisen und Handel einfacher.",
   "Die EU bestimmt viele Regeln in unserem Alltag mit, z. B. Handykosten und Ladekabel."],
  "notiz":"Merksätze ins Heft."},
 ende(3,"+ Eurozone  + EU im Alltag","Just in Time: Ein Auto aus ganz Europa","Ausblick: Nächste Stunde besuchen wir das Opel-Werk in Eisenach und sehen, warum ein Auto aus ganz Europa kommt."),
])
# ---------------- Stunde 4
S['geo10-eu-4-just-in-time']=("EU 4: Just in Time – ein Auto aus ganz Europa",[
 {"typ":"titel","bild":"img/eu_lieferwege.svg","dim":0.55,"kicker":"Neue Überschrift","heft":True,"titel":"Just in Time: Ein Auto aus ganz Europa","unter":"Stunde 4: Verflechtung im Binnenmarkt",
  "notiz":"Überschrift ins Heft. Wiederholung: Die vier Freiheiten des Binnenmarkts."},
 {"typ":"abst","kicker":"Einstieg","frage":"Aus wie vielen Einzelteilen besteht ein Auto ungefähr?","optionen":["ca. 500","ca. 3.000","ca. 10.000"],"richtig":2,
  "notiz":"Auflösung: Ein Auto hat rund 10.000 Einzelteile (je nach Zählweise mehr). Die meisten baut der Autohersteller nicht selbst, sondern Zulieferfirmen."},
 {"typ":"text","kicker":"Beispiel aus Thüringen","bild":"img/eu_lieferwege.svg","dim":0.82,"titel":"Das Opel-Werk in Eisenach","punkte":[
   "In Eisenach werden seit über 125 Jahren Autos gebaut, zu DDR-Zeiten der Wartburg.",
   "Heute gehört das Werk zu Opel (Konzern Stellantis).",
   "Hier wird der Opel Grandland gebaut, auch als Elektroauto.",
   "Viele Teile kommen von Zulieferern aus Deutschland und ganz Europa."],"nacheinander":True,
  "notiz":"Eisenach: Fahrzeugfabrik seit 1896, Wartburg bis 1991, Opel-Werk seit 1992. Seit 2024 wird der neue Grandland gebaut. Fragen: Wer kennt jemanden, der bei einem Autozulieferer arbeitet? In Thüringen gibt es sehr viele Zulieferer."},
 {"typ":"bild","kicker":"Karte","bild":"img/eu_lieferwege.svg","fit":"contain","titel":"Teile aus ganz Europa (Beispiel)",
  "notiz":"Die Karte ist ein vereinfachtes Beispiel, die genauen Lieferanten sind Firmengeheimnis. Typisch: Sitze, Elektronik, Reifen, Scheiben, Kabelbäume aus Osteuropa (dort sind Löhne niedriger), Getriebe und Motorteile aus Frankreich, Spanien, Italien. Frage: Warum kommen viele Teile aus Polen, Tschechien, Ungarn? (Nah, gute Autobahnen, niedrigere Löhne, kein Zoll)."},
 {"typ":"text","kicker":"So läuft es im Werk","bild":"img/eu_lieferwege.svg","dim":0.82,"titel":"Die Sitze kommen genau rechtzeitig","punkte":[
   "Das Werk hat fast kein Lager.",
   "Ein Computer bestellt die Sitze, sobald ein Auto aufs Band kommt.",
   "Der LKW bringt sie wenige Stunden später, schon in der richtigen Reihenfolge und Farbe.",
   "Die Sitze gehen direkt vom LKW ans Band."],"nacheinander":True,
  "fuss":"Die Straße ist das Lager.",
  "notiz":"Konkret machen: Wie beim Pizza-Lieferdienst, die Pizza kommt genau dann, wenn man Hunger hat, man lagert keine Pizzen im Kühlschrank. Frage: Warum macht das Werk das? (Lager kostet Platz, Geld und Personal)."},
 {"typ":"text","kicker":"Definition","heft":True,"bild":ST,"dim":0.85,"titel":"Just in Time (genau rechtzeitig)",
  "kasten":"Bei Just in Time liefern die Zulieferer ihre Teile genau dann, wenn sie am Band gebraucht werden. Das Werk braucht kaum ein Lager und spart Kosten.",
  "notiz":"Definition ins Heft."},
 {"typ":"abst","kicker":"Arbeitsphase","frage":"Der LKW mit den Sitzen steht 5 Stunden im Stau an einer Grenzkontrolle. Was passiert im Werk?","optionen":["Nichts, das Werk nimmt Sitze aus dem Lager","Das Band steht still, kein Auto wird fertig","Die Autos werden ohne Sitze verkauft"],"richtig":1,
  "notiz":"Auflösung: Ohne Lager steht das Band still, Hunderte Arbeiter können nicht weiterarbeiten. Echte Beispiele: Frühjahr 2020 (Corona) wurden Grenzen geschlossen, viele Autowerke in Deutschland standen still. 2021 fehlten Computerchips aus Asien, auch Eisenach musste die Produktion unterbrechen."},
 {"typ":"vergleich","kicker":"Tafelbild","heft":True,"bild":"img/eu_lieferwege.svg","dim":0.75,"titel":"Just in Time","spalten":[
   ["Vorteile",["kaum Lager nötig, das spart Geld","Teile sind immer frisch und passend","Firma kann schnell auf Bestellungen reagieren"],"teal"],
   ["Nachteile",["Stau, Streik oder Grenzkontrolle legen das Band lahm","viel LKW-Verkehr, Abgase und volle Autobahnen","Werk ist von vielen Zulieferern abhängig"],"pink"]],
  "notiz":"Partnerarbeit 2 Minuten: Findet je einen Vorteil und einen Nachteil. Dann vergleichen und ins Heft."},
 {"typ":"text","kicker":"Zusammenhang","heft":True,"bild":"img/eu_lieferwege.svg","dim":0.85,"titel":"Warum klappt Just in Time in der EU?","chips":["Binnenmarkt: kein Zoll","Schengen: kein Warten an der Grenze","gute Autobahnen","Just in Time klappt"],
  "fuss":"Ohne Binnenmarkt und Schengen-Raum gäbe es diese Verflechtung nicht.",
  "notiz":"Als Pfeilkette ins Heft: Binnenmarkt → Schengen → Autobahnen → Just in Time. Rückbezug auf Stunde 2."},
 {"typ":"merke","kicker":"Merke","bild":ST,"heft":True,"farbe":"pink","punkte":[
   "Autos werden aus Teilen aus ganz Europa gebaut, die Wirtschaft der EU-Länder ist eng verflochten.",
   "Bei Just in Time kommen die Teile genau dann, wenn sie gebraucht werden.",
   "Das geht nur, weil es im Binnenmarkt keine Zölle und kaum Grenzkontrollen gibt."],
  "notiz":"Merksätze ins Heft."},
 ende(4,"+ Opel Eisenach  + Just in Time","Arm und reich in Europa","Ausblick: Warum kommen so viele Teile aus Osteuropa? Nächste Stunde: Arm und reich in Europa."),
])
# ---------------- Stunde 5
S['geo10-eu-5-disparitaeten']=("EU 5: Arm und reich in Europa – räumliche Disparitäten",[
 {"typ":"titel","bild":"img/eu_reich_arm.svg","dim":0.55,"kicker":"Neue Überschrift","heft":True,"titel":"Arm und reich in Europa","unter":"Stunde 5: Räumliche Disparitäten",
  "notiz":"Überschrift ins Heft. Wiederholung: Was bedeutet Just in Time? Warum kommen viele Autoteile aus Osteuropa? (niedrigere Löhne) Das ist die Brücke zu heute."},
 {"typ":"abst","kicker":"Einstieg · Schätzfrage","frage":"Ein Mensch in Luxemburg erwirtschaftet im Schnitt wie viel mehr als ein Mensch in Bulgarien?","optionen":["gleich viel","doppelt so viel","dreieinhalbmal so viel","zehnmal so viel"],"richtig":2,
  "notiz":"Auflösung: Wirtschaftskraft je Einwohner (BIP in Kaufkraft, EU = 100, Eurostat 2025): Luxemburg 239, Bulgarien und Griechenland 68. Das ist etwa das Dreieinhalbfache. Deutschland: 115."},
 {"typ":"bild","kicker":"Karte","bild":"img/eu_reich_arm.svg","fit":"contain","titel":"Wirtschaftskraft in der EU",
  "notiz":"Legende erklären: EU-Durchschnitt = 100. Grün = über dem Durchschnitt, Gelb/Orange/Rot = darunter. Nächste Folie: Partnerauftrag."},
 {"typ":"text","kicker":"Partnerarbeit · 4 Minuten","bild":"img/eu_reich_arm.svg","dim":0.85,"titel":"Wertet die Karte aus","punkte":[
   "1. Nennt drei sehr reiche Länder.",
   "2. Nennt drei ärmere Länder.",
   "3. Beschreibt: Wo liegen die reichen, wo die ärmeren Länder?"],
  "notiz":"Mündlich zu zweit, dann auf Zuruf. Lösung nächste Folie. Hinweis: Irland ist ein Sonderfall (sehr reich, weil große US-Firmen wie Apple und Google dort ihren Sitz haben)."},
 {"typ":"vergleich","kicker":"Lösung","heft":True,"bild":"img/eu_reich_arm.svg","dim":0.78,"titel":"Reiche Mitte, ärmerer Rand","spalten":[
   ["Reichere Länder",["z. B. Luxemburg, Niederlande, Dänemark, Deutschland","liegen eher im Nordwesten und in der Mitte"],"teal"],
   ["Ärmere Länder",["z. B. Bulgarien, Griechenland, Lettland, Ungarn","liegen eher im Süden und Osten, am Rand der EU"],"pink"]],
  "kasten":"Fachleute sagen: Zentrum und Peripherie (Rand).",
  "notiz":"Ins Heft. Peripherie = Rand. Merkhilfe: Je weiter vom Zentrum, desto ärmer (mit Ausnahmen wie Irland und Finnland)."},
 {"typ":"text","kicker":"Definition","heft":True,"bild":ST,"dim":0.85,"titel":"Räumliche Disparitäten",
  "kasten":"Räumliche Disparitäten sind große Unterschiede zwischen Räumen, z. B. beim Einkommen, bei Arbeitsplätzen oder bei Straßen und Schulen.",
  "notiz":"Definition ins Heft. Disparität = Ungleichheit."},
 {"typ":"text","kicker":"Warum gibt es die Unterschiede?","bild":ST,"dim":0.82,"titel":"Stell dir vor, du gründest eine Firma","punkte":[
   "Wo baust du deine Fabrik? Da, wo viele Kunden in der Nähe sind.",
   "Da, wo es Autobahnen, Bahn und einen Hafen gibt.",
   "Da, wo es gut ausgebildete Fachkräfte und Unis gibt.",
   "Osteuropa musste nach 1990 neu anfangen: Bis dahin gab es dort Planwirtschaft (Ostblock).",
   "Wo Firmen sind, gibt es Arbeit und Geld. Dorthin ziehen die Menschen."],"nacheinander":True,
  "notiz":"Ganz konkret halten. Erst fragen: Wo würdet ihr eure Fabrik bauen, in Schleiz oder bei Frankfurt? Warum? Ursachen: Lage, Verkehr, Fachkräfte, Geschichte. Zusammenhang Push/Pull: Junge Leute ziehen von armen in reiche Regionen, dadurch wird der Unterschied noch größer."},
 {"typ":"zuord","kicker":"Arbeitsphase","frage":"Macht das eine Region eher reich oder eher arm?","kategorien":[["Eher reich","Region wächst","teal"],["Eher arm","Region schrumpft","pink"]],
  "karten":[["Autobahn und ICE-Bahnhof in der Nähe",0],["Große Universität in der Stadt",0],["Viele Firmen und Fachkräfte",0],["Lage in der Mitte Europas",0],["Junge Leute ziehen weg",1],["Lage weit am Rand, schlechte Straßen",1],["Nur Landwirtschaft, kaum Industrie",1],["Die einzige große Fabrik schließt",1]],
  "notiz":"Partner sortieren auf einem Gerät. Auflösung besprechen. Überleitung: Wenn eine Region ärmer wird, ziehen junge Leute weg, dann ziehen auch Firmen weg: ein Teufelskreis."},
 {"typ":"text","kicker":"Und bei uns?","bild":ST,"dim":0.82,"titel":"Disparitäten in Deutschland","punkte":[
   "Auch in Deutschland gibt es Unterschiede: Ost und West, Stadt und Land.",
   "Im Osten verdienen Menschen im Schnitt noch immer weniger als im Westen.",
   "Viele junge Leute aus dem Saale-Orla-Kreis ziehen nach Jena, Leipzig oder München.",
   "Städte wie Jena wachsen, viele Dörfer schrumpfen."],"nacheinander":True,
  "notiz":"Lebensweltbezug, kurz im Gespräch. Bezug zur Push-Pull-Stunde (Ravi in Mumbai, und bei uns in Schleiz)."},
 {"typ":"merke","kicker":"Merke","bild":ST,"heft":True,"farbe":"pink","punkte":[
   "In der EU gibt es große Unterschiede zwischen reichen und ärmeren Regionen (räumliche Disparitäten).",
   "Reiche Regionen liegen eher in der Mitte und im Nordwesten, ärmere eher im Süden und Osten.",
   "Wo es Verkehrswege, Firmen und Fachkräfte gibt, entstehen Arbeit und Wohlstand."],
  "notiz":"Merksätze ins Heft."},
 ende(5,"+ Arm und reich in Europa  + Disparitäten","Die EU hilft: Regionalförderung","Ausblick: Was tut die EU gegen die Unterschiede? Nächste Stunde: EU-Förderung."),
])
# ---------------- Stunde 6
S['geo10-eu-6-foerderung']=("EU 6: Die EU hilft – Regionalförderung",[
 {"typ":"titel","bild":"img/eu_reich_arm.svg","dim":0.6,"kicker":"Neue Überschrift","heft":True,"titel":"Die EU hilft: Regionalförderung","unter":"Stunde 6: Förderung schwächerer Regionen",
  "notiz":"Überschrift ins Heft. Wiederholung: Was sind räumliche Disparitäten? Wo liegen die ärmeren Regionen der EU?"},
 {"typ":"abst","kicker":"Einstieg","frage":"Woher hat die EU ihr Geld?","optionen":["Sie druckt es selbst","Die Mitgliedstaaten zahlen ein","Von Spenden","Von Banken"],"richtig":1,
  "notiz":"Auflösung: Den größten Teil zahlen die Mitgliedstaaten, reiche Länder mehr als arme, dazu kommen Zölle an den Außengrenzen. Deutschland zahlt am meisten ein. Gedruckt wird der Euro von den Zentralbanken, das ist aber kein Geld für den EU-Haushalt."},
 {"typ":"kreislauf","kicker":"So funktioniert es","heft":True,"bild":ST,"dim":0.85,"mitte":"EU-Haushalt","schritte":[
   ["Alle Staaten zahlen ein, reiche mehr","teal"],["Die EU gibt Geld an schwächere Regionen","yel"],["Dort entstehen Straßen, Schulen, Firmen","ora"],["Die Region holt auf und zahlt später selbst mehr ein","pink"]],
  "nacheinander":True,"fuss":"Ziel: Die Unterschiede zwischen den Regionen sollen kleiner werden.",
  "notiz":"Kreislauf Schritt für Schritt aufdecken und ins Heft zeichnen. Rund ein Drittel des EU-Haushalts geht in die Regionalförderung (Kohäsionspolitik)."},
 {"typ":"text","kicker":"Die Fördertöpfe","heft":True,"bild":ST,"dim":0.85,"titel":"Drei wichtige EU-Töpfe","chips":["EFRE: Straßen, Internet, Firmen","ESF+: Ausbildung und Arbeit","JTF: Hilfe für Kohleregionen"],
  "punkte":["EFRE = Europäischer Fonds für regionale Entwicklung","ESF+ = Europäischer Sozialfonds","JTF = Fonds für einen gerechten Übergang (Kohleausstieg)"],
  "notiz":"Abkürzungen nur ins Heft, nicht auswendig lernen lassen. Wichtig ist, was man damit macht. Thüringen bekommt Geld aus allen drei Töpfen (JTF z. B. für das Altenburger Land wegen Kohle), Sachsen-Anhalt, Sachsen und Brandenburg vor allem für die Kohleregionen."},
 {"typ":"text","kicker":"Gibt es das auch bei uns?","bild":ST,"dim":0.82,"titel":"EU-Geld in Thüringen","punkte":[
   "Schnelles Internet im Gewerbegebiet",
   "Neue Maschinen für kleine Firmen",
   "Radwege und Hochwasserschutz",
   "Berufsorientierung und Praktika an Schulen",
   "Kurse für Menschen, die Arbeit suchen"],"nacheinander":True,
  "fuss":"Achtet mal auf Schilder: „Gefördert durch die Europäische Union“.",
  "notiz":"Hausaufgabe/Auftrag bis nächste Woche: Wer findet in Schleiz oder im Heimatort ein EU-Schild? Foto machen. Viele Thüringer Schulen hatten ESF-Projekte zur Berufsorientierung."},
 {"typ":"zuord","kicker":"Arbeitsphase","frage":"Aus welchem Topf kommt das Geld?","kategorien":[["EFRE","Straßen, Internet, Firmen","teal"],["ESF+","Ausbildung, Arbeit","yel"],["JTF","Kohleregionen","pink"]],
  "karten":[["Glasfaser für ein Gewerbegebiet",0],["Neue Maschinen für eine Tischlerei",0],["Ein neuer Radweg",0],["Ein Bewerbungstraining für Jugendliche",1],["Ein Sprachkurs für Arbeitssuchende",1],["Umschulung für einen Kohle-Kumpel",2],["Neue Firma statt Kraftwerk in der Lausitz",2]],
  "notiz":"Partner sortieren. Auflösung besprechen. Die Umschulung könnte auch ESF+ sein, in einer Kohleregion zahlt das oft der JTF."},
 {"typ":"text","kicker":"Definition","heft":True,"bild":ST,"dim":0.85,"titel":"EU-Regionalförderung",
  "kasten":"Die EU gibt Geld an Regionen, die wirtschaftlich schwächer sind. So sollen die Unterschiede (Disparitäten) zwischen den Regionen kleiner werden.",
  "notiz":"Definition ins Heft."},
 {"typ":"vergleich","kicker":"Klappt das?","bild":"img/eu_reich_arm.svg","dim":0.78,"titel":"Beispiel Polen","spalten":[
   ["2004 (EU-Beitritt)",["Wirtschaftskraft: etwa halb so viel wie der EU-Durchschnitt","schlechte Straßen, alte Fabriken"],"pink"],
   ["Heute",["Wirtschaftskraft: über 80 % des EU-Durchschnitts","neue Autobahnen, viele Firmen, auch Zulieferer für Eisenach"],"teal"]],
  "kasten":"Polen hat stark aufgeholt, auch mit viel Geld von der EU.",
  "notiz":"Polen bekam von allen EU-Staaten das meiste Fördergeld. BIP je Einwohner in Kaufkraft: 2004 etwa 50 %, 2025 81 % des EU-Durchschnitts (Eurostat). Rückbezug auf Stunde 4 (Zulieferer) und 5 (Karte). Gegenstimme: Kritiker sagen, das Geld wird manchmal verschwendet oder es kommt nicht bei den Menschen an."},
 {"typ":"merke","kicker":"Merke","bild":ST,"heft":True,"farbe":"teal","punkte":[
   "Alle EU-Staaten zahlen in den EU-Haushalt ein, reiche Länder mehr.",
   "Mit dem Geld fördert die EU schwächere Regionen: Straßen, Internet, Firmen, Ausbildung.",
   "So sollen die Unterschiede zwischen armen und reichen Regionen kleiner werden."],
  "notiz":"Merksätze ins Heft."},
 ende(6,"+ EU-Haushalt  + Regionalförderung","Strukturwandel: Die Lausitz nach der Kohle","Ausblick: Was passiert mit einer Region, wenn die Kohle wegfällt? Nächste Stunde: die Lausitz."),
])
# ---------------- Stunde 7
S['geo10-eu-7-strukturwandel-lausitz']=("EU 7: Strukturwandel – die Lausitz nach der Kohle",[
 {"typ":"titel","bild":ST,"dim":0.5,"kicker":"Neue Überschrift","heft":True,"titel":"Strukturwandel: Die Lausitz nach der Kohle","unter":"Stunde 7: Eine Region in Deutschland verändert sich",
  "notiz":"Überschrift ins Heft. Wiederholung: Was ist der JTF? (Hilfe für Kohleregionen)."},
 {"typ":"tipp","kicker":"Einstieg","frage":"Wo liegt Cottbus, die größte Stadt der Lausitz?","bild":"img/eu_stumm.svg","ratio":POS['ratio'],"ziel":POS['cottbus'],"radius":4,"name":"Cottbus (Lausitz)","info":"Die Lausitz liegt im Osten Deutschlands in Brandenburg und Sachsen, an der Grenze zu Polen. Von Schleiz sind es etwa 3 Stunden mit dem Auto.",
  "notiz":"Schüler tippen auf der Karte. Hilfe: an der Grenze zu Polen, südöstlich von Berlin. Danach im Atlas die Lausitz suchen (Deutschland, Bodenschätze/Wirtschaft)."},
 {"typ":"text","kicker":"Die Lausitz früher","bild":ST,"dim":0.82,"titel":"Das Land der Braunkohle","punkte":[
   "Riesige Tagebaue: Bagger holen Braunkohle aus der Erde.",
   "Große Kraftwerke machen daraus Strom, z. B. Jänschwalde und Schwarze Pumpe.",
   "1989 arbeiteten rund 80.000 Menschen in der Kohle.",
   "Nach 1990 schlossen viele Tagebaue, Zehntausende verloren ihre Arbeit.",
   "Viele junge Leute zogen weg, ganze Dörfer wurden für die Kohle abgebaggert."],"nacheinander":True,
  "notiz":"Heute arbeiten noch weniger als 10.000 Menschen direkt in der Lausitzer Braunkohle (LEAG und Kraftwerke). Ganz konkret: Stellt euch vor, in Schleiz würde der größte Arbeitgeber schließen. Was passiert mit den Familien, den Geschäften, der Schule?"},
 {"typ":"text","kicker":"Definition","heft":True,"bild":ST,"dim":0.85,"titel":"Strukturwandel",
  "kasten":"Strukturwandel bedeutet: Die Wirtschaft einer Region verändert sich grundlegend. Alte Branchen (z. B. Kohle) verschwinden, neue entstehen (z. B. neue Industrie, Forschung, Tourismus).",
  "notiz":"Definition ins Heft. Bezug zur Industrialisierung: Auch damals gab es einen Strukturwandel, vom Dorf in die Fabrik."},
 {"typ":"text","kicker":"Jetzt kommt der Kohleausstieg","bild":ST,"dim":0.82,"titel":"Schluss mit Kohle bis 2038","punkte":[
   "Kohlekraftwerke stoßen viel CO₂ aus, das schadet dem Klima.",
   "Deutschland hat 2020 beschlossen: Spätestens 2038 geht das letzte Kohlekraftwerk vom Netz.",
   "Dann fallen in der Lausitz die letzten Kohle-Arbeitsplätze weg."],"nacheinander":True,
  "fuss":"Was soll aus der Region werden?",
  "notiz":"Frage an die Klasse (Zuruf): Was braucht die Lausitz jetzt? Ideen sammeln, dann nächste Folie."},
 {"typ":"text","kicker":"Das Neue","bild":ST,"dim":0.82,"titel":"Was in der Lausitz entsteht","chips":["ICE-Werk der Bahn in Cottbus: 1.200 Arbeitsplätze","Medizin-Universität in Cottbus (seit 2024)","Industriepark Schwarze Pumpe: über 100 Firmen","Lausitzer Seenland: Urlaub in alten Tagebauen"],
  "punkte":["Dazu: Batteriefabrik in Kamenz, Forschungszentren in Görlitz"],
  "notiz":"Die alten Tagebaue werden geflutet, so entsteht das größte künstliche Seengebiet Europas (Tourismus). Das ICE-Instandhaltungswerk der Deutschen Bahn in Cottbus ist ein Vorzeigeprojekt. Medizinische Universität Lausitz – Carl Thiem seit 2024."},
 {"typ":"mindmap","kicker":"Tafelbild · Wer macht mit?","heft":True,"titel":"Akteure im Strukturwandel","mitte":"Strukturwandel Lausitz","aeste":[
   ["EU","gibt Geld aus dem JTF-Topf","yel"],
   ["Bund","bis zu 17 Mrd. Euro für die Lausitz, z. B. ICE-Werk","teal"],
   ["Länder Brandenburg und Sachsen","planen, gründen Hochschulen","ora"],
   ["Firmen und Menschen","Firmen siedeln sich an, Menschen schulen um, bleiben oder ziehen weg","pink"]],
  "notiz":"Lehrplan: Wirtschaftsentwicklung als Zusammenspiel verschiedener Akteure. Ins Heft. Akteur = jemand, der handelt und entscheidet. Der Bund gibt den Kohleregionen bis 2038 insgesamt bis zu 40 Mrd. Euro, rund 17 Mrd. für die Lausitz."},
 {"typ":"zuord","kicker":"Arbeitsphase","frage":"Wer entscheidet das?","kategorien":[["Politik","EU, Bund, Land","teal"],["Firmen","Unternehmen","ora"],["Menschen vor Ort","Bürger","pink"]],
  "karten":[["Der Bundestag beschließt den Kohleausstieg",0],["Die EU gibt Geld aus dem JTF",0],["Brandenburg gründet eine Medizin-Uni",0],["Die Bahn baut ein ICE-Werk in Cottbus",1],["Ein Batteriehersteller baut eine Fabrik",1],["Ein Kumpel macht eine Umschulung zum Elektriker",2],["Eine junge Familie bleibt und baut ein Haus",2],["Ein Paar eröffnet eine Pension am See",2]],
  "notiz":"Partner sortieren. Auflösung. Die Pension: Menschen vor Ort, auch wenn es eine kleine Firma ist. Zusammenhang betonen: Nur wenn alle mitmachen, klappt der Strukturwandel."},
 {"typ":"text","kicker":"Und in Thüringen?","bild":ST,"dim":0.82,"titel":"Strukturwandel in Jena","punkte":[
   "Zu DDR-Zeiten arbeiteten Zehntausende im großen Betrieb Carl Zeiss Jena.",
   "Nach 1990 brach vieles weg, viele verloren ihre Arbeit.",
   "Aus dem alten Betrieb entstanden Zeiss, Jenoptik und viele kleine Optik-Firmen.",
   "Heute ist Jena eine wachsende Stadt mit Forschung, Uni und vielen Arbeitsplätzen."],"nacheinander":True,
  "notiz":"Positives Beispiel aus Thüringen, das die Schüler kennen. Auch hier haben Politik (Land Thüringen, Treuhand), Firmen und Menschen zusammengewirkt. Wer war schon in Jena? Wer will dort mal arbeiten oder studieren?"},
 {"typ":"merke","kicker":"Merke","bild":ST,"heft":True,"farbe":"ora","punkte":[
   "Strukturwandel: Alte Branchen wie die Kohle verschwinden, neue entstehen.",
   "In der Lausitz endet die Kohle spätestens 2038, neue Arbeitsplätze entstehen bei Bahn, Uni, Industrie und Tourismus.",
   "Der Wandel klappt nur, wenn EU, Bund, Länder, Firmen und Menschen zusammenarbeiten."],
  "notiz":"Merksätze ins Heft."},
 ende(7,"+ Strukturwandel  + Akteure","EU-Check: Wiederholung","Ausblick: Nächste Stunde wiederholen wir die ganze Einheit."),
])
# ---------------- Stunde 8
S['geo10-eu-8-check']=("EU 8: EU-Check – Wiederholung der Einheit",[
 {"typ":"titel","bild":ST,"dim":0.45,"kicker":"Wiederholung","titel":"EU-Check","unter":"Stunde 8: Alles zur Europäischen Union",
  "notiz":"Wiederholungsstunde vor der Leistungskontrolle oder als Abschluss. Heute keine neue Überschrift. Hefter offen lassen, alle Begriffe stehen im Heft. Mehr Mitmach-Folien als sonst, einzelne kann man überspringen (Zahl + Enter)."},
 {"typ":"beitritt","titel":"Alle rein!","unter":"QR-Code scannen, Vornamen eingeben","notiz":"Alle verbinden sich. Es folgen mehrere Fragen."},
 {"typ":"karte","kicker":"Topografie","titel":"Die 27 Mitgliedstaaten","bild":"img/eu_staaten.svg","farbe":"teal","liste":[f"{i+1} {n}" for i,n in enumerate(EU27)],
  "notiz":"Partner fragen sich gegenseitig ab: Einer nennt eine Nummer, der andere das Land. 3 Minuten. Mit Klick kommen die Namen."},
 {"typ":"abst","kicker":"Frage 1","frage":"Warum wurde die EU (damals EWG) gegründet?","optionen":["Damit alle den Euro haben","Damit es in Europa keinen Krieg mehr gibt","Damit man ohne Pass reisen kann"],"richtig":1,"notiz":"Euro und Reisen kamen später. Ursprüngliche Idee: Frieden durch Zusammenarbeit."},
 {"typ":"zuord","kicker":"Frage 2","frage":"Welcher Begriff passt?","kategorien":[["Binnenmarkt","","teal"],["Schengen-Raum","","ora"],["Eurozone","","pink"]],
  "karten":[["Wein aus Österreich ohne Zoll",0],["Polnische Pflegekraft arbeitet in Schleiz",0],["Keine Kontrolle an der Grenze zu Tschechien",1],["Norwegen gehört dazu, Irland nicht",1],["In Kroatien bezahlen wir wie zu Hause",2],["Bulgarien kam 2026 dazu",2]],
  "notiz":"Auflösung zeigt, wo es noch hakt. Norwegen/Irland: Schengen. Bulgarien: Euro seit 1.1.2026 (Schengen schon seit 2025)."},
 {"typ":"abst","kicker":"Frage 3","frage":"Just in Time bedeutet …","optionen":["Die Teile werden in einem großen Lager gesammelt","Die Teile kommen genau dann, wenn sie am Band gebraucht werden","Die Autos werden besonders schnell gefahren"],"richtig":1,"notiz":"Nachfragen: Warum klappt das in der EU gut? (Binnenmarkt, Schengen, Autobahnen). Was ist der Nachteil? (Stau legt Band lahm)."},
 {"typ":"abst","kicker":"Frage 4","frage":"Wo liegen die ärmeren Regionen der EU vor allem?","optionen":["Im Nordwesten","In der Mitte","Im Süden und Osten"],"richtig":2,"bild":"img/eu_reich_arm.svg","notiz":"Begriff: räumliche Disparitäten. Zentrum und Peripherie."},
 {"typ":"abst","kicker":"Frage 5","frage":"Was ist das Ziel der EU-Regionalförderung?","optionen":["Reiche Regionen noch reicher machen","Unterschiede zwischen Regionen verkleinern","Den Euro einführen"],"richtig":1,"notiz":"Kreislauf wiederholen: alle zahlen ein, schwächere Regionen bekommen Geld, holen auf."},
 {"typ":"abst","kicker":"Frage 6","frage":"Was ist Strukturwandel?","optionen":["Ein Gebäude wird umgebaut","Die Wirtschaft einer Region verändert sich grundlegend","Eine Stadt bekommt einen neuen Bürgermeister"],"richtig":1,"notiz":"Beispiele: Lausitz (Kohle → Bahn, Uni, Seen), Jena (Carl Zeiss → Optik-Firmen). Akteure nennen lassen: EU, Bund, Land, Firmen, Menschen."},
 {"typ":"text","kicker":"Fachbegriffe","heft":True,"bild":ST,"dim":0.85,"titel":"Diese Begriffe musst du erklären können","chips":["Europäische Union","Binnenmarkt","Schengen-Raum","Eurozone"],
  "punkte":["Just in Time","räumliche Disparitäten","EU-Regionalförderung","Strukturwandel"],
  "notiz":"Partnerarbeit: Einer zieht (zeigt) einen Begriff, der andere erklärt ihn ohne ins Heft zu schauen. Dann wechseln. Das sind genau die Fachbegriffe aus dem Lehrplan."},
 {"typ":"exit","kicker":"Exit-Ticket","frage":"Wie sicher fühlst du dich beim Thema EU?","satz":"Das muss ich noch einmal üben:","notiz":"Ampel + ein Satz. Die Sätze siehst nur du am Handy. Daraus die Wiederholung für die nächste Stunde planen."},
 {"typ":"ende","bild":ST,"dim":0.5,"titel":"Einheit geschafft!","unter":"+ Die Europäische Union komplett","naechste":"Nach Lehrplan: Das Bundesland Thüringen oder Amerika","notiz":"Abschluss der Einheit Europäische Union."},
])
lst=json.load(open(R+'liste.json'))
ids={x['id'] for x in lst}
for i,(k,(t,f)) in enumerate(S.items()):
    json.dump({"titel":t,"fach":"Geographie · Klasse 10","folien":f},open(R+k+'.json','w'),ensure_ascii=False,indent=1)
    if k not in ids: lst.append({"id":k,"titel":t,"fach":"Geographie · Klasse 10","klassen":[10]})
    print(k,len(f))
json.dump(lst,open(R+'liste.json','w'),ensure_ascii=False,indent=1)
