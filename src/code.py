import json, subprocess, tempfile, os, re
Q = {"python": [], "java": [], "c": [], "bash": []}
# options[0] = bonne réponse (mélangées dans le jeu). chk : (programme, sortie attendue | None si doit échouer)
def q(lang, kind, text, code, opts, why, *chk):
    Q[lang].append(dict(t=kind, q=text, code=code, o=opts, e=why, chk=chk))
OUT, BUG, SYN, PB = "Prédis la sortie", "Trouve le bug", "Erreur de syntaxe", "Résous le problème"
W = "Qu’affiche ce code ?"

# ---------- Python
def p(kind, text, code, opts, why, *chk): q("python", kind, text, code, opts, why, *(chk or ((code, opts[0]),)))
p(OUT, W, "a = [1, 2, 3]\nb = a\nb.append(4)\nprint(len(a))", ["4","3","Une erreur","7"], "b et a désignent la même liste.")
p(OUT, W, "print(7 // 2, 7 % 2)", ["3 1","3.5 1","3 0","4 1"], "// est la division entière, % le reste.")
p(OUT, W, "def f(x, acc=[]):\n    acc.append(x)\n    return acc\n\nf(1)\nprint(f(2))", ["[1, 2]","[2]","[1]","Une erreur"], "La valeur par défaut est créée une seule fois et réutilisée.")
p(OUT, W, "s = \"python\"\nprint(s[1:4])", ["yth","pyt","ytho","tho"], "Les indices 1, 2 et 3 sont pris, 4 est exclu.")
p(OUT, W, "print([x*x for x in range(5) if x % 2])", ["[1, 9]","[0, 4, 16]","[1, 4, 9, 16]","[1, 3]"], "Seuls les x impairs (1 et 3) passent le filtre.")
p(SYN, "Quelle ligne contient l’erreur de syntaxe ?", "x = 5\nif x > 3\n    print(\"grand\")", ["Ligne 2","Ligne 1","Ligne 3","Aucune"], "Il manque « : » à la fin du if.", ("x = 5\nif x > 3\n    print(\"grand\")", None))
p(SYN, "Pourquoi ce code échoue-t-il ?", "def double(n):\nreturn n * 2", ["Le return n’est pas indenté","Il faut des accolades","def doit s’écrire function","Il manque un point-virgule"], "Le corps d’une fonction doit être indenté.", ("def double(n):\nreturn n * 2", None))
p(SYN, "Que faut-il corriger ?", "age = 20\nprint(\"Age : \" + age)", ["Écrire str(age)","Remplacer + par .","Ajouter un « ; »","Écrire int(\"Age\")"], "On ne peut pas concaténer une chaîne et un entier.", ("age = 20\nprint(\"Age : \" + age)", None), ("age = 20\nprint(\"Age : \" + str(age))", "Age : 20"))
p(BUG, "La somme de 1 à n est fausse. Quelle correction ?", "def somme(n):\n    t = 0\n    for i in range(n):\n        t += i\n    return t", ["range(1, n + 1)","range(n - 1)","t = 1 au départ","return t + 1"], "range(n) s’arrête à n-1.", ("def somme(n):\n    t = 0\n    for i in range(1, n + 1):\n        t += i\n    return t\nprint(somme(4))", "10"))
p(BUG, "Pourquoi obtient-on une erreur ?", "notes = [12, 15, 9]\nfor i in range(len(notes) + 1):\n    print(notes[i])", ["L’indice 3 n’existe pas","range ne prend pas len","notes est un tuple","i commence à 1"], "Les indices valides vont de 0 à 2.", ("notes = [12, 15, 9]\nfor i in range(len(notes) + 1):\n    print(notes[i])", None))
p(BUG, "La boucle ne s’arrête jamais. Que manque-t-il ?", "i = 0\nwhile i < 3:\n    print(i)", ["i += 1 dans la boucle","Un break après while","i = 3 au début","Des parenthèses"], "i ne change jamais.", ("i = 0\nwhile i < 3:\n    print(i)\n    i += 1", "0\n1\n2"))
p(PB, "Quelle expression inverse la chaîne s = \"abc\" ?", "s = \"abc\"\nprint(???)", ["s[::-1]","s.reverse()","reverse(s)","s[-1]"], "Un pas de -1 parcourt la chaîne à l’envers.", ('s="abc"\nprint(s[::-1])', "cba"))
p(PB, "Complète pour tester si n est pair.", "def pair(n):\n    return ???", ["n % 2 == 0","n / 2 == 0","n // 2 == 0","n % 2 = 0"], "Un nombre pair a un reste nul dans la division par 2.", ("def pair(n):\n    return n % 2 == 0\nprint(pair(8), pair(7))", "True False"))
p(PB, "Comment compter les occurrences de chaque lettre ?", "d = {}\nfor c in \"anna\":\n    ???", ["d[c] = d.get(c, 0) + 1","d[c] += 1","d.add(c)","d[c] = 1"], "get renvoie 0 si la clé est encore absente.", ('d={}\nfor c in "anna":\n    d[c] = d.get(c, 0) + 1\nprint(d)', "{'a': 2, 'n': 2}"))
p(OUT, W, "t = (1, 2)\ntry:\n    t[0] = 9\nexcept TypeError:\n    print(\"non\")\nelse:\n    print(\"oui\")", ["non","oui","(9, 2)","Rien"], "Un tuple est immuable.")
p(OUT, W, "print(sorted({3, 1, 3, 2}))", ["[1, 2, 3]","[1, 2, 3, 3]","[3, 1, 2]","{1, 2, 3}"], "Un ensemble élimine les doublons, sorted renvoie une liste.")

