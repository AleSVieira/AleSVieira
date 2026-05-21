from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json
import os


ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"


CONTENT = {
    "chapters": [
        {
            "id": "01",
            "title": "O Renascimento europeu",
            "available": True,
            "summary": (
                "O capitulo apresenta o Renascimento como um movimento surgido na peninsula Italica "
                "em meio as transformacoes do fim da Idade Media. O crescimento urbano e comercial, "
                "a crise causada pela peste bubonica, o contato com textos classicos e o apoio de "
                "grupos enriquecidos favoreceram novas formas de pensar, produzir conhecimento e criar arte."
            ),
            "concepts": [
                {
                    "term": "Renascimento",
                    "text": "Movimento cultural e intelectual que valorizou a releitura da cultura greco-romana e novas formas de representar a realidade.",
                },
                {
                    "term": "Racionalismo",
                    "text": "Valorizacao da razao como caminho para alcancar conhecimento valido.",
                },
                {
                    "term": "Cientificismo",
                    "text": "Uso de observacao, questionamento, hipoteses, experimentacoes e conclusoes para validar conhecimentos.",
                },
                {
                    "term": "Antropocentrismo",
                    "text": "Ideia de colocar o ser humano, seus interesses e seu desenvolvimento no centro do debate.",
                },
                {
                    "term": "Prensa de Gutenberg",
                    "text": "Tecnologia de tipos moveis que ampliou a circulacao de livros e ideias na Europa.",
                },
            ],
            "images": [
                "historia/Capitulo-01/01-01.jpeg",
                "historia/Capitulo-01/01-02.jpeg",
                "historia/Capitulo-01/01-03.jpeg",
                "historia/Capitulo-01/01-04.jpeg",
            ],
            "questions": [
                {
                    "id": "01-d1",
                    "type": "discursive",
                    "prompt": "Explique por que as cidades italianas foram importantes para o surgimento do Renascimento.",
                    "answer": "Porque reuniam comercio, riqueza burguesa, contato com a cultura greco-romana e proximidade com rotas mediterraneas, criando condicoes para financiar artistas e pensadores.",
                    "keywords": ["cidades italianas", "comercio", "burguesia", "greco-romana", "mediterraneo"],
                },
                {
                    "id": "01-d2",
                    "type": "discursive",
                    "prompt": "Relacione a peste bubonica com as transformacoes sociais que favoreceram novas ideias na Europa.",
                    "answer": "A peste abalou a economia e a organizacao feudal, reduziu a populacao e estimulou novas formas de trabalhar, interagir, pensar a saude, a fe e a sociedade.",
                    "keywords": ["peste", "feudal", "economia", "trabalho", "sociedade"],
                },
                {
                    "id": "01-m1",
                    "type": "multiple",
                    "prompt": "Qual principio renascentista colocava o ser humano no centro das reflexoes?",
                    "options": ["Teocentrismo", "Antropocentrismo", "Feudalismo", "Mercantilismo"],
                    "answer": "Antropocentrismo",
                },
                {
                    "id": "01-m2",
                    "type": "multiple",
                    "prompt": "A prensa de tipos moveis de Gutenberg contribuiu principalmente para:",
                    "options": ["reduzir a circulacao de livros", "ampliar a difusao de ideias", "acabar com o comercio mediterraneo", "impedir a formacao das cidades"],
                    "answer": "ampliar a difusao de ideias",
                },
            ],
        },
        {
            "id": "02",
            "title": "Humanismos",
            "available": True,
            "summary": (
                "O capitulo discute a nocao de humanidade e o humanismo entre os seculos XIV e XV. "
                "Com o declinio da sociedade feudal, a urbanizacao, o crescimento da burguesia e a "
                "difusao de textos pela imprensa, pensadores passaram a refletir sobre a condicao humana "
                "e a valorizar capacidades, direitos e conhecimentos dos seres humanos."
            ),
            "concepts": [
                {
                    "term": "Humanismo",
                    "text": "Movimento intelectual ligado ao Renascimento que desenvolveu novas teorias sobre a condicao humana.",
                },
                {
                    "term": "Burguesia",
                    "text": "Grupo ligado ao comercio urbano que acumulou riquezas e ganhou prestigio na transicao para a Idade Moderna.",
                },
                {
                    "term": "Burgo",
                    "text": "Regiao medieval proxima a castelos, fortes e mosteiros, associada ao crescimento urbano.",
                },
                {
                    "term": "Igualdade",
                    "text": "No contexto atual, a ideia de humanidade se relaciona a direitos basicos e valorizacao da vida humana.",
                },
            ],
            "images": [
                "historia/Capitulo-02/WhatsApp Image 2026-05-19 at 16.34.35.jpeg",
                "historia/Capitulo-02/WhatsApp Image 2026-05-19 at 16.35.24.jpeg",
                "historia/Capitulo-02/WhatsApp Image 2026-05-19 at 16.36.27.jpeg",
                "historia/Capitulo-02/WhatsApp Image 2026-05-19 at 16.37.06.jpeg",
                "historia/Capitulo-02/WhatsApp Image 2026-05-19 at 16.37.41.jpeg",
                "historia/Capitulo-02/WhatsApp Image 2026-05-19 at 16.38.46.jpeg",
                "historia/Capitulo-02/WhatsApp Image 2026-05-19 at 16.39.16.jpeg",
            ],
            "questions": [
                {
                    "id": "02-d1",
                    "type": "discursive",
                    "prompt": "Explique como o declinio da sociedade feudal favoreceu o surgimento do humanismo.",
                    "answer": "O declinio feudal estimulou a vida urbana, o crescimento da burguesia, a circulacao de ideias e novas reflexoes sobre a realidade e a condicao humana.",
                    "keywords": ["feudal", "urbana", "burguesia", "ideias", "condicao humana"],
                },
                {
                    "id": "02-d2",
                    "type": "discursive",
                    "prompt": "Por que a nocao de humanidade e importante para discutir direitos basicos atualmente?",
                    "answer": "Porque ajuda a reconhecer que todas as pessoas devem ter sua vida valorizada e acesso a direitos basicos, como educacao, saude, igualdade e protecao.",
                    "keywords": ["direitos", "vida", "igualdade", "educacao", "saude"],
                },
                {
                    "id": "02-m1",
                    "type": "multiple",
                    "prompt": "O humanismo esta historicamente ligado a qual movimento?",
                    "options": ["Renascimento", "Absolutismo ingles", "Guerra de Reconquista", "Feudalismo classico"],
                    "answer": "Renascimento",
                },
                {
                    "id": "02-m2",
                    "type": "multiple",
                    "prompt": "No material, a palavra burgo aparece associada a:",
                    "options": ["regioes medievais proximas a castelos e mosteiros", "capitais coloniais americanas", "parlamentos modernos", "palacios absolutistas"],
                    "answer": "regioes medievais proximas a castelos e mosteiros",
                },
            ],
        },
        {
            "id": "03",
            "title": "Material nao localizado",
            "available": False,
            "summary": "O diretorio `Capitulo-03` nao foi encontrado em `treinamento/7serie/materia/historia`.",
            "concepts": [
                {
                    "term": "Pendente",
                    "text": "Inclua a pasta `Capitulo-03` com as imagens do capitulo para habilitar o resumo e o simulado.",
                }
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
                "Com a perda de forca dos senhores feudais, reis se aliaram a burguesia para unificar territorios, "
                "centralizar poder, padronizar impostos, moedas, pesos e medidas e formar exercitos nacionais. "
                "Portugal e Espanha aparecem como casos importantes ligados a Guerra de Reconquista."
            ),
            "concepts": [
                {
                    "term": "Estado nacional moderno",
                    "text": "Organizacao politica com territorio, governo proprio, leis e administracao centralizada.",
                },
                {
                    "term": "Centralizacao politica",
                    "text": "Concentracao do poder nas maos do rei, reduzindo a autonomia dos senhores feudais.",
                },
                {
                    "term": "Guerra de Reconquista",
                    "text": "Longo processo de conflitos na peninsula Iberica entre reinos cristaos e mouros, importante para a formacao de Portugal e Espanha.",
                },
                {
                    "term": "Burguesia e monarquia",
                    "text": "Alianca em que a burguesia apoiou reis para obter seguranca, padronizacao e ampliacao do comercio.",
                },
            ],
            "images": [
                "historia/Capitulo-04/WhatsApp Image 2026-05-19 at 16.40.25.jpeg",
                "historia/Capitulo-04/WhatsApp Image 2026-05-19 at 16.40.55.jpeg",
                "historia/Capitulo-04/WhatsApp Image 2026-05-19 at 16.41.25.jpeg",
                "historia/Capitulo-04/WhatsApp Image 2026-05-19 at 16.41.56.jpeg",
                "historia/Capitulo-04/WhatsApp Image 2026-05-19 at 16.42.25.jpeg",
                "historia/Capitulo-04/WhatsApp Image 2026-05-19 at 16.42.50.jpeg",
            ],
            "questions": [
                {
                    "id": "04-d1",
                    "type": "discursive",
                    "prompt": "Diferencie a organizacao politica feudal da organizacao dos Estados modernos.",
                    "answer": "No feudalismo o poder era descentralizado entre nobres e feudos; nos Estados modernos houve centralizacao do poder no rei, com territorio, leis, impostos e exercito nacionais.",
                    "keywords": ["feudalismo", "descentralizado", "rei", "leis", "exercito"],
                },
                {
                    "id": "04-d2",
                    "type": "discursive",
                    "prompt": "Como a burguesia foi beneficiada pela unificacao politica dos Estados modernos?",
                    "answer": "A burguesia ganhou mais seguranca para o comercio, moedas e medidas padronizadas, impostos mais organizados e mercados internos mais integrados.",
                    "keywords": ["burguesia", "comercio", "moedas", "medidas", "impostos"],
                },
                {
                    "id": "04-m1",
                    "type": "multiple",
                    "prompt": "Segundo o material, qual peninsula vivenciou cedo a formacao dos primeiros Estados modernos europeus?",
                    "options": ["Iberica", "Italica", "Balcanica", "Escandinava"],
                    "answer": "Iberica",
                },
                {
                    "id": "04-m2",
                    "type": "multiple",
                    "prompt": "Uma mudanca associada aos Estados modernos foi:",
                    "options": ["unificacao de pesos e medidas", "fim de todas as cidades", "retorno integral ao poder feudal", "proibicao de moedas nacionais"],
                    "answer": "unificacao de pesos e medidas",
                },
            ],
        },
        {
            "id": "05",
            "title": "A formacao dos Estados modernos: a monarquia francesa",
            "available": True,
            "summary": (
                "O capitulo aborda a formacao da monarquia francesa desde os gauleses e francos ate a consolidacao "
                "do poder real. Destaca Clovis, a aproximacao com a Igreja catolica, os merovingios, os carolingios, "
                "Pepino, o Breve, Carlos Magno e, mais tarde, a monarquia absolutista simbolizada pelo Palacio de Versalhes."
            ),
            "concepts": [
                {
                    "term": "Francos",
                    "text": "Grupo que se expandiu na Galia e foi central para a formacao historica da Franca.",
                },
                {
                    "term": "Clovis",
                    "text": "Rei franco da dinastia merovingia que unificou tribos francas e se converteu ao catolicismo.",
                },
                {
                    "term": "Carlos Magno",
                    "text": "Governante carolingio coroado imperador do Sacro Imperio Romano-Germanico em 800.",
                },
                {
                    "term": "Absolutismo",
                    "text": "Modelo em que o rei concentra poderes politicos, juridicos e administrativos.",
                },
                {
                    "term": "Versalhes",
                    "text": "Palacio associado ao luxo, a corte e a representacao do poder da monarquia francesa.",
                },
            ],
            "images": [
                "historia/Capitulo-05/WhatsApp Image 2026-05-19 at 16.43.24.jpeg",
                "historia/Capitulo-05/WhatsApp Image 2026-05-19 at 16.44.41.jpeg",
                "historia/Capitulo-05/WhatsApp Image 2026-05-19 at 16.45.09.jpeg",
                "historia/Capitulo-05/WhatsApp Image 2026-05-19 at 16.46.00.jpeg",
                "historia/Capitulo-05/WhatsApp Image 2026-05-19 at 16.46.31.jpeg",
                "historia/Capitulo-05/WhatsApp Image 2026-05-19 at 16.46.53.jpeg",
                "historia/Capitulo-05/WhatsApp Image 2026-05-19 at 16.47.15.jpeg",
                "historia/Capitulo-05/WhatsApp Image 2026-05-19 at 16.47.53.jpeg",
            ],
            "questions": [
                {
                    "id": "05-d1",
                    "type": "discursive",
                    "prompt": "Explique a importancia da conversao de Clovis ao catolicismo para a monarquia franca.",
                    "answer": "A conversao fortaleceu a alianca com a Igreja catolica, ajudando na legitimacao politica, na protecao do territorio e na manutencao de influencia sobre o reino.",
                    "keywords": ["Clovis", "catolicismo", "Igreja", "legitimacao", "territorio"],
                },
                {
                    "id": "05-d2",
                    "type": "discursive",
                    "prompt": "De que maneira o Palacio de Versalhes representava o absolutismo frances?",
                    "answer": "Versalhes simbolizava a riqueza, a centralidade da corte, as cerimonias e o controle politico do rei sobre nobres e administracao.",
                    "keywords": ["Versalhes", "riqueza", "corte", "rei", "controle"],
                },
                {
                    "id": "05-m1",
                    "type": "multiple",
                    "prompt": "Qual governante recebeu o titulo de imperador do Sacro Imperio Romano-Germanico em 800?",
                    "options": ["Carlos Magno", "Joao Sem-Terra", "Guilherme, o Conquistador", "Luis XIV"],
                    "answer": "Carlos Magno",
                },
                {
                    "id": "05-m2",
                    "type": "multiple",
                    "prompt": "A monarquia absolutista francesa se caracterizou pela:",
                    "options": ["concentracao de poderes no rei", "ausencia de corte", "submissao total do rei aos baroes", "proibicao de simbolos reais"],
                    "answer": "concentracao de poderes no rei",
                },
            ],
        },
        {
            "id": "06",
            "title": "A formacao dos Estados modernos: a monarquia inglesa",
            "available": True,
            "summary": (
                "O capitulo apresenta a formacao da monarquia inglesa e suas particularidades. A conquista normanda "
                "de 1066, a dinastia plantageneta, Ricardo Coracao de Leao e Joao Sem-Terra aparecem como marcos. "
                "A Magna Carta de 1215 limitou o poder real e abriu caminho para uma monarquia em que o rei passou "
                "a governar com maior participacao de nobres, clero e instituicoes como o Parlamento."
            ),
            "concepts": [
                {
                    "term": "Guilherme, o Conquistador",
                    "text": "Duque da Normandia que ocupou a Inglaterra em 1066, vinculando-a a dinamicas do reino frances.",
                },
                {
                    "term": "Joao Sem-Terra",
                    "text": "Rei ingles pressionado por baroes, derrotas e conflitos, assinou a Magna Carta em 1215.",
                },
                {
                    "term": "Magna Carta",
                    "text": "Documento que limitou o poder do rei e exigiu aprovacao do Grande Conselho para novos impostos.",
                },
                {
                    "term": "Parlamento",
                    "text": "Instituicao que se fortaleceu a partir das disputas de poder entre nobres e realeza.",
                },
            ],
            "images": [
                "historia/Capitulo-06/WhatsApp Image 2026-05-19 at 16.50.01.jpeg",
                "historia/Capitulo-06/WhatsApp Image 2026-05-19 at 16.51.09.jpeg",
                "historia/Capitulo-06/WhatsApp Image 2026-05-19 at 16.51.49.jpeg",
                "historia/Capitulo-06/WhatsApp Image 2026-05-19 at 16.52.24.jpeg",
                "historia/Capitulo-06/WhatsApp Image 2026-05-19 at 16.52.59.jpeg",
            ],
            "questions": [
                {
                    "id": "06-d1",
                    "type": "discursive",
                    "prompt": "Explique por que a Magna Carta foi importante para limitar o poder do rei ingles.",
                    "answer": "A Magna Carta estabeleceu barreiras a autoridade real, determinando que novos impostos dependessem da aprovacao do Grande Conselho.",
                    "keywords": ["Magna Carta", "limitar", "rei", "impostos", "Grande Conselho"],
                },
                {
                    "id": "06-d2",
                    "type": "discursive",
                    "prompt": "Relacione as disputas entre baroes e realeza ao surgimento do Parlamento ingles.",
                    "answer": "As pressoes dos baroes contra o poder real fizeram com que decisoes politicas passassem a envolver conselhos e grupos da nobreza e do clero, fortalecendo o Parlamento.",
                    "keywords": ["baroes", "realeza", "poder real", "nobreza", "Parlamento"],
                },
                {
                    "id": "06-m1",
                    "type": "multiple",
                    "prompt": "Quem assinou a Magna Carta em 1215?",
                    "options": ["Joao Sem-Terra", "Ricardo Coracao de Leao", "Carlos Magno", "Clovis"],
                    "answer": "Joao Sem-Terra",
                },
                {
                    "id": "06-m2",
                    "type": "multiple",
                    "prompt": "A principal singularidade do processo ingles estudado no capitulo foi:",
                    "options": ["a limitacao gradual do poder real", "a ausencia de nobres", "a inexistencia de conflitos politicos", "o fim imediato da monarquia"],
                    "answer": "a limitacao gradual do poder real",
                },
            ],
        },
    ]
}


class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path.startswith("/static/"):
            return str(STATIC / path.removeprefix("/static/"))
        if path.startswith("/material/"):
            return str(ROOT / path.removeprefix("/material/"))
        return str(STATIC / "index.html")

    def do_GET(self):
        if self.path == "/healthz":
            self._json({"status": "ok"})
            return
        if self.path == "/api/content":
            self._json(CONTENT)
            return
        super().do_GET()

    def _json(self, data):
        payload = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def main():
    port = int(os.environ.get("PORT", "8080"))
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print(f"Servidor iniciado em http://0.0.0.0:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
