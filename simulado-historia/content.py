def discursive(chapter, number, prompt, answer, keywords):
    return {
        "id": f"{chapter}-d{number}",
        "type": "discursive",
        "prompt": prompt,
        "answer": answer,
        "keywords": keywords,
    }


def multiple(chapter, number, prompt, options, answer):
    return {
        "id": f"{chapter}-m{number}",
        "type": "multiple",
        "prompt": prompt,
        "options": options,
        "answer": answer,
    }


CHAPTER_01_QUESTIONS = [
    discursive("01", 1, "Explique por que as cidades italianas foram importantes para o surgimento do Renascimento.", "As cidades italianas reuniam riqueza comercial, burguesia forte, contato mediterraneo e referencias greco-romanas, criando condicoes para financiar artistas e pensadores.", ["cidades italianas", "comercio", "burguesia", "greco-romana", "mediterraneo"]),
    discursive("01", 2, "Relacione a peste bubonica com as transformacoes sociais que favoreceram novas ideias na Europa.", "A peste bubonica abalou a economia feudal, reduziu populacoes, mudou relacoes de trabalho e estimulou novas formas de pensar a saude, a fe e a sociedade.", ["peste", "feudal", "economia", "trabalho", "sociedade"]),
    discursive("01", 3, "Por que a tomada de Constantinopla em 1453 favoreceu o contato com textos classicos?", "Muitos pensadores bizantinos fugiram para a peninsula Italica levando textos da cultura classica preservados no Imperio Bizantino, ampliando o contato com obras antigas.", ["Constantinopla", "bizantinos", "peninsula Italica", "textos classicos", "Imperio Bizantino"]),
    discursive("01", 4, "O que significa afirmar que o Renascimento foi um movimento plural?", "Significa que o Renascimento influenciou varias areas, como arte, literatura, arquitetura, matematica, filosofia e ciencia, assumindo caracteristicas diferentes em cada regiao.", ["plural", "arte", "literatura", "arquitetura", "ciencia"]),
    discursive("01", 5, "Compare a xilogravura com a prensa de tipos moveis de Gutenberg.", "A xilogravura gravava paginas inteiras em madeira; a prensa de tipos moveis usava letras fundidas separadamente, permitindo montar, desmontar e imprimir livros mais rapidamente.", ["xilogravura", "madeira", "Gutenberg", "tipos moveis", "livros"]),
    discursive("01", 6, "Explique a importancia da perspectiva linear para a pintura renascentista.", "A perspectiva linear permitiu criar profundidade, volume e tridimensionalidade, tornando as obras mais realistas e diferentes da estetica medieval.", ["perspectiva linear", "profundidade", "volume", "realismo", "tridimensional"]),
    discursive("01", 7, "Como Thomas More usou A Utopia para criticar a sociedade de seu tempo?", "More imaginou uma republica ideal para criticar problemas observados na Inglaterra, como intolerancia, desigualdades, interesses individuais e mau uso do poder.", ["Thomas More", "Utopia", "republica", "Inglaterra", "critica"]),
    discursive("01", 8, "O que havia de inovador nas obras de William Shakespeare segundo o capitulo?", "Shakespeare escreveu pecas e dramas que problematizavam sentimentos e paixoes humanas, trazendo novas tematicas para o teatro.", ["Shakespeare", "teatro", "dramas", "sentimentos", "paixoes"]),
    discursive("01", 9, "Explique como Dom Quixote satirizava a cultura medieval.", "Cervantes parodiou os romances de cavalaria medievais ao criar um personagem que tenta viver como cavaleiro andante depois de ler muitas dessas historias.", ["Cervantes", "Dom Quixote", "satira", "cavalaria", "medieval"]),
    discursive("01", 10, "Por que Os Lusiadas aparece como exemplo de literatura renascentista portuguesa?", "A obra de Luis de Camoes narra a trajetoria portuguesa na Expansao Maritima europeia, dialogando com o interesse renascentista por feitos humanos e cultura classica.", ["Lusiadas", "Camoes", "Portugal", "Expansao Maritima", "renascentista"]),
    multiple("01", 11, "Qual principio renascentista valorizava a razao como caminho para o conhecimento?", ["Racionalismo", "Teocentrismo", "Vassalagem", "Inquisicao"], "Racionalismo"),
    multiple("01", 12, "No capitulo, cientificismo e apresentado como:", ["uso de observacao, hipoteses e experimentacao", "obediencia exclusiva a tradicao feudal", "rejeicao de toda investigacao", "controle religioso da leitura"], "uso de observacao, hipoteses e experimentacao"),
    multiple("01", 13, "Qual principio colocava o ser humano no centro do debate?", ["Antropocentrismo", "Geocentrismo", "Mercantilismo", "Feudalismo"], "Antropocentrismo"),
    multiple("01", 14, "A prensa de Gutenberg contribuiu principalmente para:", ["ampliar a difusao de livros e ideias", "impedir a circulacao de textos", "eliminar as universidades", "retomar a copia manual exclusiva"], "ampliar a difusao de livros e ideias"),
    multiple("01", 15, "Na regiao dos Paises Baixos, Jan van Eyck destacou-se pela:", ["pintura a oleo", "criacao da Magna Carta", "teoria do direito divino", "Revolucao de Avis"], "pintura a oleo"),
    multiple("01", 16, "A tecnica da perspectiva linear foi desenvolvida no Renascimento por:", ["Filippo Brunelleschi", "Joao Sem-Terra", "Jacques Bossuet", "Henrique VIII"], "Filippo Brunelleschi"),
    multiple("01", 17, "Quem escreveu A Utopia, publicada em 1516?", ["Thomas More", "William Shakespeare", "Miguel de Cervantes", "Luis de Camoes"], "Thomas More"),
    multiple("01", 18, "Dom Quixote de la Mancha foi escrito por:", ["Miguel de Cervantes", "Rafael Sanzio", "Jan van Eyck", "Gutenberg"], "Miguel de Cervantes"),
    multiple("01", 19, "Os Lusiadas, obra ligada a expansao maritima portuguesa, foi escrita por:", ["Luis de Camoes", "Thomas More", "Giordano Bruno", "Carlos Magno"], "Luis de Camoes"),
    multiple("01", 20, "Grande parte dos pensadores e artistas renascentistas inspirou-se principalmente nas culturas:", ["greco-romanas", "viking e saxonica", "moura e asteca", "industrial e operaria"], "greco-romanas"),
]


