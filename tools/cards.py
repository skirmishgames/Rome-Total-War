# name: (cat, sub, good dice, rough dice, cost(0=upgrade only), specials)
# special: (trigger faces, effect K=kill H=halt, terrain g/r/a, targets)
# target 'Flx' = foot loose/flexible; 'F' any foot; 'c' any close; '!Fs' anything except foot skirmish
LEG=[('S','K','g',['Fclx'])]; CAVR=[('S','K','g',['Flb','Hs'])]; HC=[('S','K','g',['Flsb'])]; HCs=[('S','K','g',['Flsb','Hs'])]
JAV=[('S','K','a',['Fs','E'])]; BAL=[('S','K','g',['c','E','C'])]; ONA=[('S','K','g',['c','Fx','E','C'])]
ELE=[('S','K','g',['!Fs']),('X','K','g',['H','C'])]; FHC=[('S','K','g',['F','H','C'])]; SCU=[('S','K','r',['F','H','E','C'])]
HIGH=[('S','K','g',['F']),('S','K','r',['F','H','E','C'])]; THE=[('S','K','g',['Flsb','Hx'])]; CLX=[('S','K','a',['Fclx'])]
C={
'rome':{'Republican Legionaries':('F','c','YW','W',3,LEG),'Italian Infantry':('F','l','WW','WW',2,[]),'Allied Cavalry':('H','l','Y','WB',3,CAVR),
 'Velites':('F','s','W','WW',1,JAV),'Scorpio':('A','','W','B',1,BAL),'Ballistae':('A','','WB','B',2,BAL),'Onagers':('A','','WW','W',3,ONA),
 'Vet Republican Legionaries':('F','c','YG','WB',0,LEG),'Vet Italian Infantry':('F','l','GW','GW',0,[]),'Vet Allied Cavalry':('H','l','YW','WW',0,CAVR),'Vet Velites':('F','s','WW','GW',0,JAV)},
'marian':{'Imperial Legionaries':('F','c','YW','G',3,LEG),'Imperial Auxiliaries':('F','x','GW','GW',2,[('S','K','r',['F'])]),
 'Auxiliary Archers':('F','b','G','W',2,[('S','K','a',['Hlx','Fb','C'])]),'Legionary Cavalry':('H','l','WW','W',2,CAVR),'Praetorians':('F','c','RW','YW',4,CLX),
 'Praetorian Cavalry':('H','l','YW','WW',3,CAVR),'Velites':('F','s','W','WW',1,JAV),'Scorpio':('A','','W','B',1,BAL),'Ballistae':('A','','WB','B',2,BAL),'Onagers':('A','','WW','W',3,ONA),
 'Vet Imperial Legionaries':('F','c','YG','Y',0,LEG),'Vet Imperial Auxiliaries':('F','x','YW','YW',0,[('S','K','r',['F'])]),'Vet Legionary Cavalry':('H','l','GW','WW',0,CAVR)},
'carthage':{'Libyan Spearmen':('F','c','WW','W',2,[('S','H','g',['Hl','C'])]),'Citizen Spearmen':('F','c','YW','WB',3,[('SX','H','g',['Hcl','C'])]),
 'Hispanic Scutarii':('F','l','Y','Y',3,SCU),'Hispanic Cavalry':('H','l','GW','WB',3,HCs),'Poeni Cavalry':('H','l','YW','WB',4,HCs),'Citizen Cavalry':('H','l','GW','W',3,HC),
 'Numidian Cavalry':('H','s','WW','W',1,[('S','K','g',['s'])]),'Balearic Slingers':('F','s','W','B',1,[]),'Numidian Javelinmen':('F','s','B','W',1,JAV),
 'Sacred Band':('F','c','RW','WW',4,[('SX','H','g',['Hcl','C']),('S','K','g',['Hcl','C'])]),'War Elephants':('E','','Y','G',4,ELE),'Ballistae':('A','','WB','B',3,BAL),'Onagers':('A','','WW','W',4,ONA),
 'Vet Libyan Spearmen':('F','c','GW','W',0,[('S','H','g',['Hl','C'])]),'Vet Citizen Spearmen':('F','c','YG','WW',0,[('SX','H','g',['Hcl','C'])]),'Vet Hispanic Scutarii':('F','l','YW','YW',0,SCU),
 'Vet Citizen Cavalry':('H','l','YW','W',0,HC),'Vet Hispanic Cavalry':('H','l','YW','WW',0,HCs),'Vet War Elephants':('E','','R','Y',0,ELE)},
'greece':{'Hoplites':('F','c','WW','B',2,[('SX','H','g',['H','C'])]),'Illyrian Infantry':('F','l','G','G',2,[]),'Companions':('H','l','YW','WB',4,FHC),'Cretan Archers':('F','s','GW','WB',2,[]),
 'Rhodian Slingers':('F','s','W','B',1,[]),'Thracian Cavalry':('H','s','WW','W',1,[('S','K','g',['Fs'])]),'Agrianian Javelinmen':('F','s','W','WW',1,JAV),'Peltastoi':('F','l','W','G',2,[('S','K','a',['x'])]),
 'Thessalian Cavalry':('H','l','Y','WB',3,THE),'Javelinmen':('F','s','B','W',1,JAV),'Phalangites':('F','c','GG','B',3,[('SX','H','g',['Hcl','C'])]),'War Elephants':('E','','Y','G',4,ELE),
 'Ballistae':('A','','WB','B',2,BAL),'Onagers':('A','','WW','W',3,ONA),'Vet Hoplites':('F','c','GW','W',0,[('SX','H','g',['H','C']),('S','K','g',['Fclx'])]),
 'Vet Phalangites':('F','c','YY','W',0,[('SX','H','g',['Hl','C']),('S','K','g',['Fclx'])]),'Vet Thessalian Cavalry':('H','l','YW','WW',0,THE),'Vet Companions':('H','l','RW','WW',0,FHC)},
'barbarians':{'Lowland Warriors':('F','x','W','W',2,[('S','K','g',['F'])]),'Soldurii':('F','x','R','Y',4,[('S','K','a',['F','H','C'])]),'Chariots':('C','','GW','B',2,[('S','K','g',['Fl'])]),
 'Slingers':('F','s','W','W',1,[]),'Javelinmen':('F','s','B','W',1,JAV),'Highland Warriors':('F','l','W','G',2,HIGH),'Naked Gaesatae':('F','l','Y','GW',3,[('S','K','a',['F'])]),
 'Pony Riders':('H','s','W','B',1,[('S','K','g',['Fs'])]),'Heavy Cavalry':('H','l','G','W',2,HC),'Noble Cavalry':('H','l','Y','W',3,HC),
 'Vet Lowland Warriors':('F','x','GW','GW',0,[('S','K','g',['F'])]),'Vet Highland Warriors':('F','l','GW','YW',0,HIGH),'Vet Chariots':('C','','YW','B',0,[('S','K','g',['Fl'])]),'Vet Heavy Cavalry':('H','l','GW','WB',0,HC)},
}
ARMY={ # printed starting armies: (stars, cards)
'rome':[(4,{'Republican Legionaries':3,'Italian Infantry':2,'Allied Cavalry':1,'Velites':1}),(4,{'Republican Legionaries':3,'Italian Infantry':1,'Allied Cavalry':1,'Velites':1}),(3,{'Republican Legionaries':2}),(3,{'Republican Legionaries':2,'Italian Infantry':1})],
'carthage':[(4,{'Libyan Spearmen':1,'Citizen Spearmen':1,'Hispanic Scutarii':1,'Numidian Cavalry':1,'Poeni Cavalry':1,'Hispanic Cavalry':1}),(3,{'Libyan Spearmen':1,'Citizen Spearmen':1,'Hispanic Scutarii':1,'Numidian Cavalry':1,'Citizen Cavalry':1,'Hispanic Cavalry':1}),(3,{'Libyan Spearmen':1,'Hispanic Scutarii':1,'Numidian Javelinmen':1,'Balearic Slingers':1,'Citizen Cavalry':1}),(2,{'Libyan Spearmen':1,'Numidian Javelinmen':1,'Hispanic Cavalry':1})],
'greece':[(4,{'Hoplites':3,'Illyrian Infantry':1,'Cretan Archers':1,'Rhodian Slingers':1,'Companions':1}),(3,{'Hoplites':2,'Illyrian Infantry':1,'Agrianian Javelinmen':1,'Thracian Cavalry':1,'Companions':1}),(3,{'Hoplites':1,'Peltastoi':1,'Javelinmen':1,'Thessalian Cavalry':1}),(2,{'Hoplites':1,'Peltastoi':1,'Javelinmen':1,'Thessalian Cavalry':1})],
'barbarians':[(4,{'Lowland Warriors':3,'Soldurii':1,'Chariots':1,'Slingers':1}),(3,{'Lowland Warriors':3,'Soldurii':1,'Chariots':1,'Javelinmen':1}),(2,{'Lowland Warriors':4,'Chariots':1}),(2,{'Highland Warriors':4,'Javelinmen':1,'Slingers':1})]}