# ---------- Java
def J(body, extra=""): return "import java.util.*;\npublic class Main {\n" + extra + "\npublic static void main(String[] args) {\n" + body + "\n}\n}"
def j(kind, text, code, opts, why, *chk): q("java", kind, text, code, opts, why, *(chk or ((J(code), opts[0]),)))
j(OUT, W, "int a = 7, b = 2;\nSystem.out.println(a / b);", ["3","3.5","4","Erreur"], "Division entre deux int : le résultat est entier.")
j(OUT, W, "String s = \"1\" + 2 + 3;\nSystem.out.println(s);", ["123","6","15","33"], "Dès qu’une String apparaît à gauche, + concatène.")
j(OUT, W, "String a = new String(\"hi\");\nString b = new String(\"hi\");\nSystem.out.println(a == b);", ["false","true","hi","Erreur"], "== compare les références. Utilise equals().")
j(OUT, W, "int x = 5;\nint y = x++;\nSystem.out.println(x + \" \" + y);", ["6 5","5 5","6 6","5 6"], "x++ renvoie l’ancienne valeur puis incrémente.")
j(OUT, W, "int[] t = new int[3];\nSystem.out.println(t[1]);", ["0","null","1","Erreur"], "Un tableau d’int est initialisé à 0.")
j(SYN, "Quelle est l’erreur ?", "int total = 10\nSystem.out.println(total);", ["Il manque un « ; »","int doit être Int","println n’existe pas","Il manque des accolades"], "Chaque instruction se termine par « ; ».", (J("int total = 10\nSystem.out.println(total);"), None))
j(SYN, "Pourquoi ce code ne compile-t-il pas ?", "String nom = 'Ada';\nSystem.out.println(nom);", ["Une String prend des guillemets doubles","String doit être en minuscules","Ada est réservé","println attend un int"], "Les apostrophes sont réservées à un seul char.", (J("String nom = 'Ada';"), None))
j(SYN, "Quelle est l’erreur ?", "final int MAX = 3;\nMAX = 4;", ["On ne peut pas réaffecter un final","final s’écrit const","MAX doit être en minuscules","Il manque static"], "final interdit toute nouvelle affectation.", (J("final int MAX = 3;\nMAX = 4;"), None))
j(BUG, "Ce code lève une exception. Pourquoi ?", "int[] t = {1, 2, 3};\nfor (int i = 0; i <= t.length; i++)\n    System.out.println(t[i]);", ["<= dépasse le dernier indice","i doit commencer à 1","length() prend des parenthèses","t n’est pas initialisé"], "Il faut i < t.length.", (J("int[] t = {1, 2, 3};\nfor (int i = 0; i <= t.length; i++)\n    System.out.println(t[i]);"), None))
j(BUG, "La moyenne affiche 2.0 au lieu de 2.5. Correction ?", "int somme = 5, n = 2;\ndouble m = somme / n;\nSystem.out.println(m);", ["(double) somme / n","(double) (somme / n)","float m = somme / n","m = somme % n"], "Il faut convertir avant la division.", (J("int somme = 5, n = 2;\ndouble m = (double) somme / n;\nSystem.out.println(m);"), "2.5"))
j(BUG, "Quelle exception ce code lève-t-il ?", "String s = null;\nSystem.out.println(s.length());", ["NullPointerException","IndexOutOfBoundsException","ClassCastException","Aucune, il affiche 0"], "On appelle une méthode sur null.", (J("String s = null;\nSystem.out.println(s.length());"), None))
j(PB, "Comment comparer le contenu de deux String a et b ?", "if (???) { ... }", ["a.equals(b)","a == b","a = b","a.compare(b)"], "equals compare les caractères.", (J('String a=new String("x"), b="x";\nSystem.out.println(a.equals(b));'), "true"))
j(PB, "Complète la factorielle récursive.", "static int fact(int n) {\n    if (n <= 1) return 1;\n    return ???;\n}", ["n * fact(n - 1)","n * fact(n)","fact(n - 1)","n + fact(n - 1)"], "n! = n × (n-1)!", (J("System.out.println(fact(5));", "static int fact(int n){ if(n<=1) return 1; return n * fact(n - 1); }"), "120"))
j(PB, "Quelle structure garde uniquement des valeurs uniques ?", "??? <Integer> s = new ???<>();", ["Set / HashSet","List / ArrayList","Map / HashMap","Queue / LinkedList"], "Un Set refuse les doublons.", (J("Set<Integer> s = new HashSet<>();\ns.add(1); s.add(1);\nSystem.out.println(s.size());"), "1"))
j(OUT, W, "StringBuilder sb = new StringBuilder(\"abc\");\nsb.reverse().append(1);\nSystem.out.println(sb);", ["cba1","abc1","1cba","cba"], "reverse inverse, puis append ajoute à la fin.")

