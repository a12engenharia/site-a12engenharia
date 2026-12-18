"""Conteúdo do site da A12 Engenharia.
Para editar textos, mexa aqui. Para publicar um artigo novo, crie um arquivo .md em src/artigos/."""
import json, os, re, unicodedata

AQUI = os.path.dirname(__file__)
BASE = "https://a12engenharia.com.br"

EMPRESA = {
    "nome": "A12 Engenharia",
    "razao": "A12 Engenharia & Projetos LTDA",
    "cnpj": "56.107.665/0001-53",
    "crea_empresa": "CREA-SP 2850570",
    "rt": "Eng. Civil Guilherme Gouvêa",
    "crea_rt": "CREA-SP 5070932460",
    "cidade": "São José dos Campos/SP",
    "telefone": "(12) 9.7402-2062",
    "tel_link": "5512974022062",
    "email": "contato@a12engenharia.com.br",
    "horario": ["Seg a Qui: 9h às 18h", "Sexta: 9h às 17h"],
    "redes": [
        ("Instagram", "https://www.instagram.com/a12engenharia/"),
        ("LinkedIn", "https://www.linkedin.com/company/a12-engenharia-projetos-bim/"),
        ("Facebook", "https://www.facebook.com/A12Engenharia"),
        ("Sketchfab (modelos 3D)", "https://sketchfab.com/A12Engenharia"),
        ("Avaliações no Google", "https://share.google/GNgL5Ev5pdwYfVcCN"),
    ],
}
WPP = "https://api.whatsapp.com/send/?phone=5512974022062&text=" + \
      "Ol%C3%A1%2C+vim+pelo+site+da+A12+Engenharia+e+gostaria+de+solicitar+um+or%C3%A7amento."


# Função do Supabase (A12 Hub) que recebe briefings, orçamentos e arquivos
ENVIO = "https://rybziuunmcxvlmxqalgr.supabase.co/functions/v1/briefing"