CHAPTER_02_QUESTIONS = [
    discursive("02", 1, "Explique como o declinio da sociedade feudal favoreceu o surgimento do humanismo.", "O declinio feudal estimulou a vida urbana, o crescimento da burguesia, a circulacao de ideias e novas reflexoes sobre a realidade e a condicao humana.", ["feudal", "urbana", "burguesia", "ideias", "condicao humana"]),
    discursive("02", 2, "Por que conceitos historicos, como humanismo, nao surgem de um dia para o outro?", "Porque conceitos sao formados por processos longos, acontecimentos, debates e transformacoes sociais que alteram lentamente a forma de pensar.", ["conceitos", "processos", "acontecimentos", "transformacoes", "pensar"]),
    discursive("02", 3, "Qual foi a importancia da imprensa para os humanismos?", "A imprensa ampliou o acesso a leitura e a circulacao de informacoes, permitindo que ideias humanistas se difundissem com mais rapidez.", ["imprensa", "leitura", "circulacao", "informacoes", "ideias"]),
    discursive("02", 4, "O que significava inicialmente o termo humanista?", "Inicialmente, humanista designava quem se dedicava aos estudos das humanidades, como filosofia, poesia e matematica, em programas universitarios.", ["humanista", "humanidades", "filosofia", "poesia", "universidades"]),
    discursive("02", 5, "Diferencie teocentrismo e antropocentrismo.", "Teocentrismo coloca Deus no centro da explicacao da realidade; antropocentrismo coloca o ser humano e sua capacidade de acao no centro.", ["teocentrismo", "Deus", "antropocentrismo", "ser humano", "centro"]),
    discursive("02", 6, "Relacione a teoria heliocentrica ao pensamento humanista.", "A teoria heliocentrica valorizava observacao, razao e questionamento de explicacoes tradicionais, aproximando-se da postura humanista critica.", ["heliocentrica", "observacao", "razao", "questionamento", "critica"]),
    discursive("02", 7, "Por que Giordano Bruno entrou em conflito com a Igreja catolica?", "Bruno defendia a teoria heliocentrica e a ideia de um Universo infinito, interpretada pela Igreja como ameaca a doutrina crista tradicional.", ["Giordano Bruno", "heliocentrica", "Universo infinito", "Igreja", "doutrina"]),
    discursive("02", 8, "Como Michelangelo mostra que humanismo e cristianismo podiam se relacionar?", "Michelangelo foi financiado pela Igreja e produziu temas biblicos com valorizacao da forma humana, unindo arte humanista e mensagens cristas.", ["Michelangelo", "Igreja", "Capela Sistina", "forma humana", "cristianismo"]),
    discursive("02", 9, "Explique a ideia de que o humanismo atravessou diferentes periodos historicos.", "O humanismo assumiu formas diferentes em cada epoca, pois mudancas sociais, politicas e culturais alteravam as preocupacoes sobre a humanidade.", ["periodos", "formas diferentes", "mudancas sociais", "politicas", "humanidade"]),
    discursive("02", 10, "Explique do que se trata o humanismo universalista.", "O humanismo universalista defende respeito a figura humana acima de diferencas religiosas, etnicas, culturais e sociais.", ["universalista", "respeito", "figura humana", "diferencas", "humanidade"]),
    multiple("02", 11, "No material, burgo significa:", ["regiao medieval proxima a castelos, fortes e mosteiros", "palacio absolutista frances", "assembleia parlamentar inglesa", "tribunal da Inquisicao"], "regiao medieval proxima a castelos, fortes e mosteiros"),
    multiple("02", 12, "O humanismo estudado no capitulo esta vinculado historicamente ao:", ["Renascimento", "Tratado de Verdun", "Parlamento Modelo", "Edito de Nantes"], "Renascimento"),
    multiple("02", 13, "A teoria heliocentrica defendia que:", ["a Terra e outros planetas giram em torno do Sol", "a Terra e plana e imovel no centro do Universo", "o Sol gira em torno da Terra", "todos os astros sao fixos e sem movimento"], "a Terra e outros planetas giram em torno do Sol"),
    multiple("02", 14, "Segundo o capitulo, os humanistas eram necessariamente ateus?", ["Nao, muitos eram cristaos e dialogavam com temas religiosos", "Sim, todos rejeitavam qualquer religiao", "Sim, todos foram membros do alto clero", "Nao, porque defendiam apenas o feudalismo"], "Nao, muitos eram cristaos e dialogavam com temas religiosos"),
    multiple("02", 15, "O humanismo cristao tratava da uniao entre:", ["principios humanistas e ideais cristaos", "absolutismo e Parlamento", "Reconquista e Inquisicao", "geocentrismo e feudalismo"], "principios humanistas e ideais cristaos"),
    multiple("02", 16, "O humanismo renascentista foi caracterizado como:", ["antropocentrico e ligado ao Renascimento cultural europeu", "teocentrico e contrario a toda arte", "exclusivamente marxista", "um movimento parlamentar ingles"], "antropocentrico e ligado ao Renascimento cultural europeu"),
    multiple("02", 17, "O humanismo positivista e associado a:", ["Augusto Comte", "Joao Sem-Terra", "Isabel de Castela", "Luis XIV"], "Augusto Comte"),
    multiple("02", 18, "O humanismo marxista foi escrito a partir de reflexoes de:", ["Karl Marx", "Gutenberg", "Bossuet", "Carlos Magno"], "Karl Marx"),
    multiple("02", 19, "Qual alternativa se relaciona ao humanismo universalista?", ["respeito a figura humana acima das diversidades", "defesa exclusiva da nobreza feudal", "perseguicao de todos os pensadores", "centralidade obrigatoria da monarquia absoluta"], "respeito a figura humana acima das diversidades"),
    multiple("02", 20, "Sobre o humanismo, e incorreto afirmar que ele:", ["defendia intervencao religiosa em todas as areas da vida humana", "valorizava o saber critico", "defendia a capacidade humana de transformacao", "opunha-se ao teocentrismo dominante"], "defendia intervencao religiosa em todas as areas da vida humana"),
]