# ---------- C
def C(body, extra=""): return "#include <stdio.h>\n#include <string.h>\n#include <stdlib.h>\n" + extra + "\nint main(void) {\n" + body + "\nreturn 0;\n}"
def c(kind, text, code, opts, why, *chk): q("c", kind, text, code, opts, why, *(chk or ((C(code), opts[0]),)))
c(OUT, W, "int t[] = {10, 20, 30};\nint *p = t;\nprintf(\"%d\", *(p + 2));", ["30","12","20","Une adresse"], "p + 2 pointe sur le troisième élément.")
c(OUT, W, "char s[] = \"abc\";\nprintf(\"%zu %zu\", strlen(s), sizeof s);", ["3 4","3 3","4 4","4 3"], "sizeof compte aussi le caractère nul final.")
c(OUT, W, "int x = 5;\nif (x = 0) printf(\"A\");\nelse printf(\"B %d\", x);", ["B 0","A","B 5","Erreur"], "x = 0 est une affectation, qui vaut 0 (faux).")
c(OUT, W, "#define CARRE(x) x*x\n\nprintf(\"%d\", CARRE(2+3));", ["11","25","10","13"], "La macro donne 2+3*2+3. Il faut des parenthèses.", ("#include <stdio.h>\n#define CARRE(x) x*x\nint main(void){printf(\"%d\", CARRE(2+3));}", "11"))
c(OUT, W, "int i;\nfor (i = 0; i < 3; i++);\nprintf(\"%d\", i);", ["3","012","2","0"], "Le « ; » après le for donne une boucle vide.")
c(SYN, "Quelle est l’erreur ?", "int a = 1\nprintf(\"%d\", a);", ["Il manque un « ; »","printf doit être print","%d est invalide","int doit être INT"], "La déclaration doit finir par « ; ».", (C("int a = 1\nprintf(\"%d\", a);"), None))
c(SYN, "Pourquoi ce code ne compile-t-il pas ?", "struct Point { int x; int y; }\n\nint main(void) { return 0; }", ["« ; » manquant après l’accolade du struct","Un struct n’a qu’un champ","Point doit être en minuscules","main doit renvoyer void"], "La définition d’un struct se termine par « ; ».", ("struct Point { int x; int y; }\nint main(void){return 0;}", None))
c(BUG, "scanf plante. Quelle correction ?", "int age;\nscanf(\"%d\", age);", ["scanf(\"%d\", &age)","scanf(\"%s\", age)","scanf(age)","int *age;"], "scanf a besoin de l’adresse de la variable.", (C("int age=0;\nif (sscanf(\"7\", \"%d\", &age)==1) printf(\"%d\", age);"), "7"))
c(BUG, "Quel est le problème ?", "int *f(void) {\n    int x = 42;\n    return &x;\n}", ["On renvoie l’adresse d’une variable locale","x doit être const","& est interdit avec int","f doit prendre un paramètre"], "x disparaît à la sortie de la fonction.")
Q["c"][-1]["chk"] = ()
c(BUG, "Que manque-t-il à ce programme ?", "int *t = malloc(100 * sizeof *t);\nif (t == NULL) return 1;\nt[0] = 1;\nreturn 0;", ["free(t)","delete t","t = 0 avant malloc","sizeof(100)"], "Toute mémoire allouée doit être libérée.", (C("int *t = malloc(100*sizeof *t);\nif(!t) return 1;\nt[0]=1;\nprintf(\"%d\",t[0]);\nfree(t);"), "1"))
c(BUG, "Pourquoi la copie est-elle dangereuse ?", "char dst[5];\nstrcpy(dst, \"Bonjour\");", ["dst est trop petit","strcpy n’existe pas","Il faut des apostrophes","dst doit être un int"], "\"Bonjour\" occupe 8 octets avec le \\0.")
Q["c"][-1]["chk"] = ()
c(PB, "Complète pour échanger deux entiers.", "void swap(int *a, int *b) {\n    int t = *a;\n    ???\n    *b = t;\n}", ["*a = *b;","a = b;","*b = *a;","a = *b;"], "On copie la valeur pointée, pas le pointeur.", (C("int x=1,y=2; swap(&x,&y); printf(\"%d %d\",x,y);", "void swap(int*a,int*b){int t=*a; *a = *b; *b=t;}"), "2 1"))
c(PB, "Comment obtenir le nombre d’éléments de t ?", "int t[8];\nint n = ???;", ["sizeof t / sizeof t[0]","sizeof t","strlen(t)","t.length"], "Taille totale divisée par la taille d’un élément.", (C("int t[8];\nint n = sizeof t / sizeof t[0];\nprintf(\"%d\",n);"), "8"))
c(OUT, W, "int a = 6, b = 3;\nprintf(\"%d %d\", a & b, a | b);", ["2 7","1 1","9 3","3 6"], "6 = 110 et 3 = 011 : ET = 010, OU = 111.")

