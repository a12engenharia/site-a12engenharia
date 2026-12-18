// Recebe os briefings do site da A12. Publicar com verify_jwt = false (o visitante do site não tem login).
// iniciar: valida, registra e devolve um endereço de envio para cada arquivo (bucket privado).
// concluir: confere os arquivos que chegaram e manda os e-mails (A12 e cliente).
// Segredos: RESEND_API_KEY, EMAIL_REMETENTE (domínio verificado no Resend), EMAIL_DESTINO (opcional).
const env = (k: string) => Deno.env.get(k) ?? "";
const BASE = env("SUPABASE_URL"), CHAVE = env("SUPABASE_SERVICE_ROLE_KEY"), BUCKET = "briefings";
const MAX = 50 * 1024 * 1024, MAX_ARQ = 30, MAX_HORA = 8, DIAS_LINK = 7, MAX_ANEXO = 20 * 1024 * 1024;
const EXT = ["pdf", "dwg", "dxf", "rvt", "ifc", "skp", "jpg", "jpeg", "png", "zip", "rar", "7z", "doc", "docx", "xls", "xlsx"];
const TIPOS = ["hidrossanitario", "eletrico", "orcamento"];
const ORIGENS = [/^https:\/\/(www\.)?a12engenharia\.com\.br$/, /^https:\/\/[a-z0-9-]+-a12engenharias-projects\.vercel\.app$/];

const cab = (o: string | null) => ({
  "content-type": "application/json", "vary": "origin",
  ...(o && ORIGENS.some((r) => r.test(o)) ? { "access-control-allow-origin": o, "access-control-allow-headers": "content-type", "access-control-allow-methods": "POST, OPTIONS" } : {}),
});
const sb = (caminho: string, init: RequestInit = {}) =>
  fetch(BASE + caminho, { ...init, headers: { apikey: CHAVE, authorization: `Bearer ${CHAVE}`, "content-type": "application/json", ...(init.headers ?? {}) } });
const sbJson = async (caminho: string, init: RequestInit = {}) => {
  const r = await sb(caminho, init);
  if (!r.ok) throw new Error(`${caminho.split("?")[0]} ${r.status}`);
  return r.status === 204 ? null : await r.json().catch(() => null);
};
const txt = (v: unknown, n: number) => String(v ?? "").replace(/[\u0000-\u0008\u000b-\u001f]/g, " ").trim().slice(0, n);
const esc = (s: unknown) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]!));
const hash = async (s: string) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s + CHAVE.slice(-16))))].slice(0, 12).map((b) => b.toString(16).padStart(2, "0")).join("");
const limpo = (nome: string) => nome.normalize("NFKD").replace(/[^a-zA-Z0-9._-]+/g, "-").replace(/^[.-]+/, "").slice(-90) || "arquivo";

class Erro extends Error { constructor(public cod: string, public st = 400) { super(cod); } }

type Arq = { nome: string; tamanho: number; categoria: string; caminho: string; chegou?: boolean };
type Reg = { id: string; protocolo: string; titulo: string; nome: string; email: string; telefone: string; local: string; respostas: { etapa: string; pergunta: string; resposta: string }[]; arquivos: Arq[]; situacao: string; aviso_email: string };

async function iniciar(c: any, ip: string) {
  if (c.site) return { id: crypto.randomUUID(), protocolo: "A12-0", envios: [] }; // armadilha para robôs
  const nome = txt(c.contato?.nome, 160), email = txt(c.contato?.email, 160), telefone = txt(c.contato?.telefone, 40), local = txt(c.contato?.local, 300);
  if (!TIPOS.includes(c.tipo) || !nome || !/^[^\s@<>,;]+@[^\s@<>,;]+\.[^\s@<>,;]+$/.test(email)) throw new Erro("campos");
  const respostas = (Array.isArray(c.respostas) ? c.respostas : []).slice(0, 80).map((r: any) => ({ etapa: txt(r?.etapa, 80), pergunta: txt(r?.pergunta, 300), resposta: txt(r?.resposta, 3000) }));
  const entrada = Array.isArray(c.arquivos) ? c.arquivos : [];
  if (entrada.length > MAX_ARQ) throw new Erro("arquivos");
  const id = crypto.randomUUID();
  const arquivos: Arq[] = entrada.map((a: any, i: number) => {
    const n = txt(a?.nome, 200), t = Number(a?.tamanho);
    if (!EXT.includes(n.split(".").pop()!.toLowerCase()) || !(t > 0 && t <= MAX)) throw new Erro("arquivos");
    return { nome: n, tamanho: t, categoria: txt(a?.categoria, 80), caminho: `${id}/${String(i + 1).padStart(2, "0")}-${limpo(n)}` };
  });
  const origem_hash = await hash(ip), desde = new Date(Date.now() - 36e5).toISOString();
  const recentes = await sbJson(`/rest/v1/site_briefings?select=id&origem_hash=eq.${origem_hash}&criado_em=gte.${encodeURIComponent(desde)}&limit=${MAX_HORA}`);
  if (recentes.length >= MAX_HORA) throw new Erro("limite", 429);
  const protocolo = `A12-${new Date().toISOString().slice(2, 10).replace(/-/g, "")}-${id.slice(0, 5).toUpperCase()}`;
  const titulo = { hidrossanitario: "Briefing do projeto hidrossanitário", eletrico: "Briefing do projeto elétrico", orcamento: "Pedido de orçamento" }[c.tipo as string];
  await sbJson("/rest/v1/site_briefings", { method: "POST", headers: { prefer: "return=minimal" }, body: JSON.stringify({ id, protocolo, tipo: c.tipo, titulo, nome, email, telefone, local, respostas, arquivos, origem_hash }) });
  const envios = await Promise.all(arquivos.map(async (a) => {
    const d = await sbJson(`/storage/v1/object/upload/sign/${BUCKET}/${a.caminho}`, { method: "POST", headers: { "x-upsert": "true" }, body: "{}" });
    return `${BASE}/storage/v1${d.url}`;
  }));
  return { id, protocolo, envios };
}

