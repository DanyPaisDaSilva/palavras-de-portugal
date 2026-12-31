"""The 11 new summer levels and the 140 autumn levels: id, base (the summer level it returns from, or '' for a new place), short name, title. Order = order in the district."""
SUMMER_NEW = [  # district, place, id, replaces, name, title
 ('aveiro',6,'barra','carnaval','Barra','Praia da Barra'),
 ('coimbra',5,'canoagem','queima','Mondego','Canoagem no Mondego'),
 ('leiria',2,'praia-nazare','nazare','Nazaré','Praia da Nazaré'),
 ('castelo-branco',5,'pego','cerejeiras','Penha Garcia','Praia do Pego, Penha Garcia'),
 ('faro',5,'marinha','sao-vicente','Praia da Marinha','Praia da Marinha'),
 ('madeira',6,'porto-santo','flor','Porto Santo','Praia do Porto Santo'),
 ('acores',6,'biscoitos','imperios','Biscoitos','Piscinas naturais dos Biscoitos'),
 ('vila-real',3,'pedras-salgadas','vindima','Pedras Salgadas','Parque de Pedras Salgadas'),
 ('braganca',3,'azibo','caretos','Azibo','Praia do Azibo'),
 ('guarda',4,'loriga','estrela','Loriga','Praia fluvial de Loriga'),
 ('viseu',6,'ecopista','lazarim','Ecopista','Ecopista do Dão'),
]
A = {  # autumn: district: [(base or '', id, name or None = as in summer, title or None)]
 'vila-real':[('','lagar','Lagar do Douro','Pisa das uvas no Douro'),('chaves',),('mateus',),('fisgas',),('vindima',),('bisalhaes',),('douro',)],
 'braganca':[('braganca',),('mirandela',),('','castanhas','Vinhais','Castanhas de Vinhais'),('azibo',),('pauliteiros',),('douro-internacional',),('rio-de-onor',)],
 'guarda':[('guarda',),('cao',),('queijo',),('loriga',),('almeida',),('zezere',),('','faias','Manteigas','Faias de São Lourenço, Manteigas')],
 'viseu':[('viseu',),('dao',),('','ucanha','Ucanha','Ponte fortificada de Ucanha'),('','macas','Armamar','Maçãs de Armamar'),('ecopista',),('remedios',),('pena-aldeia',)],
 'coimbra':[('figueira',),('santa-clara',),('canoagem',),('fado-coimbra',),('','veados','Serra da Lousã','Veados da Serra da Lousã'),('coimbra',),('lousa',)],
 'leiria':[('batalha',),('vidro',),('praia-nazare',),('caldas',),('berlengas',),('obidos',),('','alcobaca','Alcobaça','Mosteiro de Alcobaça')],
 'lisboa':[('belem',),('nata',),('roca',),('','eletrico','Elétrico 28','Elétrico 28, Lisboa'),('alfama',),('pena',),('','assadas','Castanhas','Castanhas assadas em Lisboa')],
 'santarem':[('almourol',),('campinos',),('','dornes','Dornes','Dornes, à beira do Zêzere'),('castelo-do-bode',),('portas-do-sol',),('tomar',),('','golega','Golegã','Feira do Cavalo, Golegã')],
 'castelo-branco':[('paco',),('adufe',),('pego',),('colchas',),('rodao',),('','miscaros','Alcaide','Míscaros do Alcaide, Fundão'),('monsanto',)],
 'portalegre':[('marvao',),('alter',),('','castelo-de-vide','Castelo de Vide','Castelo de Vide'),('elvas',),('sao-mamede',),('montado',),('','azeitona','Azeitona','Apanha da azeitona, Campo Maior')],
 'evora':[('templo',),('arraiolos',),('almendres',),('estremoz',),('planicie',),('','evoramonte','Évoramonte','Castelo de Évoramonte'),('monsaraz',)],
 'setubal':[('palmela',),('sado',),('azeitao',),('espichel',),('carrasqueira',),('','flamingos','Alcochete','Flamingos do Tejo, Alcochete'),('arrabida',)],
 'beja':[('beja',),('cante',),('mertola',),('sardao',),('talha',),('pulo-do-lobo',),('','porco-preto','Barrancos','Porco preto no montado, Barrancos')],
 'faro':[('piedade',),('chamines',),('ria-formosa',),('cataplana',),('silves',),('','medronho','Monchique','Medronhos de Monchique'),('sao-vicente',)],
 'madeira':[('santana',),('cestos',),('sao-tiago',),('porto-santo',),('levada',),('arieiro',),('','fanal','Fanal','Floresta do Fanal')],
 'acores':[('portas-da-cidade',),('furnas',),('biscoitos',),('angra',),('pico',),('','cagarros','Cagarros','Cagarros dos Açores'),('sete-cidades',)],
 'viana':[('santa-luzia',),('garranos',),('ponte-de-lima',),('moledo',),('agonia','trajes','Trajes','Trajes de Viana do Castelo'),('soajo',),('','desfolhada','Desfolhada','Desfolhada no Minho')],
 'braga':[('galo',),('guimaraes',),('lencos',),('canicada',),('bom-jesus',),('arado',),('','albergaria','Albergaria','Mata da Albergaria, Gerês')],
 'porto':[('clerigos',),('rabelos',),('','caves','Caves de Gaia','Caves do vinho do Porto, Gaia'),('foz',),('senhor-da-pedra',),('ribeira',),('','serralves','Serralves','Parque de Serralves')],
 'aveiro':[('ria',),('costa-nova',),('barra',),('leitao',),('luso',),('','fonte-fria','Fonte Fria','Fonte Fria, Mata do Buçaco'),('bucaco',)],
}
def autumn():
    out=[]
    for d,row in A.items():
        for k,x in enumerate(row,1):
            base=x[0]; i=x[1] if len(x)>1 else base; out.append(dict(district=d,place=k,base=base,id=i+'-outono',name=x[2] if len(x)>2 else None,title=x[3] if len(x)>3 else None))
    return out
if __name__=='__main__':
    a=autumn(); print(len(a),sum(not q['base'] for q in a)); assert len(a)==140 and sum(not q['base'] for q in a)==25 and len({q['id'] for q in a})==140 and all(len(r)==7 for r in A.values())
    old='sao-joao santo-antonio tabuleiros campo-maior sao-mateus'.split(); import json
    S={q['id'] for q in json.load(open('/home/claude/online/palavras-de-portugal/content/levels.json'))}; gone={x[3] for x in SUMMER_NEW}; new={x[2] for x in SUMMER_NEW}
    want=(S-gone|new)-set(old)-{'marinha','pedras-salgadas'}|{'sao-vicente','vindima'}; print(want=={q['base'] for q in a if q['base']}, want^{q['base'] for q in a if q['base']})