# ---------- Bash
def b(kind, text, code, opts, why, *chk): q("bash", kind, text, code, opts, why, *(chk or ((code, opts[0]),)))
b(OUT, W, "x=5\necho '$x'", ["$x","5","'5'","Rien"], "Les apostrophes bloquent l’expansion des variables.")
b(OUT, W, "echo $((7 / 2))", ["3","3.5","7/2","4"], "L’arithmétique de Bash est entière.")
b(OUT, W, "t=(a b c)\necho ${#t[@]} ${t[1]}", ["3 b","3 a","2 b","a b"], "${#t[@]} compte les éléments, les indices partent de 0.")
b(OUT, W, "f=photo.tar.gz\necho ${f%%.*}", ["photo","photo.tar","gz","tar.gz"], "%% retire le plus long suffixe correspondant à « .* ».")
b(OUT, W, "false || echo A && echo B", ["A\nB","A","B","Rien"], "Lecture de gauche à droite : A réussit, donc B s’exécute aussi.")
b(SYN, "Quelle est l’erreur ?", "nom = \"Ada\"\necho $nom", ["Des espaces entourent le =","Il manque un « ; »","$nom doit être %nom","echo doit être print"], "Bash lit « nom » comme une commande.", ("nom = \"Ada\"", None))
b(SYN, "Pourquoi ce test échoue-t-il ?", "x=1\nif [$x -eq 1]; then\n  echo ok\nfi", ["Il faut des espaces dans les crochets","-eq doit être ==","fi doit être endif","then est inutile"], "[ est une commande : il lui faut des espaces.", ('x=1\nif [ $x -eq 1 ]; then echo ok; fi', "ok"))
b(SYN, "Que manque-t-il ?", "for i in 1 2 3\n  echo $i\ndone", ["Le mot-clé do","Le mot-clé then","Des parenthèses","Le mot-clé end"], "Une boucle s’écrit for … ; do … ; done.", ("for i in 1 2 3\n  echo $i\ndone", None), ("for i in 1 2 3\ndo echo $i\ndone", "1\n2\n3"))
b(BUG, "Le script casse avec « mon fichier.txt ». Correction ?", "f=\"mon fichier.txt\"\nrm $f", ["rm \"$f\"","rm '$f'","rm ($f)","rm $$f"], "Sans guillemets, la variable est découpée en deux mots.", ('f="mon fichier.txt"\ntouch "$f"\nrm "$f"\necho ok', "ok"))
b(BUG, "Le compteur reste à 0. Pourquoi ?", "n=0\nprintf 'a\\nb\\n' | while read l; do\n  n=$((n+1))\ndone\necho $n", ["La boucle tourne dans un sous-shell","read ne lit rien","$((…)) est invalide","echo s’exécute avant la boucle"], "Après un pipe, les variables modifiées sont perdues.", ("n=0\nprintf 'a\\nb\\n' | while read l; do n=$((n+1)); done\necho $n", "0"))
b(PB, "Quelle commande compte les lignes de log.txt contenant « error » ?", "??? log.txt", ["grep -c error","wc -l error","find error","count error"], "grep -c affiche le nombre de lignes correspondantes.", ("printf 'error\\nok\\nerror\\n' > log.txt\ngrep -c error log.txt", "2"))
b(PB, "Comment rendre script.sh exécutable ?", "??? script.sh", ["chmod +x","chown +x","exec -x","run"], "chmod modifie les permissions.", ("touch script.sh\nchmod +x script.sh\ntest -x script.sh && echo ok", "ok"))
b(PB, "Que contient $? juste après une commande ?", "ls /inexistant\necho $?", ["Son code de retour","Son PID","Le nombre d’arguments","Son message d’erreur"], "0 signifie succès, autre chose un échec.", ("ls /inexistant 2>/dev/null\ntest $? -ne 0 && echo ok", "ok"))
b(PB, "Quelle variable donne le nombre d’arguments ?", "echo ???", ["$#","$@","$0","$$"], "$# compte les arguments positionnels.", ("set -- a b c\necho $#", "3"))
b(OUT, W, "printf '3\\n1\\n2\\n' | sort | head -n 1", ["1","3","2","123"], "sort trie, head garde la première ligne.")

