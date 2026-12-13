from helpers import dice, glyphs

MIRROR_FIG = ('\n[[RAW]]<div style="display:flex;align-items:center;gap:10px;margin:8px 0">'
              '<span style="font:700 1.3em/1 ui-monospace,Menlo,Consolas,monospace;letter-spacing:.15em">Fe3p7g</span>'
              '<span style="display:flex;flex-direction:column;align-items:center;font:700 12px/1 serif">M'
              '<span style="display:block;width:0;height:46px;border-left:3px dashed currentColor;margin:3px 0"></span>N</span>'
              '</div>[[/RAW]]\n')

VENN = ('\n[[RAW]]<svg viewBox="0 0 330 215" width="330" style="max-width:100%;display:block;margin:8px 0" role="img" '
        'aria-label="Venn diagram of Sweet, Sour and Spicy">'
        '<g fill="none" stroke="currentColor" stroke-width="1.6">'
        '<circle cx="118" cy="78" r="58"/><circle cx="192" cy="78" r="58"/><circle cx="155" cy="135" r="58"/></g>'
        '<g fill="currentColor" font-size="14" font-family="system-ui,sans-serif" text-anchor="middle">'
        '<text x="92" y="68">55</text><text x="155" y="52">11</text><text x="218" y="68">45</text>'
        '<text x="155" y="100">9</text><text x="122" y="124">15</text><text x="188" y="124">13</text>'
        '<text x="155" y="168">65</text>'
        '<text x="28" y="82">Sweet</text><text x="290" y="82">Sour</text><text x="155" y="210">Spicy</text></g></svg>[[/RAW]]\n')

