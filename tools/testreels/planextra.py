# -*- coding: utf-8 -*-
# Schnittplan der Zusatz-Reels ab Mo 28.12.2026; Texte repo_wartet/trextra_texte.json. D = Hitze zuerst, F = fertiges Gericht zuerst.
import json, sys, os
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"; HIER = os.path.dirname(os.path.abspath(__file__))
def s(a, b, bis=None, halt="anfang", crop=None):
    p = {"q": [round(a, 3), round(b, 3)], "bis": bis, "halt": halt}
    if crop: p["crop"] = crop
    return p
E = "ende"; NAH = [0.10, 0.16, 0.90, 0.96]; SCHUESSEL = [0.06, 0.08, 0.78, 0.80]
P = {
 "KartoffelFladen": {"F": [s(0.05, 2.42, 3), s(9.55, 11.65, 7), s(2.55, 4.65, 11), s(4.85, 6.85, 13), s(7.0, 9.35, 16), s(9.8, 11.65, 18, "anfang", NAH), s(0.9, 2.42, 22, "ganz", NAH), s(11.8, 14.95, E)]},
 "HackBroetchen": {"D": [s(0.05, 2.62, 3, "ganz"), s(9.95, 12.5, 7, "anfang", [0.11, 0.11, 0.99, 0.99]), s(2.75, 5.1, 13), s(7.3, 9.88, 19, "ganz"), s(1.0, 2.62, 20, "ende", NAH), s(10.3, 12.5, 24, "anfang", NAH), s(12.75, 14.95, E)]},
 "BrokkoliTaler": {"D": [s(0.05, 2.95, 3, "ganz"), s(9.8, 11.65, 6), s(3.0, 5.05, 12, "anfang", SCHUESSEL), s(5.25, 7.12, 14), s(7.35, 9.65, 17), s(1.4, 2.95, 19, "ende", NAH), s(9.9, 11.65, 23, "anfang", NAH), s(11.78, 14.95, E)]},
 "KartoffelTuermchen": {"D": [s(0.05, 2.95, 3, "ganz"), s(10.5, 12.4, 6), s(3.0, 5.35, 8), s(5.55, 7.6, 13), s(7.78, 10.3, 17), s(1.4, 2.95, 19, "ende", NAH), s(10.6, 12.4, 23, "anfang", NAH), s(12.55, 14.95, E)]},
 "Apfeltaschen": {"F": [s(0.05, 2.0, 4), s(10.0, 12.35, 7), s(3.0, 4.95, 12), s(5.0, 7.4, 15), s(7.55, 9.9, 20, "ganz"), s(10.6, 12.35, 24, "anfang", NAH), s(12.52, 14.95, E)]},
}
FLOCKEN=[0.08,0.16,0.92,1.0]
P.update({
 "KartoffelSchiffchen": {"D": [s(0.05,2.95,2,"ganz"), s(10.25,11.9,5), s(3.0,5.1,8), s(5.25,7.35,14), s(7.5,10.1,17,"ganz"), s(1.4,2.95,18,"ende",NAH), s(10.4,11.9,22,"anfang",NAH), s(12.5,14.95,E)]},
 "Schokobroetchen": {"F": [s(10.0,12.3,4), s(12.6,14.6,7,"anfang",NAH), s(3.0,5.1,11), s(5.25,7.35,17), s(7.5,9.85,19,"ganz"), s(10.8,12.3,23,"anfang",NAH), s(12.5,14.95,E)]},
 "Apfelmuskuchen": {"D": [s(0.05,2.42,3), s(10.5,12.42,6), s(5.25,7.4,11), s(2.52,5.12,14,"ganz"), s(7.5,10.4,20,"ganz"), s(10.7,12.42,24,"anfang",NAH), s(12.52,14.95,E)]},
 "HaehnchenReis": {"D": [s(0.05,2.42,5,"ganz"), s(10.0,12.35,8), s(2.52,4.95,12), s(5.1,7.42,14,"anfang",FLOCKEN), s(7.52,9.92,16), s(0.9,2.42,20,"ganz",NAH), s(11.2,12.35,24,"anfang",NAH), s(12.52,14.95,E)]},
 "Zwiebelkuchen": {"D": [s(0.05,2.42,3,"ganz"), s(9.95,12.42,6), s(2.52,5.12,9), s(5.25,7.42,15), s(7.52,9.85,18), s(0.9,2.42,20,"ganz",NAH), s(10.4,12.42,24,"anfang",NAH), s(12.52,14.95,E)]},
 "Kartoffelrolle": {"F": [s(0.05,2.92,4), s(9.75,12.15,6), s(3.0,4.95,9), s(5.02,7.42,11,"ende"), s(7.52,9.62,16), s(10.4,12.15,20,"ganz",NAH), s(0.9,2.92,24,"anfang",NAH), s(12.4,14.95,E)]},
 "ZupfkuchenBlech": {"D": [s(0.05,2.62,4,"ganz"), s(10.25,12.65,7), s(2.75,5.12,10), s(5.25,7.65,13), s(8.4,10.15,19,"ganz",FLOCKEN), s(1.0,2.62,20,"ende",NAH), s(10.6,12.65,24,"anfang",NAH), s(12.75,14.95,E)]},
 "KeksKuchen": {"D": [s(0.05,2.92,3), s(10.2,12.42,7), s(5.5,7.42,11), s(3.1,5.4,14), s(1.0,2.92,17,"anfang",NAH), s(7.6,10.1,20,"ganz"), s(10.5,12.42,24,"anfang",NAH), s(12.52,14.95,E)]},
})
