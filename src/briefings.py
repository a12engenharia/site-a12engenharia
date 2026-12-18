"""Perguntas dos briefings técnicos. Para mudar uma pergunta, edite aqui e rode o build.py.
tipo: text, email, tel, area, one (escolha única), many (várias).  op: lista de opções ou (opção, ilustração).
se=(pergunta, resposta) só mostra quando a resposta for essa.  outro=opção que abre campo de texto.  livre=True: opcional."""

ORIENTA = "Preciso de orientação"
SIM = ["Sim", "Não", "Deixar previsão"]
SN = ["Sim", "Não"]

def Q(id, t, tipo, op=None, **x):
    d = {"id": id, "t": t, "tipo": tipo, **x}
    if op:
        d["op"] = [(o + (None,) * (3 - len(o))) if isinstance(o, tuple) else (o, None, None) for o in op]
    return d

IDENT = [
    Q("nome", "Nome completo", "text"),
    Q("email", "E-mail", "email"),
    Q("telefone", "WhatsApp", "tel"),
    Q("endereco", "Endereço completo da obra, com cidade e estado", "text"),
]
OBS = Q("obs", "Existe alguma necessidade, preferência ou informação adicional que gostaria de compartilhar com a equipe?", "area", livre=True)
LINK = Q("link", "Arquivos maiores que 50 MB? Cole aqui um link (Google Drive, WeTransfer, Dropbox)", "text", livre=True)

