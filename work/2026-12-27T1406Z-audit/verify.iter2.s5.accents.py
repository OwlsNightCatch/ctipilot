p="verify.iter2.s5.write_claims.py"
s=open(p,encoding="utf-8").read()
pairs=[
("Non e noto il momento in cui e avvenuto","Non è noto il momento in cui è avvenuto"),
("Qilin e avvenuto lo scorso 8 giugno, come notificato alle autorita competenti","Qilin è avvenuto lo scorso 8 giugno, come notificato alle autorità competenti"),
("primarie societa specializzate","primarie società specializzate"),
("Cert Agid ... e invece venuta","Cert Agid ... è invece venuta"),
("a empeche le basculement automatique vers le centre de donnees de secours","a empêché le basculement automatique vers le centre de données de secours"),
("ont ete rediriges vers l'Hopital de la Tour","ont été redirigés vers l'Hôpital de la Tour"),
("21 decembre, a 3h45, les Hopitaux universitaires de Geneve ont rencontre","21 décembre, à 3h45, les Hôpitaux universitaires de Genève ont rencontré"),
("La panne n'etait par consequent pas liee a une cyberattaque. Aucune trace d'activite malveillante externe n'a ete constatee.","La panne n’était par conséquent pas liée à une cyberattaque. Aucune trace d’activité malveillante externe n’a été constatée."),
("\"Aucune trace d'activite malveillante externe n'a ete constatee.\")","\"Aucune trace d’activité malveillante externe n’a été constatée.\")"),
("Il etait sous garantie","Il était sous garantie"),
("qui doit etre remplace, a explique Robert Mardini, directeur general","qui doit être remplacé, a expliqué Robert Mardini, directeur général"),
("49 operations programmees ont du etre reportees ... 23 operations urgentes ont pu etre effectuees malgre la panne","49 opérations programmées ont dû être reportées ... 23 opérations urgentes ont pu être effectuées malgré la panne"),
("La panne a affecte Plexus Sante, la plateforme logistique commune aux HUG et au CHUV, qui depend","La panne a affecté Plexus Santé, la plateforme logistique commune aux HUG et au CHUV, qui dépend"),
("est du a une defaillance d'un composant informatique central, qui a necessite","est dû à une défaillance d’un composant informatique central, qui a nécessité"),
("les systemes ont continue a detecter une activite residuelle","les systèmes ont continué à détecter une activité résiduelle"),
("Les systemes informatiques essentiels ont ete progressivement retablis","Les systèmes informatiques essentiels ont été progressivement rétablis"),
("partie du systeme de stockage de l'un de nos deux centres de donnees en operations, la ou se trouvent les applications de l'hopital","partie du système de stockage de l'un de nos deux centres de données en opérations, là où se trouvent les applications de l'hôpital"),
("n'avait meme plus acces a ses mails et les equipes ont du travailler","n'avait même plus accès à ses mails et les équipes ont dû travailler"),
("Le systeme de gestion charge de la bascule d'un centre de donnees a l'autre voyant toujours de l'activite, la bascule ne s'est donc pas declenchee","Le système de gestion chargé de la bascule d'un centre de données à l'autre voyant toujours de l'activité, la bascule ne s'est donc pas déclenchée"),
("qui depend de l'informatique genevoise. A Lausanne","qui dépend de l'informatique genevoise. À Lausanne"),
("les soins ne sont pas touches","les soins ne sont pas touchés"),
("Un materiel defectueux est a l'origine de la panne qui a touche les Hopitaux universitaires de Geneve","Un «matériel défectueux» est à l'origine de la panne qui a touché les Hôpitaux universitaires de Genève"),
("la bascule ne s'est donc pas declenchee, releve la responsable. Des analyses seront menees pour comprendre ce qui s'est passe.","la bascule ne s'est donc pas déclenchée», relève la responsable. Des analyses seront menées pour comprendre ce qui s'est passé."),
("Bundesamt fur Cybersicherheit (BACS) und der Eidgenossische Datenschutz- und Offentlichkeitsbeauftragte (EDOB) wurden uber","Bundesamt für Cybersicherheit (BACS) und der Eidgenössische Datenschutz- und Öffentlichkeitsbeauftragte (EDÖB) wurden über"),
("Die Angreifer hatten zudem ein Losegeld","Die Angreifer hätten zudem ein Lösegeld"),
("beschranken sich laut Geschaftsleitung","beschränken sich laut Geschäftsleitung"),
("in seiner abschliessenden Mitteilung","in seiner abschliessenden Mitteilung"),
("Wie die Geschaftsleitung","Wie die Geschäftsleitung"),
("The 8 hex seconds digits are given directly by the server's own","The 8 hex “seconds” digits are given directly by the server’s own"),
]
for a,b in pairs:
    n=s.count(a)
    if n==0: print("MISSING:",a[:60])
    s=s.replace(a,b)
open(p,"w",encoding="utf-8").write(s)