Q = [
 (51, "In the following question, there is a certain relationship between two given words on one side of :: and one word is given on another side of :: while another word is to be found from the given alternatives, having the same relation with this word as the words of the given pair bear. Choose the correct alternative.\nOxygen : Burn :: Carbon dioxide : ?", ["Isolate", "Foam", "Extinguish", "Explode"]),
 (52, "Directions (52-53): In the following questions find out the alternative which will replace the question mark.\n16 : 10 :: 26 : ?", ["13", "16", "38", "15"]),
 (53, "Directions (52-53): In the following questions find out the alternative which will replace the question mark.\nM : 156 :: O : ? :: S : 342", ["216", "210", "196", "289"]),
 (54, "Find the odd one out?", ["EBA", "XUT", "TQP", "JFE"]),
 (55, "Find the odd one pair.", ["Sahara : Africa", "Thar : India", "Kalahari : America", "Gobi : Mongolia"]),
 (56, "If DEER = 21152, HIGH = 6554 then HEEL = ?", ["2328", "3449", "2592", "3446"]),
 (57, "In a certain code language, BEYOND is written as BDFNPY. How will PROMISE be written in that language?", ["FJNPQSR", "ESIMORP", "EIMOPRS", "FJMPPRS"]),
 (58, "In a code language, 'AUSTERE' is coded as '13102595'. How will 'SETTING' be coded as in that language?", ["11522867", "10522948", "10522957", "11544957"]),
 (59, "Study the following statements and then decide which of the given conclusions logically follows from the given statements disregarding commonly known facts.\nStatements:\nSome elephants are fishes.\nNo fish is a tiger.\nAll deers are tigers.\nConclusions:\nI. Some elephants are deer.\nII. No elephant is a tiger.\nIII. No deer is a fish.", ["Only conclusion III follows.", "Both conclusions I and III follow.", "Both conclusions I and II follow", "Only conclusion II follows."]),
 (60, "Eight boys Anil, Kamal, Raj, Sanjay, Aakash, Vivek, Rahul and Ramu are sitting around a circular table facing towards the center (not necessarily in the same order). Vivek is third to the right of Kamal. Kamal is second to the right of Sanjay. Raj is second to the right of Anil. Anil is second to the right of Vivek. Rahul is third to the right of Aakash. Who is second to the right of Kamal?", ["Ramu", "Sanjay", "Vivek", "Aakash"]),
 (61, "What should come in place of the question mark (?) in the given series based on the english alphabetical order?\nWVOH, WRGV, WNYJ, WJQX, ?", ["WGIK", "WFIK", "WFIL", "WFPX"]),
 (62, "What should come in the place of question mark (?) in the given number series.\n0, 6, 24, 60, ?, 210", ["90", "130", "120", "200"]),
 (63, "Four forms of a dice are shown below. In this dice which digit will be on the surface opposite to the digit 2?" + dice([(2, 3, 5), (6, 4, 5), (2, 1, 3), (6, 1, 4)]), ["1", "4", "5", "6"]),
 (64, "Find the mirror image." + MIRROR_FIG, [
     glyphs([("g", "x"), ("7", "x"), ("p", "x"), ("e", ""), ("3", ""), ("F", "x")]),
     glyphs([("g", "r"), ("7", "r"), ("p", "r"), ("e", ""), ("3", ""), ("F", "r")]),
     glyphs([("g", "x"), ("7", "x"), ("p", "x"), ("3", "x"), ("e", "x"), ("F", "x")]),
     glyphs([("g", "x"), ("7", "x"), ("p", "r"), ("3", "x"), ("e", "x"), ("F", "x")])]),
 (65, "Each of the seven friends, Misha, Minshu, Mohi, Priya, Veer, Pari, and Krishi, has a different height. Krishi is taller than only three people. Pari is taller than only Veer. Misha is taller than Minshu but not Mohi. Priya is taller than Mohi. Who among the following is taller than Krishi?", ["Minshu", "Mohi", "Pari", "Veer"]),
 (66, "In a certain code language,\nA+B means 'A is the husband of B'\nA-B means 'A is the mother of B'\nA×B means 'A is the sister of B'\nA÷B means 'A is the brother of B'\nBased on the above, how is S related to W if 'S × T + U - V ÷ W'?", ["Father's sister", "Mother's sister", "Brother's wife", "Sister"]),
 (67, "How many people like either only spicy or only sweet as per the given Venn diagram?" + VENN, ["110", "120", "135", "144"]),
 (68, "Ram was born on 29th February. He celebrated his 4th birthday on 29 February 2008. Then which of the following is his birth year?", ["2004", "2000", "1992", "1996"]),
 (69, "What will be the acute angle between hands of a clock at 2 : 30?", ["105°", "115°", "95°", "135°"]),
 (70, "Seven persons L, M, N, O, P, S and T were born in different years i.e 2012 to 2018. No two persons were born in the same year. P was born three years before S. At least one person was born before P. The number of persons were born between P and S is same as the number of persons were born after T. M was born immediate before L and immediate after N.\nHow many persons were born before L?", ["One", "None", "Two", "Four"]),
 (71, "Point C is 19m north of Point D. Point D is 13m west of Point L. Point L is 12m north of point T. Point T is 20m west of point K. Point K is 15m south of point R. Point R is 11m east of point Y.\nIn which direction is point D with respect to point Y?", ["South-east", "South-west", "North", "North-west"]),
 (72, "Guru starts walking from point Q in south direction after walking 15m he reaches at point U. From there he takes a right turn and walks 16m to reach at point R. From there he takes again right turn and walks 12m to reach at point T. Now, from point T he takes a left turn and walks 14m to reach at point A. From point A he takes a right turn and walks 3m to reach at the point B.\nWhat is the total distance covered by Guru?", ["61m", "62m", "60m", "45m"]),
 (73, "In a family of 8 persons, A to H, there are three generations and three married couples. Number of male and female are same. A is the mother of B and C. D is the grandfather of F. E is the spouse of B and has one daughter. C is married and has one child. F is the son of C. H is the father of F. Gender of B and G are same.\nHow is B related to F?", ["Mother", "Father", "Aunt", "Uncle"]),
 (74, "In the following question, the symbols +, ×, =, ÷ and - are used with the following meanings:\n(1) P + Q means P is greater than Q.\n(2) P × Q means P is either greater than or equal to Q.\n(3) P = Q means P is equal to Q.\n(4) P ÷ Q means P is smaller than Q.\n(5) P - Q means P is either smaller than or equal to Q.\nIn the following question assuming the given statements to be true, find which of the two conclusions I and II given below them is/are definitely true.\nStatements: U + V, W - Y, Y × U\nConclusions: I. W + U   II. W ÷ V", ["Only conclusion I is true", "Only conclusion II is true", "Either conclusion I or II is true", "Neither conclusion I nor II is true."]),
 (75, "Given below are pairs of events 'I' and 'II'. You have to read both the events 'I' and 'II' and decide their nature of relationship. You have to assume that the information given in 'I' and 'II' is true and you will not assume anything beyond the given information in deciding the answer\nEvent I: The US crushed Iraq in the gulf war.\nEvent II: The US had almost total international support in the gulf war.", ["'I' is the effect and 'II' is its immediate and principal cause.", "'I' is the immediate and principal cause and 'B' is its effect", "'I' is an effect but 'II' is not its immediate and principal cause", "'II' is an effect but 'I' is not its immediate and principal cause"]),
]