# m: out = sortie du programme, code, sh = bash, word = mot libre. (None = question inchangée)
O = ("out", None, None)
def TC(q, *a): return ("code", q, list(a))
def S(q, *a): return ("sh", q, list(a))
def M(q, *a): return ("word", q, list(a))
SEMI = (";", "point-virgule", "point virgule", "un point-virgule")
# ---------- série 2
T2 = {k: [] for k in Q}
def add(fn, lang, typed, *args):
    fn(*args); T2[lang].append(typed)
add(p,"python",O, OUT, W, "x = [1, 2, 3, 4]\nprint(x[-1] + x[0])", ["5","4","3","Une erreur"], "x[-1] est le dernier élément.")
add(p,"python",O, OUT, W, "print(\"ab\" * 3)", ["ababab","ab3","aaabbb","Une erreur"], "Multiplier une chaîne la répète.")
add(p,"python",O, OUT, W, "d = {\"a\": 1, \"b\": 2}\nprint(list(d))", ["['a', 'b']","[1, 2]","[('a', 1), ('b', 2)]","{'a', 'b'}"], "Parcourir un dict donne ses clés.")
add(p,"python",O, OUT, W, "print(len(range(2, 10, 3)))", ["3","2","8","4"], "Les valeurs sont 2, 5 et 8.")
add(p,"python",TC("Quel opérateur faut-il à la place de = ?", "=="), SYN, "Que faut-il corriger ?", "x = 3\nif x = 3:\n    print(x)", ["Écrire == au lieu de =","Retirer les « : »","Ajouter des accolades","Écrire x === 3"], "= affecte, == compare.", ("x = 3\nif x = 3:\n    print(x)", None))
add(p,"python",M("Quel mot-clé ajouter pour modifier la variable extérieure ?", "global"), BUG, "Pourquoi obtient-on une erreur ?", "n = 0\ndef inc():\n    n += 1\n\ninc()", ["n est vue comme locale","+= n’existe pas","inc doit renvoyer n","def est mal placé"], "Il faut déclarer global n dans la fonction.", ("n = 0\ndef inc():\n    n += 1\ninc()", None), ("n = 0\ndef inc():\n    global n\n    n += 1\ninc()\nprint(n)", "1"))
add(p,"python",TC(None, "max(t)", "sorted(t)[-1]"), PB, "Quelle expression donne le plus grand élément de t ?", "t = [4, 9, 2]\nprint(???)", ["max(t)","t.max()","top(t)","t[-1]"], "max parcourt toute la liste.", ("t=[4,9,2]\nprint(max(t))", "9"))
add(p,"python",TC(None, '",".join(mots)', "','.join(mots)"), PB, "Comment réunir les mots avec des virgules ?", "mots = [\"a\", \"b\"]\nprint(???)  # a,b", ["\",\".join(mots)","mots.join(\",\")","str(mots)","mots + \",\""], "join s’appelle sur le séparateur.", ('mots=["a","b"]\nprint(",".join(mots))', "a,b"))

