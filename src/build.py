"""Gera o site estático da A12 Engenharia.
Uso: python3 src/build.py   (rodar na raiz do repositório)
Artigo novo: crie src/artigos/AAAA-MM-DD-titulo.md com o cabeçalho igual ao dos outros e rode de novo."""
import datetime, glob, json, os, re, sys, math
import markdown
from jinja2 import Environment, FileSystemLoader

sys.path.insert(0, os.path.dirname(__file__))
import conteudo as C
import briefings, ilustracoes
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env = Environment(loader=FileSystemLoader(os.path.join(RAIZ, "src", "templates")), autoescape=True)

def mini(caminho):
    """Usa a versão leve da imagem (images/mini) quando ela existe."""
    if caminho.startswith("/images/") and os.path.exists(os.path.join(RAIZ, "images", "mini", caminho[8:])):
        return "/images/mini/" + caminho[8:]
    return caminho
env.filters["mini"] = mini
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
NOMES_DISC = {"eletrico": "Elétrico", "hidrossanitario": "Hidrossanitário", "estrutural": "Estrutural", "piscina": "Piscina", "climatizacao": "Climatização"}

servicos = C.carregar_servicos()
MAPA = json.load(open(os.path.join(RAIZ, "src", "mapa_brasil.json"), encoding="utf-8"))
_cid = json.load(open(os.path.join(RAIZ, "src", "mapa_cidades.json"), encoding="utf-8"))
# quadro de detalhe: região SP/RJ, ampliada no oceano
DET = {"x": 413, "y": 439, "w": 50, "h": 26, "k": 3.8, "ix": 418, "iy": 515}
for c in _cid:
    c["det"] = DET["x"] <= c["x"] <= DET["x"] + DET["w"] and DET["y"] <= c["y"] <= DET["y"] + DET["h"]
    c["dx"] = round(DET["ix"] + (c["x"] - DET["x"]) * DET["k"], 1)
    c["dy"] = round(DET["iy"] + (c["y"] - DET["y"]) * DET["k"], 1)
MAPA["cidades"] = _cid
MAPA["det"] = DET
projetos = C.carregar_projetos()
modelos = list(C.MODELOS.values())
hoje = datetime.date.today()


def ler_artigos():
    arts = []
    for f in sorted(glob.glob(os.path.join(RAIZ, "src", "artigos", "*.md")), reverse=True):
        bruto = open(f, encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---\n(.*)", bruto, re.S)
        meta = dict(l.split(": ", 1) for l in m.group(1).strip().splitlines())
        corpo = m.group(2)
        d = datetime.date.fromisoformat(meta["data"])
        if d > hoje:
            continue  # artigo agendado: só aparece na data
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.basename(f)[:-3])
        arts.append({**meta, "slug": slug, "data_iso": meta["data"], "data_br": f"{d.day} de {MESES[d.month-1]} de {d.year}",
                     "html": markdown.markdown(corpo, extensions=["extra"]),
                     "leitura": max(2, math.ceil(len(corpo.split()) / 200))})
    return arts

artigos = ler_artigos()

comum = dict(envio=C.ENVIO, google=C.GOOGLE, entregaveis=C.ENTREGAVEIS, base=C.BASE, empresa=C.EMPRESA, wpp=C.WPP, servicos=servicos, icones=C.ICONES, nomes_disc=NOMES_DISC,
             ano=hoje.year, versao=hoje.strftime("%Y%m%d"), jsonld=[])

ORG = {"@context": "https://schema.org", "@type": ["ProfessionalService", "LocalBusiness"], "@id": C.BASE + "/#empresa",
       "name": "A12 Engenharia", "legalName": C.EMPRESA["razao"], "taxID": C.EMPRESA["cnpj"], "url": C.BASE + "/",
       "logo": C.BASE + "/assets/logo-a12-azul.png", "image": C.BASE + "/og-image.jpg", "telephone": "+55-12-97402-2062",
       "email": C.EMPRESA["email"], "foundingDate": "2020",
       "description": "Projetos elétrico, hidrossanitário e estrutural em BIM. Atendimento 100% remoto para todo o Brasil.",
       "founder": {"@type": "Person", "name": "Guilherme Gouvêa", "jobTitle": "Engenheiro Civil"},
       "address": {"@type": "PostalAddress", "addressLocality": "São José dos Campos", "addressRegion": "SP", "addressCountry": "BR"},
       "areaServed": {"@type": "Country", "name": "Brasil"},
       "sameAs": [u for n, u in C.EMPRESA["redes"] if "share.google" not in u]}

paginas = []  # (url, arquivo) para o sitemap


def ld(obj):
    return json.dumps(obj, ensure_ascii=False)


