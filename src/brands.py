import json
# Marque | indice 1 ; indice 2 ; indice 3
D = {
"tech": """Apple|Fondée en 1976 dans la Silicon Valley par deux Steve et Ronald Wayne;A lancé le Macintosh en 1984;Son téléphone sorti en 2007 a popularisé l’écran multitouch
Microsoft|Fondée en 1975 par Bill Gates et Paul Allen;Son siège est à Redmond;Édite Windows et la console Xbox
Google|Née d’un projet de recherche à Stanford;Fondée par Larry Page et Sergey Brin;Sa maison mère s’appelle Alphabet
Samsung|Groupe sud-coréen fondé en 1938;Fabrique des puces mémoire et des téléviseurs;Ses smartphones phares s’appellent Galaxy
Sony|Entreprise japonaise cofondée par Akio Morita;A inventé le Walkman;Fabrique la PlayStation
Nintendo|Fondée à Kyoto en 1889;Fabriquait à l’origine des cartes à jouer;Mario est sa mascotte
Intel|Cofondée en 1968 par Gordon Moore et Robert Noyce;A conçu l’un des premiers microprocesseurs, le 4004;Processeurs Core et Xeon
Nvidia|Cofondée en 1993 par Jensen Huang;Ses cartes graphiques s’appellent GeForce;A créé la plateforme de calcul CUDA
AMD|Entreprise fondée en 1969 en Californie;Processeurs Ryzen;Cartes graphiques Radeon
IBM|Surnommée « Big Blue »;A lancé le PC en 1981;Son ordinateur Deep Blue a battu Kasparov
Huawei|Fondée à Shenzhen en 1987;Géant des équipements de réseau 5G;Développe le système HarmonyOS
Xiaomi|Entreprise chinoise fondée en 2010;Ses sous-marques incluent Redmi et POCO;S’est aussi lancée dans la voiture électrique avec la SU7
Dell|Fondée par un étudiant au Texas en 1984;Célèbre pour la vente directe de PC sur mesure;Ordinateurs XPS et Alienware
Lenovo|Fondée à Pékin sous le nom de Legend;A racheté la division PC d’IBM en 2005;Gamme ThinkPad
Logitech|Fondée en Suisse en 1981;Spécialiste des périphériques;Souris MX Master
Canon|Entreprise japonaise née dans les années 1930;Fabrique des imprimantes;Appareils photo de la gamme EOS
Spotify|Fondée à Stockholm en 2006;Service d’écoute en streaming;Propose chaque année un récapitulatif « Wrapped »
Netflix|A débuté en louant des DVD par courrier;Fondée en 1997 par Reed Hastings et Marc Randolph;A produit « Stranger Things »""",
"auto": """Toyota|Constructeur japonais issu d’une fabrique de métiers à tisser;Pionnier de l’hybride avec la Prius;Produit la Corolla
Volkswagen|Son nom signifie « voiture du peuple »;Siège à Wolfsburg;Produit la Golf
Renault|Constructeur français fondé en 1899;Possède la marque Dacia;Produit la Clio
Peugeot|Fabriquait des moulins à café avant les voitures;Son emblème est un lion;Produit la 208
Citroën|Fondée par André en 1919;Son emblème est fait de deux chevrons;A créé la 2CV
Ferrari|Siège à Maranello;Fondée par Enzo;Son emblème est un cheval cabré
Lamborghini|Fondée par un fabricant de tracteurs;Son emblème est un taureau;Modèles Aventador et Huracán
Porsche|Siège à Stuttgart-Zuffenhausen;Détient le record de victoires aux 24 Heures du Mans;Produit la 911
BMW|Constructeur bavarois;A d’abord fabriqué des moteurs d’avion;Calandre en « double haricot »
Mercedes-Benz|Héritière de l’inventeur de la première automobile à essence brevetée;Son emblème est une étoile à trois branches;Produit la Classe S
Audi|Son nom est la traduction latine du nom de son fondateur;Emblème à quatre anneaux;Transmission « quattro »
Ford|Marque américaine fondée en 1903;A généralisé la chaîne de montage mobile;Produit la Mustang
Tesla|Nommée en hommage à un inventeur né dans l’actuelle Croatie;Ne vend que des véhicules électriques;Modèles S, 3, X et Y
Fiat|Constructeur de Turin fondé en 1899;A relancé son modèle 500 en 2007;Produit la Panda
Volvo|Constructeur suédois né à Göteborg;A introduit la ceinture à trois points de série;Son nom signifie « je roule » en latin
Hyundai|Groupe sud-coréen fondé par Chung Ju-yung;Possède une part de Kia;Modèles Tucson et Ioniq 5
Nissan|Constructeur japonais basé à Yokohama;Produit la Leaf;A popularisé le crossover avec le Qashqai
Mazda|Constructeur d’Hiroshima;A longtemps défendu le moteur rotatif;Produit le roadster MX-5""",
"mode": """Chanel|Maison fondée par une femme surnommée Coco;Célèbre pour sa petite robe noire;Parfum N°5
Louis Vuitton|A débuté comme malletier à Paris en 1854;Appartient au groupe LVMH;Toile « Monogram »
Dior|Maison parisienne fondée en 1946;A lancé le « New Look »;Parfum J’adore
Gucci|Maison née à Florence en 1921;Appartient au groupe Kering;Mocassins à mors
Prada|Maison milanaise fondée en 1913;Dirigée pendant des décennies par Miuccia;Sa petite sœur s’appelle Miu Miu
Hermès|A débuté comme sellier-harnacheur;Célèbre pour ses carrés de soie;Sacs Birkin et Kelly
Yves Saint Laurent|Fondateur né à Oran;A imposé le smoking pour femme;Parfum Opium
Nike|Née sous le nom de Blue Ribbon Sports;Son nom vient d’une déesse grecque de la victoire;Slogan « Just Do It »
Adidas|Fondée par Adi Dassler;Siège à Herzogenaurach;Reconnaissable à ses trois bandes
Puma|Fondée par Rudolf, frère d’un concurrent célèbre;Équipementier allemand;Porte le nom d’un félin
Lacoste|Fondée par un champion de tennis français;A popularisé le polo en maille piquée;Emblème : un crocodile
Zara|Marque espagnole née en Galice;Enseigne phare du groupe Inditex;Pionnière de la « fast fashion »
H&M|Enseigne suédoise fondée en 1947;S’appelait d’abord Hennes;Multiplie les collaborations avec des créateurs
Levi’s|Fondée à San Francisco au XIXe siècle;A breveté le jean riveté avec Jacob Davis;Modèle 501
Uniqlo|Enseigne japonaise du groupe Fast Retailing;Basiques à petits prix;Sous-vêtements chauffants Heattech
Ralph Lauren|Marque américaine née avec des cravates en 1967;Porte le nom de son créateur;Ligne « Polo »
Converse|Fondée en 1908 dans le Massachusetts;Appartient à Nike;Baskets Chuck Taylor All Star
Balenciaga|Fondée par un couturier basque espagnol;Installée à Paris depuis 1937;A lancé la basket « Triple S »""",
"autres": """Coca-Cola|Boisson inventée à Atlanta en 1886;Par le pharmacien John Pemberton;Sa recette est gardée secrète
McDonald’s|Les frères fondateurs tenaient un restaurant en Californie;Ray Kroc en a fait un empire;Vend le Big Mac
Ikea|Fondée en Suède par Ingvar Kamprad;Meubles à monter soi-même;Bibliothèque Billy
Lego|Entreprise danoise de Billund;Son nom vient de « leg godt », « joue bien »;Briques à assembler
Nestlé|Groupe dont le siège est à Vevey;Possède Nespresso;Fait le Nesquik
Ferrero|Entreprise italienne née à Alba;Fabrique les Kinder;Et le Nutella
Danone|Entreprise née à Barcelone en 1919;Spécialiste des yaourts;Possède aussi les eaux Evian
Michelin|Basée à Clermont-Ferrand;Fabrique des pneus;Publie un guide gastronomique
Decathlon|Enseigne née près de Lille en 1976;Articles de sport;Marques maison Quechua et Domyos
Red Bull|Entreprise autrichienne;Possède des écuries de Formule 1;Slogan « donne des ailes »
Starbucks|Fondée à Seattle en 1971;Nom inspiré du roman « Moby Dick »;Chaîne de cafés au gobelet vert
Disney|Studio fondé en 1923 par deux frères;Possède Pixar et Marvel;Sa souris est mondialement connue
Rolex|Siège à Genève;Montres Submariner et Daytona;Emblème : une couronne
L’Oréal|Fondée par le chimiste Eugène Schueller;A débuté avec des teintures pour cheveux;Slogan « Parce que vous le valez bien »
Bic|Fondée par Marcel, un baron d’origine italienne;Briquets et rasoirs jetables;Stylo à bille « Cristal »
Haribo|Fondée à Bonn en 1920;Son nom vient de son fondateur et de sa ville;Les ours d’or
Heineken|Brasseur néerlandais;Né à Amsterdam au XIXe siècle;Bouteille verte à étoile rouge
LU|Biscuiterie née à Nantes;Fabrique le Petit Beurre;Et le Prince""",
}
out = {k: [{"n": l.split("|")[0], "h": l.split("|")[1].split(";")} for l in v.split("\n")] for k, v in D.items()}
json.dump(out, open("src/brands.json", "w"), ensure_ascii=False)
print({k: len(v) for k, v in out.items()})