add(j,"java",O, OUT, W, "System.out.println(10 % 4);", ["2","2.5","0","6"], "Le reste de 10 divisé par 4.")
add(j,"java",O, OUT, W, "String s = \"Java\";\nSystem.out.println(s.charAt(1));", ["a","J","v","Erreur"], "Les indices commencent à 0.")
add(j,"java",O, OUT, W, "int s = 0;\nfor (int i = 1; i <= 4; i++) s += i;\nSystem.out.println(s);", ["10","6","4","15"], "1 + 2 + 3 + 4.")
add(j,"java",O, OUT, W, "String s = \"abc\";\ns.toUpperCase();\nSystem.out.println(s);", ["abc","ABC","Abc","Erreur"], "Une String est immuable : il faut récupérer le résultat.")
add(j,"java",M("Quel mot-clé manque à la fin du case 1 pour ne pas continuer ?", "break"), BUG, "Pourquoi les deux lettres s’affichent-elles ?", "int x = 1;\nswitch (x) {\n    case 1: System.out.println(\"A\");\n    case 2: System.out.println(\"B\");\n}", ["Il manque un break","switch n’accepte pas int","x vaut aussi 2","Il manque default"], "Sans break, l’exécution continue au case suivant.", (J('int x=1;\nswitch(x){case 1: System.out.println("A"); case 2: System.out.println("B");}'), "A\nB"))
add(j,"java",M("Quel type permet de stocker 3.5 ?", "double", "float"), SYN, "Pourquoi ce code ne compile-t-il pas ?", "int prix = 3.5;", ["Un int ne reçoit pas de décimal","Il faut écrire 3,5","prix est réservé","int s’écrit Int"], "Il faut un double.", (J("int prix = 3.5;"), None))
add(j,"java",TC(None, "list.size()"), PB, "Comment obtenir le nombre d’éléments d’une ArrayList ?", "ArrayList<Integer> list = new ArrayList<>();\nint n = ???;", ["list.size()","list.length","list.length()","size(list)"], "Les collections utilisent size().", (J("ArrayList<Integer> list=new ArrayList<>();\nlist.add(1);\nSystem.out.println(list.size());"), "1"))
add(j,"java",TC(None, "Integer.parseInt(s)", "Integer.valueOf(s)"), PB, "Comment convertir la String s en int ?", "String s = \"42\";\nint n = ???;", ["Integer.parseInt(s)","(int) s","s.toInt()","int(s)"], "parseInt lit le texte et renvoie un int.", (J('String s="42";\nSystem.out.println(Integer.parseInt(s)+1);'), "43"))

add(c,"c",O, OUT, W, "printf(\"%d\", 17 / 5);", ["3","3.4","4","2"], "Division entière.")
add(c,"c",O, OUT, W, "char ch = 'A';\nprintf(\"%c\", ch + 2);", ["C","A2","67","B"], "Un char est un nombre : 'A' + 2 donne 'C'.")
add(c,"c",O, OUT, W, "int i = 0, s = 0;\nwhile (i < 5) s += i++;\nprintf(\"%d\", s);", ["10","15","5","4"], "0 + 1 + 2 + 3 + 4.")
add(c,"c",O, OUT, W, "int x = 10;\nint *p = &x;\n*p = 20;\nprintf(\"%d\", x);", ["20","10","Une adresse","Erreur"], "Modifier *p modifie x.")
add(c,"c",M("Quelle ligne #include ajouter ? Tape le nom de l’en-tête.", "stdio.h", "<stdio.h>", "stdioh"), SYN, "Que manque-t-il pour utiliser printf proprement ?", "int main(void) {\n    printf(\"ok\");\n}", ["#include <stdio.h>","#include <string.h>","import printf","using std"], "printf est déclarée dans stdio.h.", ('#include <stdio.h>\nint main(void){printf("ok");}', "ok"))
add(c,"c",TC("Quelle fonction compare deux chaînes ?", "strcmp", "strcmp()", "strcmp(a,b)", "strncmp"), BUG, "Pourquoi la comparaison échoue-t-elle ?", "char a[] = \"oui\";\nif (a == \"oui\") puts(\"ok\");", ["== compare des adresses","a doit être un int","puts n’existe pas","Il faut des apostrophes"], "Utilise strcmp(a, \"oui\") == 0.", (C('char a[]="oui";\nif (strcmp(a,"oui")==0) printf("ok");'), "ok"))
add(c,"c",TC(None, "n%2!=0", "n%2", "n&1", "(n%2)!=0"), PB, "Complète pour tester si n est impair.", "if (???) puts(\"impair\");", ["n % 2 != 0","n / 2 != 0","n % 2 == 0","n & 2"], "Un impair a un reste non nul.", (C('int n=7;\nif (n % 2 != 0) printf("impair");'), "impair"))
add(c,"c",TC(None, "sizeof(int)", "sizeof*t", "sizeof(*t)", "sizeof *t"), PB, "Complète l’allocation de 10 entiers.", "int *t = malloc(10 * ???);", ["sizeof(int)","int","size(int)","10"], "malloc attend un nombre d’octets.", (C('int *t = malloc(10 * sizeof(int));\nt[9]=1; printf("%d",t[9]); free(t);'), "1"))