function tabela(r: Reg) {
  let etapa = "", h = "";
  for (const x of r.respostas) {
    if (x.etapa !== etapa) { etapa = x.etapa; h += `<tr><td colspan="2" style="padding:22px 0 6px;border-bottom:2px solid #b8913a;color:#12233f"><b>${esc(etapa)}</b></td></tr>`; }
    h += `<tr><td style="padding:8px 16px 8px 0;color:#566174;vertical-align:top;width:48%;border-bottom:1px solid #e3e7ee">${esc(x.pergunta)}</td><td style="padding:8px 0;color:#12233f;vertical-align:top;border-bottom:1px solid #e3e7ee">${esc(x.resposta).replace(/\n/g, "<br>")}</td></tr>`;
  }
  return `<table style="border-collapse:collapse;width:100%;max-width:680px">${h}</table>`;
}
const tam = (n: number) => n > 1048576 ? (n / 1048576).toFixed(1).replace(".", ",") + " MB" : Math.ceil(n / 1024) + " KB";
const corpo = (h: string) => `<div style="font:15px/1.6 Arial,sans-serif;color:#1d2738;max-width:680px">${h}</div>`;

async function email(m: Record<string, unknown>, chaveUnica: string) {
  const r = await fetch("https://api.resend.com/emails", { method: "POST", headers: { authorization: `Bearer ${env("RESEND_API_KEY")}`, "content-type": "application/json", "idempotency-key": chaveUnica }, body: JSON.stringify({ from: env("EMAIL_REMETENTE") || "Site A12 Engenharia <onboarding@resend.dev>", ...m }) });
  if (!r.ok) console.error("resend", r.status, (await r.text()).slice(0, 300));
  return r.ok;
}