HIDRO = {
 "slug": "briefing-hidrossanitario", "tipo": "hidrossanitario", "nome": "Briefing do projeto hidrossanitário",
 "titulo": "Briefing do projeto hidrossanitário | A12 Engenharia",
 "desc": "Preencha o briefing do projeto hidrossanitário da sua obra: água fria e quente, esgoto, água da chuva e piscina, com envio dos arquivos pelo site.",
 "lead": "Conte como você quer a hidráulica da sua obra. Leva cerca de 10 minutos, e as respostas ficam salvas neste aparelho se você precisar parar.",
 "etapas": [
  {"t": "Identificação", "d": "Seus dados e a localização da obra.", "foto": ("farol-itatiba-hidrossanitario-bim-visao-geral", "Projeto Farol, Itatiba/SP"), "qs": IDENT},
  {"t": "O que reunir antes", "d": "Estes itens agilizam o projeto e evitam retrabalho. Não precisa ter tudo agora.", "listas": [
    ("Documentos", ["Projeto arquitetônico executivo ou legal, na última revisão, de preferência em DWG, RVT ou IFC.", "Modelo 3D da arquitetura (SketchUp ou similar), se houver.", "Plantas de fôrmas do projeto estrutural, se houver.", "Levantamento topográfico do terreno, com níveis e a posição da rua.", "Projeto ou diretrizes da piscina, se houver."]),
    ("Definições", ["Posição das louças, metais, pias e tanques em planta.", "Local do hidrômetro e, se houver, da ligação de esgoto na rua.", "Sistema de aquecimento de água pretendido.", "Modelos de chuveiros, banheiras e metais já escolhidos, porque a vazão muda o dimensionamento."])]},
  {"t": "Entrada e reserva de água", "d": "De onde vem a água e onde ela fica armazenada.", "foto": ("projeto-ht-8", "Residência HT, Ubatuba/SP"), "qs": [
    Q("origem", "De onde virá a água da edificação?", "many", [("Rede pública", "rede_publica"), ("Poço artesiano", "poco"), ("Nascente ou mina", "nascente"), ("Ainda não definido", "duvida")]),
    Q("reserva", "Como prefere armazenar a água?", "one", [("Caixa d'água na cobertura", "caixa_sup"), ("Cisterna e caixa na cobertura", "cisterna"), ("Torre externa", "torre"), (ORIENTA, "duvida")]),
    Q("pressao", "Como prefere a pressão da água nos chuveiros e torneiras?", "one", [("Por gravidade", "press_grav"), ("Pressurizada com bomba", "press_bomba"), (ORIENTA, "duvida")])]},
  {"t": "Água quente", "d": "Sistema de aquecimento, pontos atendidos e recirculação.", "foto": ("farol-itatiba-casa-de-maquinas-boiler", "Projeto Farol, Itatiba/SP"), "qs": [
    Q("aquecimento", "Qual sistema de aquecimento pretende usar?", "many", [
      ("Solar com boiler", "solar", "O sol aquece a água, que fica guardada no boiler."),
      ("Solar com apoio elétrico", "solar_apoio", "Em dias nublados ou de muito uso, uma resistência no boiler liga sozinha e garante a água quente."),
      ("Aquecedor a gás", "gas"),
      ("Bomba de calor", "bomba_calor", "Aparelho que aquece a água com o calor do ar, gastando pouca energia."),
      ("Boiler elétrico", "boiler_eletrico"), ("Chuveiro elétrico", "chuveiro_eletrico"), (ORIENTA, "duvida")]),
    Q("pontos_quente", "Quais pontos devem ter água quente?", "many", ["Chuveiros", "Lavatórios", "Pia da cozinha", "Área gourmet", "Lavanderia", "Banheira", "Ducha higiênica", "Nenhum", "A critério do projetista"]),
    Q("pontos_quente_obs", "Quer comentar algo sobre os pontos de água quente?", "text", livre=True),
    Q("recirculacao", "Deseja recirculação, para a água quente chegar mais rápido aos pontos?", "one", [("Sim", "recirc"), ("Não", "nao"), (ORIENTA, "duvida")]),
    Q("rec_acion", "Como a recirculação deve ser acionada?", "one", [
      ("Programada por horário", "rec_horario", "Liga sozinha nos horários escolhidos, como de manhã e à noite."),
      ("Minuteira", "rec_minuteira", "Um botão liga a bomba por alguns minutos antes do banho."),
      ("Automatizada (Alexa ou similar)", "rec_voz", "Liga por comando de voz ou pelo celular."),
      (ORIENTA, "duvida")], se=("recirculacao", "Sim"))]},
  {"t": "Banheiros", "d": "Louças, metais e registros mudam a tubulação dentro das paredes e do piso.", "foto": ("projeto-cf-4", "Residência CM, São José dos Campos/SP"), "qs": [
    Q("bacia", "Qual tipo de bacia sanitária será usado?", "many", [("Caixa acoplada", "bacia_acoplada"), ("Caixa embutida na parede", "bacia_embutida"), ("Válvula de descarga", "bacia_valvula"), ("Ainda não definido", "duvida")]),
    Q("chuveiro", "Qual tipo de chuveiro será usado?", "many", [
      ("De parede", "ducha_parede", "A ducha fica presa na parede."),
      ("De teto", "ducha_teto", "A ducha fica no teto e a água cai na vertical."),
      ("Fixo e chuveirinho de mão", "ducha_manual", "Além da ducha fixa, um chuveirinho com mangueira para segurar na mão."),
      ("Ainda não definido", "duvida")]),
    Q("registro_tipo", "Como serão os registros do chuveiro?", "one", [
      ("Registro duplo", "reg_duplo", "Um registro para a água quente e outro para a fria."),
      ("Monocomando", "reg_mono", "Uma única alavanca controla a vazão e a temperatura."),
      ("Ainda não definido", "duvida")]),
    Q("registro_local", "Onde ficarão os registros gerais do banheiro?", "one", [
      ("Dentro do box", "reg_box", "Na parede do chuveiro, de fácil acesso."),
      ("Escondidos sob a bancada", "reg_bancada", "Dentro do gabinete da pia, fora da vista."),
      ("A critério do projetista", "duvida")]),
    Q("modelo_metais", "Já escolheu a marca ou o modelo dos chuveiros e metais? Quais?", "text", livre=True),
    Q("banho_extra", "O que mais haverá nos banheiros?", "many", [("Ducha higiênica", "ducha_hig"), ("Banheira ou hidromassagem", "banheira"), ("Ralo linear", "ralo_linear"), ("Nenhum destes", "nao")]),
    Q("banho_obs", "Quer acrescentar algo sobre os banheiros?", "text", livre=True)]},
  {"t": "Cozinha, serviço e área externa", "d": "Cada equipamento precisa do seu ponto de água, esgoto ou dreno.", "foto": ("projeto-as-5", "Residência AS, Ipirá/BA"), "qs": [
    Q("equip", "Quais pontos e equipamentos devem ser previstos?", "many", [("Lava-louças", "lava_loucas"), ("Geladeira com água", "geladeira_agua"), ("Filtro ou purificador", "filtro"), ("Triturador de alimentos", "triturador"), ("Máquina de lavar convencional", "maquina_lavar"), ("Lava e seca", "lava_seca", "A instalação é diferente da máquina convencional."), ("Tanque", "tanque"), ("Pia na área gourmet", "gourmet"), ("Torneiras de jardim", "torneira_jardim"), ("Chuveirão externo", "chuveirao"), ("Irrigação automatizada", "irrigacao"), ("Outro equipamento", "duvida")], outro="Outro equipamento", rotulo="Informe quais equipamentos"),
    Q("torneiras", "As torneiras da cozinha, da área gourmet e da lavanderia serão de bancada ou de parede?", "one", [
      ("De bancada", "torneira_bancada", "A torneira sai do tampo da pia."),
      ("De parede", "torneira_parede", "A torneira sai da parede, acima da pia."),
      ("Depende do ambiente", "duvida", "Explique no campo abaixo."), ("Ainda não definido", "duvida")]),
    Q("metais_obs", "Quer comentar algo sobre as torneiras e os metais?", "text", livre=True),
    Q("ar", "Haverá ar-condicionado, com dreno a prever no projeto?", "one", [("Sim", "ar_cond"), ("Não", "nao"), ("Deixar previsão", "duvida")]),
    Q("ar_amb", "Em quais ambientes haverá ar-condicionado?", "many", ["Quartos", "Sala de estar", "Sala de jantar", "Escritório", "Cozinha", "Área gourmet", "Outros ambientes"], se=("ar", "Sim"), outro="Outros ambientes", rotulo="Especifique os ambientes")]},
  {"t": "Esgoto", "d": "Para onde o esgoto será levado.", "foto": ("toscana-adm-6", "Cond. Reserva Toscana, Manhuaçu/MG"), "qs": [
    Q("esgoto", "Qual será o destino do esgoto?", "one", [("Rede pública", "esg_rede"), ("Fossa, filtro e sumidouro", "esg_fossa"), ("Estação de tratamento compacta", "esg_ete"), ("Não sei informar", "duvida")]),
    Q("nivel", "Alguma parte da edificação ficará abaixo do nível da rua?", "one", ["Sim", "Não", "Não sei informar"], dica="Se ficar abaixo, pode ser necessário bombear o esgoto ou a água da chuva."),
    Q("nivel_qual", "Quais ambientes ficarão abaixo do nível da rua?", "text", se=("nivel", "Sim"))]},
  {"t": "Água da chuva", "d": "Captação na cobertura, destino e reaproveitamento.", "foto": ("projeto-vp-2", "Residência VP, Paraibuna/SP"), "qs": [
    Q("cobertura", "Como será a captação da água na cobertura?", "many", [("Calha com condutor aparente", "calha"), ("Calha escondida na platibanda", "platibanda"), ("Laje impermeabilizada com ralos", "laje_ralo"), ("Ainda não definido", "duvida")]),
    Q("destino_chuva", "Para onde a água da chuva poderá ser levada?", "one", ["Sarjeta ou rua", "Rede pluvial", "Infiltração no terreno", "Não sei informar"]),
    Q("reuso", "Deseja reaproveitar a água da chuva?", "one", [("Sim", "reuso"), ("Não", "nao"), ("Deixar previsão", "duvida")]),
    Q("reuso_uso", "Onde deseja usar a água reaproveitada?", "many", ["Irrigação", "Lavagem de pisos e carros", "Descargas", "Outro uso"], se=("reuso", "Sim"), outro="Outro uso", rotulo="Especifique o uso"),
    Q("retencao", "A prefeitura ou o condomínio exige reservatório de retenção?", "one", [("Sim", "retencao"), ("Não", "nao"), ("Não sei informar", "duvida")])]},
  {"t": "Piscina", "d": "Hidráulica da piscina e casa de máquinas.", "foto": ("projeto-ht-7", "Residência HT, Ubatuba/SP"), "qs": [
    Q("piscina", "Haverá piscina ou spa?", "one", SIM),
    Q("pisc_tipo", "Como será a piscina?", "many", [("Convencional", "pisc_conv"), ("Borda infinita", "pisc_inf"), ("Com prainha", "pisc_praia"), ("Spa ou hidromassagem", "pisc_spa")], se=("piscina", "Sim")),
    Q("pisc_medidas", "Quais as medidas aproximadas da piscina?", "text", se=("piscina", "Sim"), dica="Comprimento, largura e profundidade. Se ainda não souber, escreva “a definir”."),
    Q("pisc_aquec", "Como deseja aquecer a piscina?", "one", [
      ("Solar", "pisc_aq_solar"), ("Bomba de calor", "pisc_aq_bomba"),
      ("Misto: solar e bomba de calor", "pisc_aq_misto", "O solar aquece quando há sol, e a bomba de calor completa nos outros dias."),
      ("Elétrico", "pisc_aq_eletrico"), ("Quero aquecer, ainda sem sistema", "duvida"), ("Não aquecer", "nao")], se=("piscina", "Sim")),
    Q("pisc_maq", "Onde poderá ficar a casa de máquinas?", "text", se=("piscina", "Sim"))]},
  {"t": "Construção e tubulação", "d": "Como as tubulações vão passar pela obra.", "foto": ("projeto-ht-4", "Residência HT, Ubatuba/SP"), "qs": [
    Q("construtivo", "Qual será o sistema construtivo?", "one", ["Concreto armado e alvenaria", "Alvenaria estrutural", "Steel frame ou wood frame", "Ainda não definido", "Outro sistema"], outro="Outro sistema", rotulo="Qual sistema?"),
    Q("passagem", "Por onde prefere que as tubulações passem?", "many", [("Embutidas na parede", "tub_parede"), ("Em shafts", "tub_shaft"), ("Pelo entreforro", "tub_forro"), ("A critério do projetista", "duvida")]),
    Q("material", "Tem preferência de material para a tubulação de água quente?", "one", [
      ("CPVC", "tubo_cpvc", "Tubo rígido bege, unido com cola. É o mais usado em casas."),
      ("PPR", "tubo_ppr", "Tubo rígido unido por solda térmica, sem cola."),
      ("PEX", "tubo_pex", "Tubo flexível que faz curvas sem conexões."),
      ("Cobre", "tubo_cobre", "Tubo metálico, durável e de custo maior."),
      ("A critério do projetista", "duvida")])]},
  {"t": "Arquivos e observações", "d": "Anexe o que você já tem. O que faltar pode ser enviado depois.", "foto": ("farol-itatiba-banheiro-isometrico", "Projeto Farol, Itatiba/SP"),
   "arquivos": ["Projeto arquitetônico", "Modelo 3D", "Projeto estrutural", "Topografia do terreno", "Projeto da piscina", "Croquis, referências e outros"], "qs": [LINK, OBS]},
  {"t": "Revisão e envio", "d": "Confira as respostas antes de enviar.", "revisao": True},
 ]}