add(b,"bash",O, OUT, W, "s=bonjour\necho ${#s}", ["7","1","bonjour","6"], "${#s} donne la longueur.")
add(b,"bash",O, OUT, W, "for i in {1..3}; do\n  echo -n $i\ndone", ["123","1 2 3","{1..3}","13"], "echo -n n’ajoute pas de retour à la ligne.")
add(b,"bash",O, OUT, W, "echo \"a,b,c\" | cut -d, -f2", ["b","a","c","a,b"], "-f2 prend le deuxième champ.")
add(b,"bash",O, OUT, W, "x=3\ny=$x+1\necho $y", ["3+1","4","y","31"], "Sans $(( )), c’est une simple chaîne.")
add(b,"bash",M("Quel mot ferme un bloc if ?", "fi"), SYN, "Que manque-t-il ?", "if true; then\n  echo ok", ["Le mot-clé fi","Le mot-clé done","Une accolade","Le mot-clé end"], "Un if se termine par fi.", ("if true; then\n  echo ok", None), ("if true; then\n  echo ok\nfi", "ok"))
add(b,"bash",S("Quel opérateur ajoute à la fin sans écraser ?", ">>"), BUG, "Le fichier ne garde que la dernière ligne. Pourquoi ?", "echo un > f.txt\necho deux > f.txt", ["> écrase le fichier","echo n’écrit qu’une fois","f.txt est protégé","Il manque un « ; »"], "Utilise >> pour ajouter.", ("echo un > f.txt\necho deux >> f.txt\ncat f.txt", "un\ndeux"))
add(b,"bash",S("Quelle commande affiche le dossier courant ?", "pwd"), PB, "Quelle commande affiche le dossier courant ?", "$ ???\n/home/ada", ["pwd","cwd","ls","dir -p"], "pwd : print working directory.", ("cd /tmp && pwd", "/tmp"))
add(b,"bash",S("Écris la commande et ses options à la place de ???", "mkdir -p"), PB, "Comment créer a/b/c d’un seul coup ?", "??? a/b/c", ["mkdir -p","mkdir -r","touch -d","md /s"], "-p crée aussi les dossiers parents.", ("mkdir -p a/b/c\ntest -d a/b/c && echo ok", "ok"))

# ---------- vérification
def run(lang, src):
    with tempfile.TemporaryDirectory() as d:
        r = lambda *a: subprocess.run(a, cwd=d, capture_output=True, text=True, timeout=30)
        name = {"python": "a.py", "java": "Main.java", "c": "a.c", "bash": "a.sh"}[lang]
        open(os.path.join(d, name), "w").write(src)
        if lang == "python": return r("python3", name)
        if lang == "bash": return r("bash", name)
        if lang == "java":
            x = r("javac", "-encoding", "utf8", name)
            return x if x.returncode else r("java", "-cp", ".", "Main")
        x = r("gcc", "-w", name, "-o", "a")
        return x if x.returncode else r("./a")
fails, n = [], 0
for lang, qs in Q.items():
    for i, item in enumerate(qs):
        assert len(set(item["o"])) == 4, item
        for src, exp in item.pop("chk"):
            n += 1
            x = run(lang, src)
            if exp is None:
                if x.returncode == 0: fails.append((lang, i, "devait échouer", x.stdout))
            elif x.returncode or x.stdout.strip() != exp:
                fails.append((lang, i, exp, x.stdout, x.stderr[:300]))