CHAPTER_04_QUESTIONS = [
    discursive("04", 1, "Explique o que sao Estados nacionais modernos.", "Sao organismos politico-administrativos com territorio definido, governo proprio, leis, ordenamento juridico e centralizacao do poder.", ["Estado", "territorio", "governo", "leis", "centralizacao"]),
    discursive("04", 2, "Diferencie a organizacao politica feudal da organizacao dos Estados modernos.", "No feudalismo o poder era descentralizado entre nobres e feudos; nos Estados modernos o poder foi concentrado na figura real.", ["feudalismo", "descentralizado", "nobres", "rei", "centralizado"]),
    discursive("04", 3, "Como a burguesia foi beneficiada pela unificacao politica dos Estados modernos?", "A burguesia ganhou mais seguranca, padronizacao de moedas, pesos e medidas, impostos mais organizados e melhores condicoes para o comercio.", ["burguesia", "seguranca", "moedas", "pesos", "comercio"]),
    discursive("04", 4, "O que foi a Guerra de Reconquista?", "Foi o longo processo de conflitos na peninsula Iberica entre reinos cristaos e mouros, relacionado a formacao de Portugal e Espanha.", ["Guerra de Reconquista", "peninsula Iberica", "cristaos", "mouros", "Portugal"]),
    discursive("04", 5, "Como o Condado Portucalense se relaciona com a formacao de Portugal?", "O Condado Portucalense foi um feudo dado a Henrique de Borgonha; seu filho Afonso Henriques tornou-se independente e deu origem a Portugal.", ["Condado Portucalense", "Henrique de Borgonha", "Afonso Henriques", "independente", "Portugal"]),
    discursive("04", 6, "Explique a importancia da Revolucao de Avis para Portugal.", "A Revolucao de Avis consolidou a independencia portuguesa, levou dom Joao I ao trono e fortaleceu a alianca entre rei e burguesia.", ["Revolucao de Avis", "dom Joao I", "independencia", "burguesia", "rei"]),
    discursive("04", 7, "Por que a Espanha medieval era marcada por diferencas internas?", "Porque era formada por reinos independentes, como Aragao, Castela, Granada e Navarra, com linguas, tradicoes, normas e moedas diferentes.", ["Espanha medieval", "reinos independentes", "Aragao", "Castela", "diferencas"]),
    discursive("04", 8, "Qual foi a importancia do casamento de Isabel de Castela e Fernando de Aragao?", "O casamento de 1469 uniu as monarquias de Castela e Aragao, iniciando a incorporacao de outros reinos e a centralizacao espanhola.", ["Isabel", "Fernando", "Castela", "Aragao", "centralizacao"]),
    discursive("04", 9, "Explique por que a Inquisicao servia tambem a objetivos politicos na Espanha.", "A Inquisicao ajudou a construir a unidade crista e a perseguir grupos vistos como ameaca, fortalecendo a autoridade dos reis catolicos.", ["Inquisicao", "unidade crista", "reis catolicos", "perseguicao", "autoridade"]),
    discursive("04", 10, "Relacione a peste bubonica com a emergencia dos Estados modernos.", "A peste enfraqueceu a nobreza feudal, causou crises no trabalho e no campo e abriu espaco para reis centralizarem poder com apoio de novos grupos sociais.", ["peste", "nobreza", "trabalho", "reis", "centralizar"]),
    multiple("04", 11, "Qual peninsula foi fundamental para a formacao de Portugal e Espanha?", ["Iberica", "Italica", "Balcanica", "Escandinava"], "Iberica"),
    multiple("04", 12, "Uma mudanca associada aos Estados modernos foi:", ["unificacao de pesos e medidas", "fim das moedas nacionais", "retorno ao poder dos feudos", "ausencia de impostos"], "unificacao de pesos e medidas"),
    multiple("04", 13, "Segundo o capitulo, o primeiro Estado moderno europeu formado foi:", ["Portugal", "Franca", "Inglaterra", "Italia"], "Portugal"),
    multiple("04", 14, "A crise sucessoria portuguesa de 1383 ocorreu apos a morte de:", ["dom Fernando", "dom Joao I", "Carlos I", "Afonso VI"], "dom Fernando"),
    multiple("04", 15, "A batalha que consolidou a vitoria de dom Joao I na Revolucao de Avis foi:", ["Batalha de Aljubarrota", "Guerra dos Baroes", "Massacre de Sao Bartolomeu", "Guerra dos Cem Anos"], "Batalha de Aljubarrota"),
    multiple("04", 16, "A formacao da Espanha se baseou fortemente na ideia de:", ["unidade da fe", "divisao religiosa", "descentralizacao feudal", "monarquia parlamentar"], "unidade da fe"),
    multiple("04", 17, "A unificacao espanhola de 1492 envolveu a expulsao de qual grupo?", ["muculmanos", "francos", "normandos", "carolingios"], "muculmanos"),
    multiple("04", 18, "Em 1516, Carlos I inaugurou na Espanha a dinastia dos:", ["Habsburgos", "Plantagenetas", "Merovingios", "Valois"], "Habsburgos"),
    multiple("04", 19, "Que instituicoes deram caracteristicas ao Estado moderno segundo as atividades?", ["justica real e moeda real", "feudo autonomo e moeda nobre", "tribunal romano e voto universal", "claustro religioso e burgo isolado"], "justica real e moeda real"),
    multiple("04", 20, "Na formacao dos Estados modernos, a figura que concentrou poderes politico, juridico e religioso foi:", ["o rei", "o servo", "o vassalo rural", "o artesao urbano"], "o rei"),
]