def migalhas(*itens):
    lst = [{"@type": "ListItem", "position": 1, "name": "Início", "item": C.BASE + "/"}]
    for i, (n, u) in enumerate(itens, 2):
        lst.append({"@type": "ListItem", "position": i, "name": n, "item": C.BASE + u})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": lst}


def gerar(tpl, arquivo, url, titulo, descricao, sitemap=True, **extra):
    ctx = dict(comum, url=url, titulo=titulo, descricao=descricao, **extra)
    html = env.get_template(tpl).render(**ctx)
    destino = os.path.join(RAIZ, arquivo)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, "w", encoding="utf-8").write(html)
    if sitemap:
        paginas.append(url)


# ---- páginas ----
gerar("inicio.html", "index.html", "/", "A12 Engenharia | Projetos Elétrico, Hidrossanitário e Estrutural em BIM",
      "Projetos elétrico, hidrossanitário e estrutural em BIM, compatibilizados no mesmo modelo. Entrega em PDF e IFC, proposta em até 1 dia útil e atendimento online para todo o Brasil.",
      menu="inicio", processo=C.PROCESSO, depoimentos=C.DEPOIMENTOS, estados=C.ESTADOS, cidades=C.CIDADES,
      ufs=C.UFS, cidades_total=C.CIDADES_TOTAL, mapa=MAPA, total_projetos=19, jsonld=[ld(ORG)])

gerar("servicos.html", "servicos.html", "/servicos", "Serviços | Projetos Complementares em BIM | A12 Engenharia",
      "Projetos elétrico, hidrossanitário e estrutural em BIM, além de gás, climatização e modelagem BIM. Tudo compatibilizado e entregue em PDF e IFC.",
      menu="servicos", processo=C.PROCESSO, jsonld=[ld(migalhas(("Serviços", "/servicos")))])

for s in servicos:
    rel = [p for p in projetos if s["disc"] and s["disc"] in p["disciplinas"]]
    svc = {"@context": "https://schema.org", "@type": "Service", "name": s["nome"] + " em BIM", "serviceType": s["nome"],
           "description": s["desc"], "url": C.BASE + "/" + s["slug"], "areaServed": {"@type": "Country", "name": "Brasil"},
           "provider": {"@id": C.BASE + "/#empresa"}}
    gerar("servico.html", s["slug"] + ".html", "/" + s["slug"], s["title"], s["desc"], menu="servicos", s=s,
          relacionados=rel, jsonld=[ld(svc), ld(migalhas(("Serviços", "/servicos"), (s["nome"], "/" + s["slug"])))])

gerar("portfolio.html", "portfolio.html", "/portfolio", "Portfólio de Projetos em BIM | A12 Engenharia",
      "Projetos elétricos, hidrossanitários e estruturais entregues em BIM para residências, condomínios e comércios em vários estados do Brasil.",
      menu="portfolio", projetos=projetos, jsonld=[ld(migalhas(("Portfólio", "/portfolio")))])

for i, p in enumerate(projetos):
    outros = [o for o in projetos if o is not p][:3]
    disc = ", ".join(NOMES_DISC[d].lower() for d in p["disciplinas"])
    gerar("projeto.html", f"portfolio/{p['slug']}.html", f"/portfolio/{p['slug']}",
          f"{p['nome']} – {p['local']} | Portfólio A12 Engenharia",
          (p["texto"][:150].rsplit(" ", 1)[0] + "…") if len(p["texto"]) > 155 else p["texto"],
          menu="portfolio", p=p, outros=outros, og_imagem=(C.BASE + p["capa"]) if p["capa"].startswith("/") else p["capa"],
          jsonld=[ld(migalhas(("Portfólio", "/portfolio"), (p["nome"], f"/portfolio/{p['slug']}")))])

gerar("modelos3d.html", "modelos-3d.html", "/modelos-3d", "Modelos 3D dos Projetos | A12 Engenharia",
      "Explore em 3D projetos reais da A12 Engenharia: estrutura, instalações elétricas e hidrossanitárias compatibilizadas em BIM.",
      menu="portfolio", modelos=modelos, jsonld=[ld(migalhas(("Modelos 3D", "/modelos-3d")))])

gerar("sobre.html", "sobre.html", "/sobre", "Sobre a A12 Engenharia | Projetos Complementares em BIM",
      "Conheça a A12 Engenharia: escritório de projetos elétrico, hidrossanitário e estrutural em BIM, fundado pelo engenheiro civil Guilherme Gouvêa.",
      menu="sobre", processo=C.PROCESSO, publicos=C.PUBLICOS, logos=C.LOGOS, depoimentos=C.DEPOIMENTOS, estados=C.ESTADOS, cidades=C.CIDADES,
      jsonld=[ld(ORG), ld(migalhas(("Sobre", "/sobre")))])

faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, itens in C.FAQ for q, a in itens]}
gerar("faq.html", "faq.html", "/faq", "Perguntas Frequentes | A12 Engenharia",
      "Prazos, entregas, normas, IFC, white label e como pedir orçamento: as respostas para as dúvidas mais comuns sobre os projetos da A12 Engenharia.",
      menu="faq", faq=C.FAQ, jsonld=[ld(faq_ld), ld(migalhas(("FAQ", "/faq")))])

gerar("contato.html", "contato.html", "/contato", "Contato e Orçamento | A12 Engenharia",
      "Peça seu orçamento pelo briefing online, com envio do projeto e proposta em até 1 dia útil, ou fale com um engenheiro da A12 pelo WhatsApp.",
      menu="contato", sem_chamada=True, jsonld=[ld(migalhas(("Contato", "/contato")))])

# ---- briefings técnicos ----
def foto_briefing(nome):
    """Recorte 3:1 leve da imagem do portfólio para o topo da etapa."""
    destino = os.path.join(RAIZ, "images", "briefing", nome + ".jpg")
    if not os.path.exists(destino):
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        im = Image.open(os.path.join(RAIZ, "images", nome + ".jpg")).convert("RGB")
        h = round(im.width / 3)
        y = round((im.height - h) * briefings.CORTE.get(nome, .5))
        im.crop((0, y, im.width, y + h)).resize((1200, 400), Image.LANCZOS).save(destino, quality=80, progressive=True)
    return f"/images/briefing/{nome}.jpg"

for b in briefings.TODOS:
    etapas = [dict(e, foto=[foto_briefing(e["foto"][0]), e["foto"][1]]) if e.get("foto") else e for e in b["etapas"]]
    il = {k: (f'<img src="{ilustracoes.FOTOS[k]}" alt="" loading="lazy">' if k in ilustracoes.FOTOS else ilustracoes.svg(k)) for k in briefings.usadas(b)}
    dados = json.dumps({"tipo": b["tipo"], "nome": b["nome"], "etapas": etapas, "ilustracoes": il, "wpp": C.WPP, "zap": C.EMPRESA["tel_link"]},
                       ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    gerar("briefing.html", b["slug"] + ".html", "/" + b["slug"], b["titulo"], b["desc"], menu="contato", sem_chamada=True, b=b, dados=dados, sitemap=False, robots="noindex, nofollow",
          jsonld=[ld(migalhas(("Contato", "/contato"), (b["nome"], "/" + b["slug"])))])

gerar("privacidade.html", "privacidade.html", "/privacidade", "Política de Privacidade | A12 Engenharia",
      "Como a A12 Engenharia trata os dados enviados pelo site, conforme a LGPD.", sitemap=False, sem_chamada=True)

gerar("artigos.html", "artigos.html", "/artigos", "Artigos sobre Projetos Complementares e BIM | A12 Engenharia",
      "Artigos práticos sobre projetos elétricos, hidrossanitários, estruturais, BIM e compatibilização para arquitetos, engenheiros e construtoras.",
      menu="artigos", artigos=artigos, jsonld=[ld(migalhas(("Artigos", "/artigos")))])

for a in artigos:
    art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["titulo"], "description": a["resumo"],
           "datePublished": a["data_iso"], "dateModified": a["data_iso"], "inLanguage": "pt-BR",
           "author": {"@type": "Person", "name": "Guilherme Gouvêa", "jobTitle": "Engenheiro Civil"},
           "publisher": {"@id": C.BASE + "/#empresa"}, "mainEntityOfPage": C.BASE + "/artigos/" + a["slug"]}
    gerar("artigo.html", f"artigos/{a['slug']}.html", f"/artigos/{a['slug']}", a["titulo"] + " | A12 Engenharia", a["resumo"],
          menu="artigos", a=a, og_tipo="article", jsonld=[ld(art), ld(migalhas(("Artigos", "/artigos"), (a["titulo"], "/artigos/" + a["slug"])))])

gerar("404.html", "404.html", "/404", "Página não encontrada | A12 Engenharia", "Página não encontrada.",
      sitemap=False, robots="noindex", sem_chamada=True)

# sitemap
with open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in paginas:
        f.write(f"  <url><loc>{C.BASE}{u}</loc><lastmod>{hoje.isoformat()}</lastmod></url>\n")
    f.write("</urlset>\n")

print(f"{len(paginas)} páginas, {len(projetos)} projetos, {len(artigos)} artigos")