def slugify(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return re.sub(r"-+", "-", t)


# ---------------- Modelos 3D (Sketchfab) ----------------
MODELOS = {
    "sobrado-sjc": {
        "uid": "d081c15b72bd4b5181eeef17c39e5ed6",
        "nome": "Sobrado Residencial",
        "local": "São José dos Campos/SP",
        "texto": "Sobrado desenvolvido em parceria com o escritório Pereira Mendes. A A12 fez os projetos estrutural e de fundações, elétrico e hidrossanitário, todos compatibilizados no mesmo modelo.",
        "thumb": "https://media.sketchfab.com/models/d081c15b72bd4b5181eeef17c39e5ed6/thumbnails/be7f4661798b452db07a33ec6a0d48a1/9951f55707264265b058439afde89b09.jpeg",
    },
    "casa-cc": {
        "uid": "3772038cecce48668a04eb5041765200",
        "nome": "Casa C&C – Cond. Quinta dos Lagos",
        "local": "Paraibuna/SP",
        "texto": "Projeto hidrossanitário completo: água fria e quente, esgoto, pluvial, aquecimento solar e elétrico e piscina aquecida.",
        "thumb": "https://media.sketchfab.com/thumbnails/4c57687b657445e1b46c83b35e494ad4/1024.jpg",
    },
    "residencia-jc": {
        "uid": "f89081e82ac540a1a5f32545fabfce19",
        "nome": "Residência JC",
        "local": "Faxinal dos Guedes/SC",
        "texto": "Projetos hidrossanitário e elétrico de residência unifamiliar, com aquecimento elétrico e infraestrutura prevista para boiler solar no futuro.",
        "thumb": "https://media.sketchfab.com/models/f89081e82ac540a1a5f32545fabfce19/thumbnails/691fc6b2f20b444084abee2a96f1bf61/fdeeed04049b41ccac1039d6e26c67a8.jpeg",
    },
    "fabrica-michelin": {
        "uid": "b035efbba2c14a4fb7c6a2527f787739",
        "nome": "Fábrica Michelin – anexo",
        "local": "Guarulhos/SP",
        "texto": "Projeto elétrico do anexo de uma fábrica: setor administrativo, vestiários, sala de servidores, servidor de backup e sala de monitoramento.",
        "thumb": "https://media.sketchfab.com/models/b035efbba2c14a4fb7c6a2527f787739/thumbnails/62b704c5dd0b4aa593770d254d64c697/816af81deeae46c483e1ee3c33552c09.jpeg",
    },
    "casa-de-fazenda": {
        "uid": "2c0cfdfbb44649ef8458bab01d42f2f1",
        "nome": "Casa de Fazenda",
        "local": "São José dos Campos/SP",
        "texto": "Ampliação de propriedade rural com nova área de convivência ligada à cozinha e à sala existentes. Arquitetura, projeto legal, estrutura e fundações em concreto armado, hidrossanitário e elétrico.",
        "thumb": "https://media.sketchfab.com/models/2c0cfdfbb44649ef8458bab01d42f2f1/thumbnails/ef25c71db77345c69142d1c1f2aef5d0/f6ebcfc6830943bdbc3d0c16b51c31a9.jpeg",
    },
}
for k, m in MODELOS.items():
    m["id"] = k
    m["embed"] = f"https://sketchfab.com/models/{m['uid']}/embed?autostart=1&ui_theme=dark&ui_infos=0&ui_watermark_link=0&dnt=1"

# projeto do portfólio -> modelo 3D
PROJETO_MODELO = {"Residência PM": "sobrado-sjc", "Residência CC": "casa-cc",
                  "Residência JC": "residencia-jc", "Fábrica Michelin": "fabrica-michelin"}

# ---------------- Projetos ----------------
def _disciplinas(discs):
    d = " ".join(discs).lower()
    out = []
    if any(k in d for k in ["elétric", "vdi", "cftv", "sonoriza"]): out.append("eletrico")
    if any(k in d for k in ["água", "esgoto", "pluvial", "piscina", "hidro", "reúso", "solar", "boiler"]): out.append("hidrossanitario")
    if any(k in d for k in ["estrutural", "fundaç"]): out.append("estrutural")
    if any(k in d for k in ["piscina", "hidromassagem"]): out.append("piscina")
    if any(k in d for k in ["hvac", "a/c"]): out.append("climatizacao")
    return out

def carregar_projetos():
    brutos = json.load(open(os.path.join(AQUI, "projetos_origem.json"), encoding="utf-8"))
    projetos = []
    for p in brutos:
        modelo = PROJETO_MODELO.get(p["nome"])
        imgs = ["/" + i for i in p.get("imgs", [])]
        if not imgs and not modelo:
            continue                      # sem imagem e sem 3D: fica oculto
        capa = imgs[0] if imgs else MODELOS[modelo]["thumb"]
        loc = p["loc"]
        projetos.append({
            "nome": p["nome"], "local": loc, "texto": p["desc"], "itens": p["discs"],
            "imgs": imgs, "capa": capa, "modelo": MODELOS.get(modelo) if modelo else None,
            "disciplinas": _disciplinas(p["discs"]),
            "slug": slugify(p["nome"].replace("—", " ") + " " + loc.split("—")[0]),
        })
    # ordem: destaque primeiro
    ordem = ["Projeto Farol", "Residência CC", "Residência PM", "Residência HT", "Residência VP"]
    projetos.sort(key=lambda x: (ordem.index(x["nome"]) if x["nome"] in ordem else 99))
    return projetos

# ---------------- Serviços ----------------
ICONES = {
    "eletrico": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "hidrossanitario": '<path d="M12 2.7s-6 6.4-6 11.3a6 6 0 0 0 12 0c0-4.9-6-11.3-6-11.3z"/>',
    "estrutural": '<rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 9h18M9 21V9"/>',
    "gas": '<path d="M12 22c4 0 7-3 7-7 0-5-5-7-5-12-3 2-4 5-4 7-1-1-2-2-2-4-2 2-3 5-3 9 0 4 3 7 7 7z"/>',
    "climatizacao": '<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M4.9 4.9l2.8 2.8M16.3 16.3l2.8 2.8M4.9 19.1l2.8-2.8M16.3 7.7l2.8-2.8"/>',
    "bim": '<path d="M12 2 3 7v10l9 5 9-5V7z"/><path d="M3 7l9 5 9-5M12 12v10"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "piscina": '<path d="M2 18c1.7 0 1.7-1.5 3.3-1.5S7 18 8.7 18s1.6-1.5 3.3-1.5 1.7 1.5 3.3 1.5 1.7-1.5 3.4-1.5S20.3 18 22 18"/><path d="M2 22c1.7 0 1.7-1.5 3.3-1.5S7 22 8.7 22s1.6-1.5 3.3-1.5 1.7 1.5 3.3 1.5 1.7-1.5 3.4-1.5S20.3 22 22 22"/><path d="M8 14V4a2 2 0 0 1 4 0M16 14V4a2 2 0 0 0-4 0M8 8h8M8 12h8"/>',
    "pdf": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
    "lista": '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
    "memorial": '<path d="M4 4h12a4 4 0 0 1 4 4v12H8a4 4 0 0 1-4-4z"/><path d="M8 9h8M8 13h6"/>',
    "art": '<circle cx="12" cy="9" r="6"/><path d="M9 14.5 8 22l4-2 4 2-1-7.5"/><path d="m9.5 9 1.8 1.8L14.5 7.5"/>',
    "nf": '<path d="M5 2h14v20l-3-2-2 2-2-2-2 2-2-2-3 2z"/><path d="M9 7h6M9 11h6M9 15h4"/>',
}

def carregar_servicos():
    base = json.load(open(os.path.join(AQUI, "servicos_origem.json"), encoding="utf-8"))
    extra = {
        "projeto-eletrico": ("eletrico", "eletrico", "fabrica-michelin", "Instalações de baixa tensão residenciais e comerciais, com quantitativos e memorial técnico em todas as entregas."),
        "projeto-hidrossanitario": ("hidrossanitario", "hidrossanitario", "casa-cc", "Água fria e quente, solar e boiler, esgoto, pluvial, piscinas e reúso de água da chuva."),
        "projeto-estrutural": ("estrutural", "estrutural", "sobrado-sjc", "Estruturas em concreto armado para edificações residenciais e comerciais, modeladas em BIM."),
        "projeto-de-gas": ("gas", None, None, "Instalações de GLP e GN com memorial de cálculo e especificação de materiais."),
        "projeto-ar-condicionado": ("climatizacao", "climatizacao", None, "Infraestrutura de ar-condicionado: drenos, conduítes, fiação e tubulações frigorígenas."),
    }
    for s in base:
        icone, disc, modelo, resumo = extra[s["slug"]]
        s.update({"icone": icone, "disc": disc, "modelo": MODELOS.get(modelo) if modelo else None,
                  "resumo": resumo, "principal": s["slug"] in ("projeto-eletrico", "projeto-hidrossanitario", "projeto-estrutural")})
        if s["slug"] == "projeto-ar-condicionado":
            s["nome"] = "Projeto de Climatização"
    base.insert(3, PISCINA)
    return base

PISCINA = {
    "slug": "projeto-de-piscinas", "nome": "Projeto de Piscinas", "icone": "piscina", "disc": "piscina",
    "principal": False, "modelo": MODELOS["casa-cc"],
    "title": "Projeto de Piscinas: Hidráulica e Elétrica para Piscina Convencional e Borda Infinita | A12 Engenharia",
    "desc": "Projeto hidráulico e elétrico de piscinas convencionais e com borda infinita, com aquecimento e hidromassagem, modelado em BIM e compatibilizado com a estrutura e a casa.",
    "h1": "Projeto hidráulico e elétrico de piscinas",
    "resumo": "Hidráulica e elétrica de piscinas convencionais e com borda infinita, com aquecimento e hidromassagem.",
    "intro": "Projetamos as instalações hidráulicas e elétricas de piscinas convencionais e com borda infinita, modeladas em BIM junto com a estrutura e as instalações da casa. Assim, tubulações, casa de máquinas e caminhos elétricos já nascem compatibilizados.",
    "inclui": [
        "Piscinas convencionais e com borda infinita",
        "Sistema de filtragem e recirculação, com casa de máquinas",
        "Aquecimento solar ou elétrico",
        "Hidromassagem",
        "Instalações elétricas da piscina e da casa de máquinas",
        "Compatibilização com a estrutura e com o projeto hidrossanitário da casa",
        "Lista de materiais, memorial descritivo e entrega em PDF e IFC",
    ],
    "normas": "Projeto desenvolvido conforme as normas ABNT aplicáveis, como a NBR 10339 (piscinas) e os requisitos da NBR 5410 para instalações elétricas em locais com piscina.",
    "destaque": {
        "titulo": "Projetos de piscina entregues",
        "texto": "Piscina de concreto armado com hidráulica completa em Ubatuba/SP, e piscina aquecida com hidromassagem em Paraibuna/SP, ambas desenvolvidas em BIM junto com as demais disciplinas da casa.",
        "imgs": [
            ("projeto-ht-10.jpg", "Piscina de concreto armado com instalações hidráulicas, Residência HT em Ubatuba/SP", "Residência HT, Ubatuba/SP"),
            ("projeto-cc-11.jpg", "Piscina aquecida com hidromassagem, Residência CC em Paraibuna/SP", "Residência CC, Paraibuna/SP"),
            ("projeto-ht-7.jpg", "Vista superior da piscina e da casa de máquinas, Residência HT", "Vista superior, Residência HT"),
        ],
        "link": "/portfolio?filtro=piscina",
    },
}

GOOGLE = {
    "nota": "5,0", "total": 6,
    "perfil": "https://share.google/GNgL5Ev5pdwYfVcCN",
    "avaliar": "https://search.google.com/local/writereview?placeid=ChIJS6fyszpLzJQRoQYRsRWKuTE",
}

PROCESSO = [
    ("Briefing", "Você envia o projeto arquitetônico e as informações da obra pelo site, WhatsApp ou e-mail."),
    ("Proposta em 1 dia útil", "Analisamos e enviamos uma proposta detalhada por disciplina, com prazo e valor definidos desde o início."),
    ("Aprovação e contrato", "Com a proposta aprovada, formalizamos o contrato e combinamos o cronograma de entregas."),
    ("Desenvolvimento em BIM", "Modelamos a estrutura primeiro e, sobre ela, as instalações, tudo em Revit e no mesmo modelo."),
    ("Revisões e compatibilização", "Você acompanha e aprova em etapas. As interferências são resolvidas no modelo, antes da obra."),
    ("Entrega final", "Projeto em PDF, modelo IFC, lista de materiais, memorial descritivo, ART e nota fiscal."),
]

ENTREGAVEIS = [
    ("pdf", "Projeto em PDF", "Pranchas completas, prontas para aprovação, impressão e execução."),
    ("bim", "Modelo IFC", "O modelo 3D em formato aberto, para compatibilizar em qualquer software BIM."),
    ("lista", "Lista de materiais", "Quantitativo de todos os materiais do projeto, em PDF, para comprar e orçar."),
    ("memorial", "Memorial descritivo", "Critérios, especificações e informações técnicas que orientam a execução."),
    ("art", "ART", "Anotação de Responsabilidade Técnica registrada no CREA para cada projeto."),
    ("nf", "Nota fiscal", "Todos os serviços são faturados com nota fiscal."),
]

PUBLICOS = [
    ("Construtoras e incorporadoras", "Você tem o projeto arquitetônico aprovado e precisa das instalações e da estrutura para iniciar a obra. Entregamos todas as disciplinas compatibilizadas em BIM, com um único ponto de contato técnico.", "Todas as disciplinas"),
    ("Arquitetos e escritórios", "Você projeta a arquitetura e terceiriza as instalações. A A12 atua como o seu braço técnico, com projetos em Revit integrados ao seu fluxo de trabalho.", "Parceiro técnico em BIM"),
    ("Engenheiros e calculistas", "Você precisa subcontratar disciplinas ou modelagem BIM para completar o seu escopo. Trabalhamos em regime white label, entregando com a sua marca.", "White label disponível"),
]

ESTADOS = ["São Paulo", "Rio de Janeiro", "Minas Gerais", "Santa Catarina", "Rio Grande do Sul", "Pará", "Pernambuco", "Bahia", "Goiás"]
UFS = ["sp", "rj", "mg", "sc", "rs", "pa", "pe", "ba", "go"]
CIDADES = ["São José dos Campos/SP", "Jacareí/SP", "Caçapava/SP", "Monteiro Lobato/SP", "Paraibuna/SP", "Caraguatatuba/SP",
           "Ubatuba/SP", "Guarulhos/SP", "Campinas/SP", "Itatiba/SP", "Paraty/RJ", "Lagoa Santa/MG", "Manhuaçu/MG",
           "Faxinal dos Guedes/SC", "Veranópolis/RS", "Recife/PE", "Ipirá/BA", "Goiânia/GO", "Chapecó/SC", "Igaratá/SP", "Jambeiro/SP", "Belém/PA"]
# Belém/PA está no lugar da cidade do contrato REF 0741, ainda não confirmada
CIDADES_TOTAL = len(CIDADES)
NUMEROS = [("2020", "", "Início da empresa"), ("19", "+", "Projetos BIM entregues"),
           (str(len(ESTADOS)), "", "Estados atendidos"), (str(CIDADES_TOTAL), "", "Cidades atendidas")]

DEPOIMENTOS = [
    {"texto": "Excelente profissional! O primeiro projeto que contratei o Eng. Guilherme foi para Minas Gerais, um super projeto das instalações hidrossanitárias e elétricas. Guilherme teve muita atenção aos detalhamentos, ao dimensionamento do projeto, às exigências do cliente, atendendo aos prazos das entregas e superando as expectativas. Já tivemos outros projetos depois desse e super indico!",
     "nome": "Julia Cadore", "quem": "Engenheira Civil — Santa Catarina", "foto": "/images/foto-julia-cadore.jpg"},
    {"texto": "Excelente escritório para projetos complementares em BIM. O engenheiro Guilherme desenvolve com primor os projetos necessários para instalações hidrossanitárias, projeto elétrico entre outros. Se tornou um grande parceiro da In Solus Arquitetos, contribuindo para que nossos projetos sejam executados com esmero e precisão.",
     "nome": "In Solus Arquitetos", "quem": "Escritório de Arquitetura", "foto": "/images/foto-insolus-lucas-carvalho.jpg"},
    {"texto": "Excelente atendimento. Rápido, visita a obra, ajuda na orientação da equipe, faz compatibilização e prioriza segurança e organização nos projetos. Recomendo!",
     "nome": "Álvaro Promenzio", "quem": "Cliente — Jacareí/SP", "foto": None},
    {"texto": "Atendimento excelente, ótimo trabalho! Projetos muito bem feitos.",
     "nome": "Pereira Engenharia", "quem": "Escritório de Engenharia", "foto": None},
]

LOGOS = [("/images/logo-henrique-teixeira.jpg", "Teixeira"), ("/images/logo-isabelle-paixao.jpg", "Isabelle Paixão Engenharia e Projetos"),
         ("/images/logo-henrique-neves.jpg", "Henrique Neves Arquitetura"), ("/images/logo-lopes-e-rufino.jpg", "Lopes e Rufino"),
         ("/images/logo-alexandre-moreira.jpeg", "Alexandre Moreira Engenharia"), ("/images/logo-salvatori-engenharia.jpg", "Salvatori Engenharia BIM")]

FAQ = [
    ("Contratação", [
        ("Como recebo a proposta de orçamento?", "Envie o projeto arquitetônico pelo WhatsApp, por e-mail ou pelo formulário de contato e receba uma proposta detalhada por disciplina em até 1 dia útil, sem compromisso."),
        ("O atendimento é presencial ou remoto?", "100% remoto. A A12 Engenharia atende clientes em todo o Brasil por videoconferência, com entregas digitais em PDF e IFC. Não há custo de deslocamento nem de visita técnica."),
        ("Vocês trabalham em regime white label?", "Sim. Para engenheiros e escritórios que precisam subcontratar disciplinas, entregamos os projetos com a sua marca, sem interferência na sua relação com o cliente final."),
        ("Em quais estados vocês já atuaram?", "Já entregamos projetos em São Paulo, Rio de Janeiro, Minas Gerais, Goiás, Santa Catarina, Rio Grande do Sul, Pará, Pernambuco e Bahia, em 22 cidades, e atendemos todo o território nacional."),
    ]),
    ("Prazos e entregas", [
        ("Qual o prazo médio de entrega dos projetos?", "Projetos residenciais simples ficam prontos entre 10 e 20 dias úteis. Projetos multifamiliares e comerciais levam entre 20 e 40 dias úteis, dependendo da complexidade e das disciplinas contratadas."),
        ("O que eu recebo na entrega?", "O projeto em PDF, pronto para aprovação e execução; o modelo em IFC para coordenação BIM; a lista de materiais em PDF; o memorial descritivo; a ART registrada no CREA; e a nota fiscal do serviço."),
        ("Vocês emitem nota fiscal e ART?", "Sim. Todos os serviços são faturados com nota fiscal, e cada projeto tem a sua ART registrada no CREA."),
        ("Vocês entregam em IFC para coordenação BIM?", "Sim. Todos os projetos são entregues em IFC, formato aberto que permite a compatibilização em qualquer software BIM do mercado, além do PDF."),
    ]),
    ("Disciplinas e normas", [
        ("Quais disciplinas a A12 Engenharia desenvolve?", "Elétrico (NBR 5410), hidrossanitário (NBR 5626), climatização, SPDA (NBR 5419), gás e estrutural em concreto armado, todos em BIM com entrega em IFC e PDF."),
        ("Os projetos seguem as normas da ABNT?", "Sim. Todos os projetos são desenvolvidos conforme as normas técnicas brasileiras, como a NBR 5410 (elétrico), a NBR 5626 (hidrossanitário) e a NBR 5419 (SPDA), entre outras."),
        ("O que é IFC e por que ele é importante?", "IFC é um formato aberto de troca de modelos BIM. Ele permite que arquitetos, calculistas e construtoras abram e compatibilizem o modelo em qualquer software, sem depender do Revit."),
    ]),
]