CHAPTER_05_QUESTIONS = [
    discursive("05", 1, "Explique a origem historica da monarquia francesa a partir da Galia.", "A monarquia francesa se formou por seculos de interacoes entre povos da Galia, incluindo gauleses, romanos e francos.", ["Galia", "gauleses", "romanos", "francos", "monarquia"]),
    discursive("05", 2, "Qual foi a importancia da conversao de Clovis ao catolicismo?", "A conversao de Clovis fortaleceu sua legitimidade e a alianca com a Igreja catolica, ajudando na protecao do territorio e na influencia politica.", ["Clovis", "catolicismo", "Igreja", "legitimidade", "territorio"]),
    discursive("05", 3, "Relacione Pepino, o Breve, Carlos Magno e a Igreja catolica.", "Pepino ampliou o vinculo com o catolicismo e Carlos Magno foi coroado imperador pelo papa, reforcando a relacao entre poder franco e Igreja.", ["Pepino", "Carlos Magno", "Igreja", "papa", "imperador"]),
    discursive("05", 4, "Explique o regime de vassalagem estabelecido por Carlos Magno.", "No regime de vassalagem, o rei doava terras a nobres que, em troca, deviam fidelidade e apoio ao poder real.", ["vassalagem", "terras", "nobres", "fidelidade", "rei"]),
    discursive("05", 5, "O que foi o Tratado de Verdun de 843?", "Foi o acordo que dividiu o Imperio Carolingio entre os tres filhos de Luis I, contribuindo para a fragmentacao territorial.", ["Tratado de Verdun", "843", "Imperio Carolingio", "Luis I", "fragmentacao"]),
    discursive("05", 6, "Como a Guerra dos Cem Anos contribuiu para a unidade francesa?", "A guerra fortaleceu vinculos entre vassalos, unificou exercitos contra os ingleses e aumentou o poder do rei frances.", ["Guerra dos Cem Anos", "unidade", "vassalos", "ingleses", "rei"]),
    discursive("05", 7, "Defina absolutismo segundo o capitulo.", "Absolutismo e o modelo politico em que o rei detem poder absoluto para governar, administrar e mediar conflitos, sem ser questionado pelos suditos.", ["absolutismo", "rei", "poder absoluto", "governar", "suditos"]),
    discursive("05", 8, "Qual foi o papel de Carlos VII na militarizacao do reino frances?", "Carlos VII criou a talha real para financiar exercito profissional, soldados e artilharia, fortalecendo o poder real diante da nobreza.", ["Carlos VII", "talha real", "exercito", "artilharia", "poder real"]),
    discursive("05", 9, "Explique no que consistiu a Concordata de Bolonha.", "A Concordata de Bolonha foi o acordo de 1516 que deu ao rei frances o direito de indicar membros da alta hierarquia eclesiastica.", ["Concordata de Bolonha", "1516", "rei frances", "hierarquia eclesiastica", "Igreja"]),
    discursive("05", 10, "Explique o significado politico da frase O Estado sou eu, atribuida a Luis XIV.", "A frase expressa a ideia absolutista de concentracao do poder na pessoa do rei, que simbolizava o Estado e comandava a administracao.", ["Luis XIV", "Estado", "rei", "absolutismo", "concentracao"]),
    multiple("05", 11, "Quem foi coroado imperador do Sacro Imperio Romano-Germanico no ano 800?", ["Carlos Magno", "Joao Sem-Terra", "Guilherme, o Conquistador", "Carlos I"], "Carlos Magno"),
    multiple("05", 12, "O rei conhecido como Rei Sol foi:", ["Luis XIV", "Luis IX", "Clovis", "Pepino, o Breve"], "Luis XIV"),
    multiple("05", 13, "O Edito de Nantes tinha como objetivo principal:", ["por fim aos conflitos entre catolicos e protestantes", "criar a Magna Carta", "dividir o Imperio Carolingio", "unificar Castela e Aragao"], "por fim aos conflitos entre catolicos e protestantes"),
    multiple("05", 14, "O cardeal Richelieu fortaleceu a monarquia francesa por meio de:", ["limitacao da nobreza e ampliacao da burocracia real", "fim do poder real", "defesa da autonomia feudal", "criacao do Parlamento Modelo"], "limitacao da nobreza e ampliacao da burocracia real"),
    multiple("05", 15, "A teoria do direito divino dos reis foi formulada por:", ["Jacques Bossuet", "Gutenberg", "Eduardo I", "Thomas More"], "Jacques Bossuet"),
    multiple("05", 16, "A Noite de Sao Bartolomeu foi um massacre relacionado a conflitos entre:", ["catolicos e protestantes", "ingleses e normandos", "burgueses e mouros", "romanos e gauleses"], "catolicos e protestantes"),
    multiple("05", 17, "A revogacao do Edito de Nantes por Luis XIV provocou:", ["fuga de muitos huguenotes da Franca", "criacao do Tratado de Verdun", "assinatura da Magna Carta", "fim da dinastia carolingia"], "fuga de muitos huguenotes da Franca"),
    multiple("05", 18, "Luis IX foi canonizado e ficou conhecido como:", ["Sao Luis", "Rei Sol", "Joao Sem-Terra", "Carlos, o Calvo"], "Sao Luis"),
    multiple("05", 19, "Qual alternativa nao caracteriza o absolutismo?", ["representatividade por voto", "centralizacao administrativa", "direito divino", "poder de legislar, executar e julgar no rei"], "representatividade por voto"),
    multiple("05", 20, "O Tratado de Paris de 1259 esta ligado ao governo de:", ["Luis IX", "Luis XIV", "Carlos VII", "Richelieu"], "Luis IX"),
]