T = {
"python": [O,O,O,O,O,
  M("Quel numéro de ligne contient l’erreur de syntaxe ?", "2", "ligne 2"),
  M("Que manque-t-il devant return ?", "indentation", "une indentation", "l’indentation", "des espaces", "espaces", "tabulation", "une tabulation", "tab"),
  TC("Par quoi remplacer age dans le print ?", "str(age)"),
  TC("Quel appel à range corrige la boucle ?", "range(1,n+1)", "range(n+1)"),
  M("Quel indice provoque l’erreur ?", "3"),
  TC("Quelle instruction ajouter dans la boucle ?", "i+=1", "i=i+1"),
  TC(None, "s[::-1]", "''.join(reversed(s))", '"".join(reversed(s))'),
  TC(None, "n%2==0", "not n%2", "(n%2)==0"),
  TC(None, "d[c]=d.get(c,0)+1"),
  O,O],
"java": [O,O,O,O,O,
  M("Quel caractère manque ?", *SEMI),
  TC("Réécris la valeur \'Ada\' correctement.", '"Ada"', 'String nom="Ada"'),
  M("Quel mot-clé empêche la seconde ligne de compiler ?", "final"),
  TC("Quel opérateur doit remplacer <= ?", "<"),
  TC("Écris l’expression à placer après « m = » pour obtenir 2.5.", "(double)somme/n", "somme/(double)n", "(float)somme/n", "somme/(float)n", "1.0*somme/n", "somme*1.0/n"),
  M("Quelle exception ce code lève-t-il ?", "NullPointerException", "java.lang.NullPointerException"),
  TC(None, "a.equals(b)", "b.equals(a)", "Objects.equals(a,b)"),
  TC(None, "n*fact(n-1)", "fact(n-1)*n"),
  M("Nomme une classe Java qui garde uniquement des valeurs uniques.", "HashSet", "TreeSet", "LinkedHashSet", "Set"),
  O],
"c": [O,O,O,O,O,
  M("Quel caractère manque ?", *SEMI),
  M("Quel caractère manque après l’accolade du struct ?", *SEMI),
  TC("Réécris l’appel à scanf correctement.", 'scanf("%d",&age)'),
  M("Quel mot-clé ajouter devant « int x » pour que x survive à la fonction ?", "static"),
  TC("Quel appel ajouter avant le return final ?", "free(t)"),
  M("Combien d’octets dst doit-il avoir au minimum ?", "8", "8 octets"),
  TC(None, "*a=*b"),
  TC(None, "sizeof t/sizeof t[0]", "sizeof(t)/sizeof(t[0])", "sizeof(t)/sizeof(int)", "sizeof t/sizeof*t", "sizeof(t)/sizeof(*t)", "sizeof t/sizeof(int)"),
  O],
"bash": [O,O,O,O,O,
  S("Réécris la ligne 1 correctement.", 'nom="Ada"', "nom='Ada'", "nom=Ada"),
  S("Réécris la ligne du if correctement.", "if [ $x -eq 1 ]; then", 'if [ "$x" -eq 1 ]; then', "if [[ $x -eq 1 ]]; then", "if [ $x -eq 1 ]", 'if [ "$x" -eq 1 ]'),
  M("Quel mot-clé manque ?", "do"),
  S("Réécris la commande rm correctement.", 'rm "$f"', 'rm "${f}"', 'rm -- "$f"'),
  M("Dans quoi la boucle s’exécute-t-elle, à cause du pipe ?", "sous-shell", "sous shell", "un sous-shell", "subshell", "un subshell"),
  S("Écris la commande et son option à la place de ???", "grep -c error", 'grep -c "error"', "grep -c 'error'"),
  S(None, "chmod +x", "chmod u+x", "chmod a+x", "chmod 755", "chmod 700", "chmod 744", "chmod 775"),
  M("Complète : $? contient le code de …", "retour", "sortie", "code de retour", "code de sortie"),
  S(None, "$#"),
  O],
}
for k in T: T[k] += T2[k]
for lang, qs in Q.items():
    assert len(T[lang]) == len(qs), lang
    for item, (m, iq, a) in zip(qs, T[lang]):
        item.update(m=m, a=a or [item["o"][0]])
        if iq: item["iq"] = iq
json.dump(Q, open("src/code.json", "w"), ensure_ascii=False)
print({k: len(v) for k, v in Q.items()}, "vérifications:", n, "échecs:", fails)