ELETRICO = {
 "slug": "briefing-eletrico", "tipo": "eletrico", "nome": "Briefing do projeto elétrico",
 "titulo": "Briefing do projeto elétrico | A12 Engenharia",
 "desc": "Preencha o briefing do projeto elétrico da sua obra: entrada de energia, tomadas, iluminação, climatização, fotovoltaico e automação, com envio dos arquivos pelo site.",
 "lead": "Conte como você quer a elétrica da sua obra. Leva cerca de 10 minutos, e as respostas ficam salvas neste aparelho se você precisar parar.",
 "etapas": [
  {"t": "Identificação", "d": "Seus dados e a localização da obra.", "foto": ("projeto-cc-6", "Residência CC, Paraibuna/SP"), "qs": IDENT},
  {"t": "O que reunir antes", "d": "Estes itens agilizam o projeto e evitam retrabalho. Não precisa ter tudo agora.", "listas": [
    ("Documentos", ["Projeto arquitetônico executivo aprovado (última revisão) ou projeto legal acompanhado do arquivo 3D, se houver.", "Plantas de fôrmas do projeto estrutural aprovadas.", "Diretrizes de telecomunicações, automação, sistema fotovoltaico e SPDA, se aplicáveis."]),
    ("Definições", ["Padrão de entrada de energia e sua localização no terreno.", "Posição e tipos de tomadas, interruptores e luminárias, de preferência em planta, com alturas e legendas.", "Layout de mobiliário e equipamentos.", "Acabamentos de interruptores, tomadas e luminárias.", "Lista preliminar de cargas: eletrodomésticos, climatização, aquecimento."])]},
  {"t": "Entrada de energia", "d": "Como a energia chegará ao imóvel.", "foto": ("projeto-cc-5", "Residência CC, Paraibuna/SP"), "qs": [
    Q("conc", "Qual é a concessionária de energia do imóvel?", "text"),
    Q("entrada", "Qual será o tipo de entrada de energia?", "one", [("Aérea", "ent_aerea"), ("Subterrânea", "ent_sub"), ("Ainda não definido", "duvida")]),
    Q("poste", "Em qual lado do terreno ficará o poste padrão de entrada?", "one", ["Lado direito", "Lado esquerdo", "Outro local", "Ainda não definido"], outro="Outro local", rotulo="Especifique a localização"),
    Q("tensao", "Qual é a tensão disponibilizada pela concessionária?", "one", ["127/220 V", "220 V", "Não sei informar"]),
    Q("padrao", "Existe preferência quanto ao padrão de fornecimento?", "one", ["Monofásico", "Bifásico", "Trifásico", ORIENTA])]},
  {"t": "Tomadas", "d": "A quantidade de pontos define o conforto no dia a dia.", "foto": ("projeto-vp-4", "Residência VP, Paraibuna/SP"), "qs": [
    Q("tom", "Qual padrão de distribuição de tomadas deseja?", "one", [("Padrão mínimo", "tom_min"), ("Acima da média", "tom_med"), ("Alta intensidade de tomadas", "tom_alta")]),
    Q("t127", "Deseja tomadas em 127 V?", "one", SN),
    Q("t127o", "Em quais ambientes deseja tomadas em 127 V?", "text", se=("t127", "Sim")),
    Q("croqui", "Enviará croqui ou planta com os pontos elétricos desejados?", "one", SN, nota=("Sim", "Você poderá anexar o arquivo na etapa de arquivos."))]},
  {"t": "Climatização", "d": "Onde o ar-condicionado será instalado ou previsto.", "qs": [
    Q("ac", "Deseja ar-condicionado?", "one", [("Sim", "ar_cond"), ("Não", "nao"), ("Deixar infraestrutura prevista", "duvida")]),
    Q("acamb", "Em quais ambientes deseja ar-condicionado?", "many", ["Quartos", "Sala de estar", "Sala de jantar", "Escritório", "Cozinha", "Outros ambientes"], se=("ac", "Sim"), outro="Outros ambientes", rotulo="Especifique os ambientes")]},
  {"t": "Telecomunicações", "d": "Internet, antena e interfone.", "qs": [
    Q("rede", "Deseja rede cabeada para internet?", "one", SIM),
    Q("star", "Deseja infraestrutura para Starlink?", "one", SIM),
    Q("inter", "Deseja interfone?", "one", SIM),
    Q("ant", "Deseja antena para TV?", "one", SIM),
    Q("antl", "Em quais locais deseja pontos de antena para TV?", "one", ["Todos os cômodos com previsão de TV", "Somente salas", "Outros locais"], se=("ant", "Sim"), outro="Outros locais", rotulo="Especifique os locais")]},
  {"t": "Iluminação", "d": "O estilo da iluminação muda a atmosfera e o detalhamento do projeto.", "qs": [
    Q("ilum", "Qual estilo de iluminação deseja?", "one", [("Básica funcional", "luz_basica"), ("Decorativa", "luz_decor"), ("Técnica", "luz_tecnica")]),
    Q("lumi", "Enviará projeto luminotécnico?", "one", SN)]},
  {"t": "Sistemas especiais", "d": "Itens que exigem alimentação ou infraestrutura elétrica própria.", "qs": [
    Q("ev", "Deseja carregador para veículo elétrico?", "one", [("Sim", "carro_ev"), ("Não", "nao"), ("Deixar previsão", "duvida")]),
    Q("bomba", "Haverá bombas de água?", "one", ["Sim", "Não", "Não sei informar"], dica="Exemplos: poço artesiano, água da chuva, cisterna e recalque."),
    Q("bombat", "Quais bombas de água haverá?", "many", ["Poço artesiano", "Recalque de reservatório", "Reaproveitamento de água da chuva", "Cisternas", "Outros"], se=("bomba", "Sim"), outro="Outros", rotulo="Especifique"),
    Q("press", "Haverá sistema de água pressurizada?", "one", SIM),
    Q("solar", "Deseja suporte elétrico para aquecimento solar?", "one", SIM),
    Q("irrig", "Deseja irrigação automatizada?", "one", SIM)]},
  {"t": "Circuitos importantes", "d": "Equipamentos que precisam de circuito dedicado.", "qs": [
    Q("equip", "Quais equipamentos devem ser considerados no projeto?", "many", [("Chuveiros elétricos", "chuveiro_eletrico"), ("Cooktop elétrico", "cooktop"), ("Cooktop de indução", "inducao"), ("Forno elétrico", "forno"), ("Lava-louças", "lava_loucas"), ("Lava e seca", "lava_seca"), ("Secadora independente", "secadora"), ("Triturador de alimentos", "triturador"), ("Geladeira duplex", "geladeira"), ("Aquecimento elétrico", "boiler_eletrico"), ("Recirculação de água quente", "recirc"), ("Churrasqueira elétrica", "churrasq"), ("Exaustor para churrasqueira", "exaustor"), ("Motor de espeto", "espeto"), ("Outro equipamento", "duvida")], outro="Outro equipamento", rotulo="Informe quais equipamentos")]},
  {"t": "Técnica construtiva", "d": "Como os eletrodutos devem ser distribuídos na obra.", "foto": ("projeto-cc-8", "Residência CC, Paraibuna/SP"), "qs": [
    Q("tec", "Existe preferência quanto à distribuição dos eletrodutos?", "many", [("Embutidos na laje", "tub_laje"), ("Pelo entreforro", "tub_forro_el"), ("Aparentes", "tub_aparente"), ("O máximo possível pelo piso", "tub_piso"), ("O mínimo possível pelo piso", "tub_laje"), ("A critério do projetista", "duvida")])]},
  {"t": "Sistema fotovoltaico", "d": "Geração de energia solar para a edificação.", "foto": ("projeto-cc-10", "Residência CC, Paraibuna/SP"), "qs": [
    Q("fv", "Haverá sistema de energia solar fotovoltaica?", "one", ["Sim", "Não", "Deixar apenas a previsão de infraestrutura"]),
    Q("fvt", "Qual sistema fotovoltaico pretende utilizar?", "one", [("On-grid: economia na conta de energia", "fv_on"), ("Off-grid: baterias e autonomia", "fv_off"), ("Híbrido: economia e baterias", "fv_hib"), ("Ainda não definido", "duvida")], se=("fv", "Sim")),
    Q("fvp", "Enviará o projeto do sistema fotovoltaico?", "one", SN, se=("fv", "Sim"))]},
  {"t": "Automação residencial", "d": "Sistemas integrados para controlar a casa.", "qs": [
    Q("au", "Haverá sistema de automação residencial?", "one", ["Sim", "Não", "Deixar apenas a previsão de infraestrutura"]),
    Q("aus", "Quais sistemas deseja automatizar?", "many", ["Iluminação", "Persianas e cortinas", "Climatização", "Áudio e vídeo", "Outros sistemas"], se=("au", "Sim"), outro="Outros sistemas", rotulo="Especifique os sistemas"),
    Q("aup", "Enviará o projeto ou as diretrizes de automação?", "one", SN, se=("au", "Sim"))]},
  {"t": "Arquivos e observações", "d": "Anexe o que você já tem. O que faltar pode ser enviado depois.",
   "arquivos": ["Projeto arquitetônico", "Modelo 3D", "Projeto estrutural", "Projeto luminotécnico", "Projeto de telecomunicações", "Projeto de automação", "Projeto fotovoltaico", "Croquis, referências e outros"], "qs": [LINK, OBS]},
  {"t": "Revisão e envio", "d": "Confira as respostas antes de enviar.", "revisao": True},
 ]}

# altura do recorte das fotos de topo (0 = em cima, 1 = embaixo)
CORTE = {"projeto-ht-8": .55, "projeto-cf-4": .6, "toscana-adm-6": .6, "projeto-vp-2": .75, "farol-itatiba-banheiro-isometrico": .55}

TODOS = [HIDRO, ELETRICO]

def usadas(b):
    return sorted({i for e in b["etapas"] for q in e.get("qs", []) for o in q.get("op", []) for i in [o[1]] if i} | {"duvida"})