CHAPTER_06_QUESTIONS = [
    discursive("06", 1, "Explique como a conquista normanda de 1066 influenciou a monarquia inglesa.", "Com Guilherme, o Conquistador, a Inglaterra ficou sob dominio normando, vinculada a coroa francesa e comandada por baroes.", ["1066", "Guilherme", "Normandia", "Franca", "baroes"]),
    discursive("06", 2, "Qual foi a importancia de Henrique II e da dinastia plantageneta?", "Henrique II iniciou a centralizacao politica inglesa no seculo XII, consolidando a dinastia plantageneta no trono.", ["Henrique II", "plantageneta", "centralizacao", "seculo XII", "trono"]),
    discursive("06", 3, "Explique por que Joao Sem-Terra enfrentou forte oposicao dos baroes.", "Joao Sem-Terra sofreu derrotas, conflitos com Franca e papado e aumentou impostos, levando baroes a limitarem seu poder.", ["Joao Sem-Terra", "baroes", "derrotas", "impostos", "poder"]),
    discursive("06", 4, "De maneira geral, qual era a finalidade da Magna Carta de 1215?", "A Magna Carta limitava o poder do rei, especialmente na criacao de impostos, exigindo aprovacao do Grande Conselho.", ["Magna Carta", "1215", "limitar", "impostos", "Grande Conselho"]),
    discursive("06", 5, "Explique a importancia do artigo 61 da Magna Carta.", "O artigo 61 garantia ao Grande Conselho o direito de monitorar o rei para preservar as determinacoes da Magna Carta.", ["artigo 61", "Grande Conselho", "monitorar", "rei", "Magna Carta"]),
    discursive("06", 6, "O que foram as Guerras dos Baroes?", "Foram conflitos entre grupos da nobreza e o monarca ingles, ligados a resistencia contra abusos reais e impostos.", ["Guerras dos Baroes", "nobreza", "monarca", "impostos", "resistencia"]),
    discursive("06", 7, "Explique o que foi o Parlamento Modelo de 1295.", "Foi a assembleia criada por Eduardo I com membros da nobreza, do clero, da cavalaria e comerciantes, ampliando a representacao politica.", ["Parlamento Modelo", "1295", "Eduardo I", "nobreza", "comerciantes"]),
    discursive("06", 8, "Diferencie Camara dos Lordes e Camara dos Comuns.", "A Camara dos Lordes reunia a parte superior do Parlamento, com baroes e clero; a Camara dos Comuns reunia cavalaria e comerciantes.", ["Lordes", "Comuns", "baroes", "clero", "comerciantes"]),
    discursive("06", 9, "Por que a implementacao de uma monarquia absolutista na Inglaterra era temida?", "Porque a concentracao de poderes nas maos do rei ameacava interesses do Parlamento e dos baroes, reduzindo sua participacao politica.", ["absolutista", "Inglaterra", "Parlamento", "baroes", "poder"]),
    discursive("06", 10, "Explique a relacao entre Henrique VIII e o anglicanismo.", "Henrique VIII rompeu com a Igreja catolica e tornou o anglicanismo a religiao oficial da Inglaterra, assumindo autoridade religiosa.", ["Henrique VIII", "Igreja catolica", "anglicanismo", "religiao oficial", "autoridade"]),
    multiple("06", 11, "Quem ocupou a Inglaterra em 1066?", ["Guilherme, o Conquistador", "Carlos Magno", "Luis XIV", "Clovis"], "Guilherme, o Conquistador"),
    multiple("06", 12, "Quem assinou a Magna Carta em 1215?", ["Joao Sem-Terra", "Ricardo Coracao de Leao", "Eduardo I", "Carlos I"], "Joao Sem-Terra"),
    multiple("06", 13, "A Magna Carta determinou que novos impostos deveriam ser aprovados pelo:", ["Grande Conselho", "Tribunal da Inquisicao", "Sacro Imperio", "Conselho de Trento"], "Grande Conselho"),
    multiple("06", 14, "O Parlamento Modelo foi criado em 1295 por:", ["Eduardo I", "Henrique VIII", "Jaime I", "Oliver Cromwell"], "Eduardo I"),
    multiple("06", 15, "A Revolucao Puritana ocorreu entre:", ["1640 e 1648", "1215 e 1217", "1337 e 1453", "1516 e 1517"], "1640 e 1648"),
    multiple("06", 16, "O lider parlamentarista que depos Carlos I foi:", ["Oliver Cromwell", "Bossuet", "Richelieu", "Fernando de Aragao"], "Oliver Cromwell"),
    multiple("06", 17, "O rei executado em praca publica durante a Revolucao Puritana foi:", ["Carlos I", "Carlos II", "Henrique III", "Eduardo I"], "Carlos I"),
    multiple("06", 18, "A filha legitima de Henrique VIII que assumiu o trono em 1558 foi:", ["Elizabeth I", "Maria Teresa", "Isabel de Castela", "Ana da Austria"], "Elizabeth I"),
    multiple("06", 19, "Jaime I chegou ao trono ingles vindo do reino da:", ["Escocia", "Franca", "Espanha", "Portugal"], "Escocia"),
    multiple("06", 20, "Uma caracteristica central da monarquia inglesa estudada no capitulo foi:", ["regulacao do poder do rei pelo Parlamento", "ausencia total de conflitos", "poder absoluto aceito sem resistencia", "submissao aos reis catolicos espanhois"], "regulacao do poder do rei pelo Parlamento"),
]


