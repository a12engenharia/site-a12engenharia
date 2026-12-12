// Recebe o briefing de orçamento do site e envia por e-mail (Resend) com os anexos.
// Variáveis na Vercel: RESEND_API_KEY (obrigatória), EMAIL_DESTINO (opcional), EMAIL_REMETENTE (opcional).
const Busboy = require('busboy');

const LIMITE_TOTAL = 4 * 1024 * 1024; // a Vercel aceita ~4,5 MB por envio
const EXTENSOES = ['pdf', 'dwg', 'dxf', 'rvt', 'ifc', 'jpg', 'jpeg', 'png', 'zip'];

function lerFormulario(req) {
  return new Promise((resolve, reject) => {
    const campos = {}; const arquivos = []; let total = 0; let estourou = false;
    const bb = Busboy({ headers: req.headers, limits: { fileSize: LIMITE_TOTAL, files: 10, fields: 40 } });
    bb.on('field', (nome, valor) => {
      if (campos[nome] !== undefined) campos[nome] = [].concat(campos[nome], valor); else campos[nome] = valor;
    });
    bb.on('file', (nome, stream, info) => {
      const ext = (info.filename || '').split('.').pop().toLowerCase();
      const partes = [];
      let cortado = false;
      stream.on('limit', () => { cortado = true; estourou = true; });
      stream.on('data', (d) => { total += d.length; if (total > LIMITE_TOTAL) estourou = true; else partes.push(d); });
      stream.on('end', () => {
        if (info.filename && EXTENSOES.includes(ext) && !estourou && !cortado)
          arquivos.push({ filename: info.filename, content: Buffer.concat(partes).toString('base64') });
      });
    });
    bb.on('close', () => resolve({ campos, arquivos, estourou }));
    bb.on('error', reject);
    req.pipe(bb);
  });
}

const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

module.exports = async (req, res) => {
  if (req.method !== 'POST') { res.statusCode = 405; return res.end(); }
  const chave = process.env.RESEND_API_KEY;
  if (!chave) { res.statusCode = 503; res.setHeader('content-type', 'application/json'); return res.end(JSON.stringify({ ok: false, erro: 'nao_configurado' })); }
  try {
    const { campos, arquivos, estourou } = await lerFormulario(req);
    if (campos.site) { res.statusCode = 200; return res.end('{"ok":true}'); } // armadilha anti-robô
    if (!campos.nome || !campos.email || !campos.telefone) { res.statusCode = 400; return res.end('{"ok":false,"erro":"campos"}'); }
    const ordem = [['Nome', 'nome'], ['E-mail', 'email'], ['WhatsApp / telefone', 'telefone'], ['Empresa', 'empresa'], ['Perfil', 'perfil'],
      ['Cidade da obra', 'cidade'], ['Tipo de obra', 'tipo'], ['Área (m²)', 'area'], ['Pavimentos', 'pavimentos'],
      ['Disciplinas', 'disciplinas'], ['Etapa da arquitetura', 'etapa'], ['Prazo desejado', 'prazo'], ['Link dos arquivos', 'link'], ['Observações', 'mensagem']];
    const linhas = ordem.filter(([, k]) => campos[k] && String(campos[k]).trim())
      .map(([r, k]) => `<tr><td style="padding:6px 12px 6px 0;color:#566174;vertical-align:top;white-space:nowrap">${r}</td><td style="padding:6px 0;color:#12233f"><b>${esc([].concat(campos[k]).join(', '))}</b></td></tr>`).join('');
    const quando = new Date().toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' });
    const html = `<div style="font-family:Arial,sans-serif;font-size:15px">
      <h2 style="color:#12233f">Novo pedido de orçamento pelo site</h2>
      <p style="color:#566174">Recebido em ${quando}. Responda este e-mail para falar direto com o cliente.</p>
      <table>${linhas}</table>
      <p style="color:#566174">${arquivos.length ? arquivos.length + ' arquivo(s) anexado(s).' : 'Nenhum arquivo anexado.'}${estourou ? ' <b style="color:#b00">Atenção: parte dos arquivos passou do limite de 4 MB e não foi anexada. Peça os arquivos ao cliente.</b>' : ''}</p></div>`;
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { Authorization: `Bearer ${chave}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        from: process.env.EMAIL_REMETENTE || 'Site A12 Engenharia <onboarding@resend.dev>',
        to: [process.env.EMAIL_DESTINO || 'contato@a12engenharia.com.br'],
        reply_to: campos.email,
        subject: `Orçamento pelo site: ${campos.nome}${campos.cidade ? ' · ' + campos.cidade : ''}`,
        html, attachments: arquivos,
      }),
    });
    res.setHeader('content-type', 'application/json');
    if (!r.ok) { res.statusCode = 502; return res.end(JSON.stringify({ ok: false, erro: 'envio' })); }
    res.statusCode = 200; return res.end(JSON.stringify({ ok: true, anexos: arquivos.length, estourou }));
  } catch (e) {
    res.statusCode = 500; res.setHeader('content-type', 'application/json'); return res.end(JSON.stringify({ ok: false, erro: 'interno' }));
  }
};