async function avisar(r: Reg) {
  if (!env("RESEND_API_KEY")) return "nao_configurado";
  const destino = env("EMAIL_DESTINO") || "contato@a12engenharia.com.br";
  const ok = r.arquivos.filter((a) => a.chegou), faltou = r.arquivos.filter((a) => !a.chegou);
  let links: { nome: string; categoria: string; tamanho: number; url: string }[] = [];
  if (ok.length) {
    const ass = await sbJson(`/storage/v1/object/sign/${BUCKET}`, { method: "POST", body: JSON.stringify({ expiresIn: DIAS_LINK * 86400, paths: ok.map((a) => a.caminho) }) });
    links = ok.map((a) => ({ ...a, url: `${BASE}/storage/v1${ass.find((s: any) => s.path === a.caminho)?.signedURL}&download=${encodeURIComponent(a.nome)}` }));
  }
  const lista = links.length ? `<h3 style="color:#12233f">Arquivos</h3><ul>${links.map((a) => `<li><b>${esc(a.categoria)}:</b> <a href="${esc(a.url)}">${esc(a.nome)}</a> (${tam(a.tamanho)})</li>`).join("")}</ul><p style="color:#566174">Os links valem por ${DIAS_LINK} dias. Depois disso, os arquivos continuam guardados no A12 Hub (Supabase, pasta briefings/${r.id}).</p>` : "<p>O cliente não anexou arquivos.</p>";
  const alerta = faltou.length ? `<p style="color:#b42318"><b>Não chegaram:</b> ${faltou.map((a) => esc(a.nome)).join(", ")}. Peça ao cliente.</p>` : "";
  // até 20 MB no total, os arquivos também vão anexados no e-mail
  const anexa = links.reduce((s, a) => s + a.tamanho, 0) <= MAX_ANEXO;
  const msg = {
    to: [destino], reply_to: r.email, subject: `${r.titulo}: ${r.nome} (${r.protocolo})`.replace(/[\r\n]+/g, " "),
    html: corpo(`<h2 style="color:#12233f">${esc(r.titulo)}</h2><p><b>${esc(r.nome)}</b><br>${esc(r.email)}<br>${esc(r.telefone)}<br>${esc(r.local)}</p><p style="color:#566174">Protocolo ${r.protocolo}. Responda este e-mail para falar direto com o cliente.</p>${lista}${alerta}${tabela(r)}`),
  };
  // o Resend recusa alguns formatos como anexo: nesse caso o e-mail vai só com os links
  let a12 = anexa && links.length > 0 && await email({ ...msg, attachments: links.map((a) => ({ filename: a.nome, path: a.url })) }, `${r.id}-a12-anexos`);
  if (!a12) a12 = await email(msg, `${r.id}-a12`);
  const cliente = await email({
    to: [r.email], reply_to: destino, subject: `Recebemos o seu pedido (${r.protocolo}) | A12 Engenharia`,
    html: corpo(`<h2 style="color:#12233f">Recebemos o seu pedido</h2><p>Olá, ${esc(r.nome.split(" ")[0])}. Obrigado por contar sobre a sua obra. Vamos analisar as informações e falar com você em até 1 dia útil.</p><p>Protocolo: <b>${r.protocolo}</b></p>${ok.length ? `<p>Arquivos recebidos: ${ok.map((a) => esc(a.nome)).join(", ")}</p>` : ""}${tabela(r)}<p style="margin-top:24px">A12 Engenharia<br>(12) 97402-2062</p>`),
  }, `${r.id}-cliente`);
  return a12 ? (cliente ? "enviado" : "so_a12") : "falhou";
}

async function concluir(c: any) {
  const id = String(c.id ?? "");
  if (!/^[0-9a-f-]{36}$/.test(id)) throw new Erro("campos");
  const [r]: Reg[] = await sbJson(`/rest/v1/site_briefings?id=eq.${id}&select=*`);
  if (!r) throw new Erro("nao_encontrado", 404);
  if (r.situacao === "recebido") return {};
  if (r.arquivos.length) {
    const l = await sbJson(`/storage/v1/object/list/${BUCKET}`, { method: "POST", body: JSON.stringify({ prefix: id, limit: 100 }) });
    const tem = new Set(l.map((o: any) => `${id}/${o.name}`));
    r.arquivos = r.arquivos.map((a) => ({ ...a, chegou: tem.has(a.caminho) }));
  }
  // só quem muda de "enviando" para "recebido" manda os e-mails
  const mudou = await sbJson(`/rest/v1/site_briefings?id=eq.${id}&situacao=eq.enviando`, { method: "PATCH", headers: { prefer: "return=representation" }, body: JSON.stringify({ situacao: "recebido", recebido_em: new Date().toISOString(), arquivos: r.arquivos }) });
  if (!mudou.length) return {};
  const aviso = await avisar(r).catch((e) => { console.error("aviso", String(e)); return "falhou"; });
  await sb(`/rest/v1/site_briefings?id=eq.${id}`, { method: "PATCH", headers: { prefer: "return=minimal" }, body: JSON.stringify({ aviso_email: aviso }) });
  return {};
}

Deno.serve(async (req: Request) => {
  const h = cab(req.headers.get("origin"));
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: h });
  const resp = (d: unknown, s = 200) => new Response(JSON.stringify(d), { status: s, headers: h });
  if (req.method !== "POST") return resp({ ok: false }, 405);
  if (!h["access-control-allow-origin" as keyof typeof h]) return resp({ ok: false, erro: "origem" }, 403);
  try {
    const bruto = await req.text();
    if (bruto.length > 300_000) throw new Erro("tamanho", 413);
    const c = JSON.parse(bruto);
    const ip = (req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim();
    const r = c.acao === "iniciar" ? await iniciar(c, ip) : c.acao === "concluir" ? await concluir(c) : null;
    return r ? resp({ ok: true, ...r }) : resp({ ok: false, erro: "acao" }, 400);
  } catch (e) {
    if (e instanceof Erro) return resp({ ok: false, erro: e.cod }, e.st);
    console.error(String(e));
    return resp({ ok: false, erro: e instanceof SyntaxError ? "campos" : "interno" }, e instanceof SyntaxError ? 400 : 500);
  }
});