STUDY_GUIDES = {
    "01": [
        {
            "title": "Contexto do Renascimento",
            "items": [
                "No seculo XIV, a Europa feudal passava por transformacoes economicas e sociais, com crescimento agricola, comercio e centros urbanos.",
                "A peste bubonica de 1348 abalou a economia, a vida cotidiana, o trabalho, a fe e a forma de pensar a saude e a sociedade.",
                "Comerciantes e burgueses enriqueceram em cidades urbanas e passaram a financiar artistas, estudiosos e novas ideias.",
                "O Renascimento nasceu na peninsula Italica e depois se espalhou por outras regioes da Europa.",
            ],
        },
        {
            "title": "Por que a Italia foi importante",
            "items": [
                "As cidades italianas tinham riqueza comercial, burguesia ativa e forte contato com rotas do mar Mediterraneo.",
                "A proximidade com Roma e com referencias da Antiguidade favoreceu o contato com a cultura greco-romana.",
                "A partir de 1453, com a tomada de Constantinopla, pensadores bizantinos levaram textos classicos para a peninsula Italica.",
                "Essas condicoes ajudaram a transformar cidades italianas no berco do Renascimento.",
            ],
        },
        {
            "title": "Tres pilares do pensamento renascentista",
            "items": [
                "Racionalismo: valorizacao da razao como forma de chegar ao conhecimento.",
                "Cientificismo: observacao, questionamento, critica, hipoteses, experimentacao e conclusoes.",
                "Antropocentrismo: ser humano, seus interesses e seu desenvolvimento no centro do debate.",
                "Essas ideias romperam com muitos valores medievais sem simplesmente copiar a Antiguidade.",
            ],
        },
        {
            "title": "Arte, tecnicas e imprensa",
            "items": [
                "O Renascimento foi plural: influenciou arte, literatura, arquitetura, matematica, filosofia e ciencia.",
                "A xilogravura usava paginas gravadas em madeira; a prensa de Gutenberg usava tipos moveis e acelerou a impressao.",
                "Nos Paises Baixos, Jan van Eyck se destacou pela tinta a oleo, que favoreceu cores, precisao e realismo.",
                "A perspectiva linear, associada a Brunelleschi, criou profundidade, volume e realismo nas pinturas.",
            ],
        },
        {
            "title": "Autores e obras para lembrar",
            "items": [
                "Thomas More escreveu A Utopia, imaginando uma republica ideal para criticar problemas da Inglaterra.",
                "William Shakespeare escreveu pecas e dramas sobre sentimentos e paixoes humanas.",
                "Miguel de Cervantes escreveu Dom Quixote, satirizando romances de cavalaria medievais.",
                "Luis de Camoes escreveu Os Lusiadas, narrando a trajetoria portuguesa na Expansao Maritima.",
            ],
        },
    ],
    "02": [
        {
            "title": "Nocao de humanidade",
            "items": [
                "A ideia de humanidade foi construida historicamente e hoje se relaciona a direitos, igualdade e valorizacao da vida.",
                "Conceitos historicos nao surgem de repente; eles se formam por processos longos e transformacoes sociais.",
                "A pandemia de peste negra ajudou muitos europeus a criticar praticas e prioridades da sociedade medieval.",
                "A valorizacao da humanidade abriu espaco para questionar preconceitos, desigualdades e formas antigas de poder.",
            ],
        },
        {
            "title": "Bases do humanismo",
            "items": [
                "Entre os seculos XIV e XV, a transicao da Idade Media para a Moderna trouxe urbanizacao e crescimento da burguesia.",
                "A imprensa ampliou o acesso a leitura e a circulacao de informacoes.",
                "Inicialmente, humanista era quem estudava humanidades, como filosofia, poesia e matematica.",
                "O humanismo ficou vinculado ao Renascimento e a novas reflexoes sobre a condicao humana.",
            ],
        },
        {
            "title": "Nova visao de mundo",
            "items": [
                "Teocentrismo significa centralidade do divino; antropocentrismo significa centralidade do ser humano.",
                "Os humanistas defendiam a capacidade humana de conhecer e transformar a natureza.",
                "A ciencia e a razao ganharam importancia para explicar a humanidade e o mundo natural.",
                "A teoria heliocentrica afirmava que a Terra e outros planetas giram em torno do Sol.",
            ],
        },
        {
            "title": "Humanismo e Igreja",
            "items": [
                "Os humanistas nao eram necessariamente ateus; muitos eram cristaos.",
                "Giordano Bruno defendeu ideias heliocentricas e um Universo infinito, entrando em conflito com a Igreja.",
                "Michelangelo mostra a relacao entre humanismo e cristianismo ao representar temas biblicos com valorizacao da forma humana.",
                "A Igreja tambem patrocinou artistas humanistas, especialmente em obras religiosas.",
            ],
        },
        {
            "title": "Evolucao dos humanismos",
            "items": [
                "Humanismo cristao: une principios humanistas e ideais cristaos.",
                "Humanismo renascentista: antropocentrico e ligado ao Renascimento cultural europeu.",
                "Humanismo positivista: associado a Augusto Comte e a humanidade como referencia abstrata.",
                "Humanismo marxista: ligado a Karl Marx e ao trabalho como transformacao da natureza.",
                "Humanismo universalista: respeito a figura humana acima das diversidades religiosas, etnicas e culturais.",
            ],
        },
    ],
    "03": [
        {
            "title": "Capitulo pendente",
            "items": [
                "O diretorio Capitulo-03 nao foi encontrado no material anexado.",
                "Quando as imagens forem adicionadas, o guia e as 20 questoes poderao ser gerados para este capitulo.",
            ],
        }
    ],
    "04": [
        {
            "title": "O que sao Estados modernos",
            "items": [
                "Estado moderno e uma organizacao politico-administrativa com territorio definido, governo, leis e funcionamento proprio.",
                "Na transicao para a Modernidade, o poder descentralizado do feudalismo foi substituido pela centralizacao real.",
                "Os reis buscaram concentrar poderes politico, juridico e religioso.",
                "Mudancas praticas incluiram moedas nacionais, pesos e medidas, impostos unificados e exercitos permanentes.",
            ],
        },
        {
            "title": "Crise feudal e fortalecimento dos reis",
            "items": [
                "A peste bubonica reduziu a populacao, afetou o trabalho no campo e enfraqueceu parte da nobreza feudal.",
                "Camponeses resistiram a maiores impostos e a mais trabalho, gerando revoltas e abandono de feudos.",
                "Reis se aliaram a burguesia para obter recursos, unificar territorios e fortalecer fronteiras.",
                "A burguesia foi beneficiada por mais seguranca, padronizacao e melhores condicoes comerciais.",
            ],
        },
        {
            "title": "Portugal e a Reconquista",
            "items": [
                "A Guerra de Reconquista foi o conflito entre reinos cristaos e mouros na peninsula Iberica.",
                "O Condado Portucalense foi dado a Henrique de Borgonha; Afonso Henriques tornou-o independente, dando origem a Portugal.",
                "A Revolucao de Avis consolidou dom Joao I no trono apos a crise sucessoria de 1383.",
                "A Batalha de Aljubarrota fortaleceu a independencia portuguesa e a alianca entre rei e burguesia.",
            ],
        },
        {
            "title": "Espanha e unidade da fe",
            "items": [
                "A Espanha medieval era formada por reinos independentes, como Castela, Aragao, Granada e Navarra.",
                "O casamento de Isabel de Castela e Fernando de Aragao, em 1469, iniciou a unificacao politica.",
                "Em 1492, os muculmanos foram expulsos da Espanha, reforcando a unidade crista.",
                "A Inquisicao perseguiu muculmanos e cristaos-novos, servindo tambem a objetivos politicos dos reis catolicos.",
            ],
        },
        {
            "title": "Ideias que ajudam nas questoes",
            "items": [
                "Justica real e moeda real substituem poderes locais e moedas variadas dos nobres feudais.",
                "Portugal e Espanha se consolidaram na peninsula Iberica por processos ligados a Reconquista.",
                "A formacao espanhola combinou monarquia, nobreza fundiaria e Igreja catolica.",
                "A formacao dos Estados modernos nasceu de causas economicas, politicas, religiosas e sociais.",
            ],
        },
    ],
    "05": [
        {
            "title": "Origem da monarquia francesa",
            "items": [
                "A monarquia francesa resultou de seculos de interacoes entre gauleses, romanos e francos.",
                "Clovis, rei franco merovingio, unificou tribos francas e se converteu ao catolicismo.",
                "A conversao de Clovis aproximou o poder franco da Igreja catolica e fortaleceu a legitimidade real.",
                "Pepino, o Breve, ampliou os vinculos com a Igreja; Carlos Magno foi coroado imperador em 800.",
            ],
        },
        {
            "title": "Fragmentacao e reunificacao",
            "items": [
                "Carlos Magno fortaleceu a vassalagem: nobres recebiam terras e deviam fidelidade ao rei.",
                "O Tratado de Verdun, em 843, dividiu o Imperio Carolingio entre os herdeiros de Luis I.",
                "A fragmentacao e as invasoes fortaleceram poderes locais e ajudaram no surgimento das sociedades feudais.",
                "A Guerra dos Cem Anos fortaleceu a unidade francesa e o poder do rei contra ingleses e grandes nobres.",
            ],
        },
        {
            "title": "Absolutismo frances",
            "items": [
                "Absolutismo e o modelo em que o rei detem poder absoluto e nao deve ser questionado pelos suditos.",
                "Carlos VII criou a talha real para financiar exercito profissional, soldados e artilharia.",
                "A Casa de Valois reforcou a militarizacao, a arrecadacao de impostos e a neutralizacao da nobreza.",
                "Luis XIV simbolizou a monarquia absolutista e e associado a frase O Estado sou eu.",
            ],
        },
        {
            "title": "Igreja, conflitos e governo",
            "items": [
                "A Concordata de Bolonha, em 1516, permitiu ao rei frances indicar membros da alta hierarquia eclesiastica.",
                "O Massacre da Noite de Sao Bartolomeu envolveu conflitos entre catolicos e protestantes.",
                "O Edito de Nantes buscou encerrar conflitos religiosos; sua revogacao levou muitos huguenotes a fugir.",
                "Richelieu limitou a nobreza, ampliou a burocracia real e defendeu a razao de Estado.",
            ],
        },
        {
            "title": "Direito divino e simbolos",
            "items": [
                "Bossuet defendeu a teoria do direito divino: reis governam por vontade de Deus.",
                "Luis IX, depois canonizado como Sao Luis, reforca a ligacao entre monarquia francesa e Igreja.",
                "Versalhes representa luxo, corte, controle da nobreza e centralidade do poder real.",
                "Uma questao sobre absolutismo costuma cobrar centralizacao, direito divino e poder concentrado no rei.",
            ],
        },
    ],
    "06": [
        {
            "title": "Formacao da monarquia inglesa",
            "items": [
                "A monarquia inglesa se formou por interacoes entre celtas, francos e povos do norte da Europa.",
                "Em 1066, Guilherme, o Conquistador, ocupou a Inglaterra e vinculou o reino a dinamicas francesas.",
                "Henrique II, da dinastia plantageneta, iniciou a centralizacao politica no seculo XII.",
                "Ricardo Coracao de Leao se ausentou por guerras e cruzadas, enfraquecendo a autoridade real.",
            ],
        },
        {
            "title": "Joao Sem-Terra e Magna Carta",
            "items": [
                "Joao Sem-Terra enfrentou derrotas, conflitos com a Franca, disputas com o papado e resistencia dos baroes.",
                "A Magna Carta de 1215 limitou o poder do rei, especialmente sobre a criacao de impostos.",
                "Novos impostos dependiam de aprovacao do Grande Conselho.",
                "O artigo 61 permitia ao Grande Conselho monitorar o rei para garantir o cumprimento da Magna Carta.",
            ],
        },
        {
            "title": "Guerras dos Baroes e Parlamento",
            "items": [
                "As Guerras dos Baroes expressaram conflitos entre nobreza e monarquia inglesa.",
                "O aumento de impostos e as guerras com a Franca prejudicaram nobres, camponeses e comerciantes.",
                "Em 1295, Eduardo I criou o Parlamento Modelo.",
                "O Parlamento Modelo reuniu nobreza, clero, cavalaria e comerciantes; depois surgiram Camara dos Lordes e Camara dos Comuns.",
            ],
        },
        {
            "title": "Absolutismo e anglicanismo",
            "items": [
                "Entre os seculos XIV e XVI, houve tentativas de fortalecimento monarquico na Inglaterra.",
                "O absolutismo ingles era temido por Parlamento e baroes porque concentrava poderes no rei.",
                "Henrique VIII rompeu com a Igreja catolica e tornou o anglicanismo a religiao oficial da Inglaterra.",
                "Elizabeth I assumiu em 1558 e marcou o periodo elisabetano, associado tambem a Shakespeare.",
            ],
        },
        {
            "title": "Revolucao Puritana",
            "items": [
                "Jaime I tentou unir os parlamentos ingles e escoces, mas encontrou resistencia.",
                "Carlos I intensificou conflitos com o Parlamento e aproximou-se do catolicismo, aumentando suspeitas.",
                "A Revolucao Puritana ocorreu entre 1640 e 1648 e opos defensores da monarquia e do Parlamento.",
                "Oliver Cromwell liderou o movimento parlamentarista que depos Carlos I; depois houve restauracao monarquica com Carlos II.",
            ],
        },
    ],
}


CONTENT = {
    "chapters": [
        {
            "id": "01",
            "title": "O Renascimento europeu",
            "available": True,
            "summary": (
                "O capitulo apresenta o Renascimento como um movimento surgido na peninsula Italica "
                "em meio as transformacoes do fim da Idade Media. A peste bubonica, o crescimento urbano, "
                "a riqueza comercial, a recuperacao de textos classicos, a imprensa e a valorizacao da razao "
                "favoreceram novas tecnicas artisticas, cientificas, filosoficas e literarias."
            ),
            "concepts": [
                {"term": "Renascimento", "text": "Movimento cultural e intelectual que releu a cultura greco-romana e produziu novas formas de arte, ciencia e pensamento."},
                {"term": "Racionalismo", "text": "Valorizacao da razao como caminho para produzir conhecimento valido."},
                {"term": "Cientificismo", "text": "Uso de observacao, questionamento, hipoteses, experimentacoes e conclusoes."},
                {"term": "Antropocentrismo", "text": "Defesa de que o ser humano e seus interesses devem estar no centro do debate."},
                {"term": "Imprensa", "text": "A prensa de tipos moveis ampliou a circulacao de livros e ideias."},
            ],
            "images": [
                "historia/Capitulo-01/01-01.jpeg",
                "historia/Capitulo-01/01-02.jpeg",
                "historia/Capitulo-01/01-03.jpeg",
                "historia/Capitulo-01/01-04.jpeg",
            ],
            "questions": CHAPTER_01_QUESTIONS,
        },
        {
            "id": "02",
            "title": "Humanismos",
            "available": True,
            "summary": (
                "O capitulo discute a construcao historica da nocao de humanidade e os humanismos. "
                "Mostra como o declinio feudal, a urbanizacao, a imprensa, a critica ao teocentrismo, "
                "o antropocentrismo, a ciencia e as relacoes com a Igreja catolica produziram novas formas "
                "de compreender a condicao humana."
            ),
            "concepts": [
                {"term": "Humanismo", "text": "Movimento intelectual que estudou e valorizou a condicao humana em diferentes epocas."},
                {"term": "Antropocentrismo", "text": "Visao que coloca o ser humano no centro da interpretacao do mundo."},
                {"term": "Teocentrismo", "text": "Visao medieval que colocava Deus no centro da explicacao da realidade."},
                {"term": "Heliocentrismo", "text": "Teoria segundo a qual a Terra e outros planetas giram em torno do Sol."},
                {"term": "Humanismos historicos", "text": "Cristao, renascentista, positivista, marxista e universalista."},
            ],
            "images": [
                "historia/Capitulo-02/02-01.jpeg",
                "historia/Capitulo-02/02-02.jpeg",
                "historia/Capitulo-02/02-03.jpeg",
                "historia/Capitulo-02/02-04.jpeg",
                "historia/Capitulo-02/02-05.jpeg",
                "historia/Capitulo-02/02-06.jpeg",
                "historia/Capitulo-02/02-07.jpeg",
            ],
            "questions": CHAPTER_02_QUESTIONS,
        },
        {
            "id": "03",
            "title": "Material nao localizado",
            "available": False,
            "summary": "O diretorio `Capitulo-03` nao foi encontrado em `treinamento/7serie/materia/historia`.",
            "concepts": [
                {"term": "Pendente", "text": "Inclua a pasta `Capitulo-03` com as imagens do capitulo para habilitar o resumo e as 20 questoes."}
            ],
            "images": [],
            "questions": [],
        },
        {
            "id": "04",
            "title": "A formacao dos Estados modernos: monarquias ibericas",
            "available": True,
            "summary": (
                "O capitulo explica o surgimento dos Estados nacionais modernos na transicao para a Modernidade. "
                "A crise feudal, a peste, o fortalecimento das cidades, a alianca entre reis e burguesia, "
                "a Guerra de Reconquista, a Revolucao de Avis e a unificacao espanhola aparecem como fatores "
                "centrais da formacao de Portugal e Espanha."
            ),
            "concepts": [
                {"term": "Estado nacional moderno", "text": "Organizacao politica com territorio, governo proprio, leis e administracao centralizada."},
                {"term": "Centralizacao politica", "text": "Concentracao do poder nas maos do rei e reducao da autonomia feudal."},
                {"term": "Guerra de Reconquista", "text": "Processo de conflitos entre reinos cristaos e mouros na peninsula Iberica."},
                {"term": "Revolucao de Avis", "text": "Processo que consolidou dom Joao I e a alianca entre rei e burguesia em Portugal."},
                {"term": "Unidade da fe", "text": "Base politica e religiosa usada pelos reis catolicos na formacao espanhola."},
            ],
            "images": [
                "historia/Capitulo-04/04-01.jpeg",
                "historia/Capitulo-04/04-02.jpeg",
                "historia/Capitulo-04/04-03.jpeg",
                "historia/Capitulo-04/04-04.jpeg",
                "historia/Capitulo-04/04-05.jpeg",
                "historia/Capitulo-04/04-06.jpeg",
            ],
            "questions": CHAPTER_04_QUESTIONS,
        },
        {
            "id": "05",
            "title": "A formacao dos Estados modernos: a monarquia francesa",
            "available": True,
            "summary": (
                "O capitulo aborda a formacao da monarquia francesa desde gauleses, romanos e francos "
                "ate o absolutismo. Destaca Clovis, Pepino, Carlos Magno, o Tratado de Verdun, a Guerra "
                "dos Cem Anos, Carlos VII, a Concordata de Bolonha, Richelieu, Mazarin, Luis XIV, Bossuet "
                "e o papel da Igreja catolica na legitimacao do poder real."
            ),
            "concepts": [
                {"term": "Francos", "text": "Grupo central para a formacao historica da Franca."},
                {"term": "Carlos Magno", "text": "Governante carolingio coroado imperador em 800."},
                {"term": "Absolutismo", "text": "Modelo em que o rei concentra poderes politicos, juridicos e administrativos."},
                {"term": "Direito divino", "text": "Teoria segundo a qual o rei governa por vontade de Deus."},
                {"term": "Luis XIV", "text": "Rei associado a consolidacao do absolutismo frances e ao simbolo de Versalhes."},
            ],
            "images": [
                "historia/Capitulo-05/05-01.jpeg",
                "historia/Capitulo-05/05-02.jpeg",
                "historia/Capitulo-05/05-03.jpeg",
                "historia/Capitulo-05/05-04.jpeg",
                "historia/Capitulo-05/05-05.jpeg",
                "historia/Capitulo-05/05-06.jpeg",
                "historia/Capitulo-05/05-07.jpeg",
                "historia/Capitulo-05/05-08.jpeg",
            ],
            "questions": CHAPTER_05_QUESTIONS,
        },
        {
            "id": "06",
            "title": "A formacao dos Estados modernos: a monarquia inglesa",
            "available": True,
            "summary": (
                "O capitulo apresenta a formacao da monarquia inglesa, marcada pela conquista normanda, "
                "pelos conflitos entre rei e baroes, pela Magna Carta, pelo Parlamento Modelo, pelo anglicanismo "
                "e pela Revolucao Puritana. Diferente de outras monarquias, o caso ingles destaca a regulacao "
                "do poder real pelo Parlamento."
            ),
            "concepts": [
                {"term": "Magna Carta", "text": "Documento de 1215 que limitou o poder do rei e exigiu aprovacao para novos impostos."},
                {"term": "Grande Conselho", "text": "Instituicao que ganhou papel de controle sobre decisoes reais."},
                {"term": "Parlamento Modelo", "text": "Assembleia criada por Eduardo I em 1295 com nobres, clero, cavalaria e comerciantes."},
                {"term": "Anglicanismo", "text": "Religiao oficial criada apos o rompimento de Henrique VIII com a Igreja catolica."},
                {"term": "Revolucao Puritana", "text": "Conflito entre defensores da monarquia e do Parlamento que levou a morte de Carlos I."},
            ],
            "images": [
                "historia/Capitulo-06/06-01.jpeg",
                "historia/Capitulo-06/06-02.jpeg",
                "historia/Capitulo-06/06-03.jpeg",
                "historia/Capitulo-06/06-04.jpeg",
                "historia/Capitulo-06/06-05.jpeg",
            ],
            "questions": CHAPTER_06_QUESTIONS,
        },
    ]
}


for chapter in CONTENT["chapters"]:
    chapter["study_guide"] = STUDY_GUIDES.get(chapter["id"], [])
