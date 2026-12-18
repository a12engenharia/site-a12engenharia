(function(){
  var B=JSON.parse(document.getElementById('briefing-dados').textContent),S=B.etapas,IL=B.ilustracoes;
  var CH='a12_briefing_'+B.tipo+'_v1',A={},F={},EF={},passo=0,maior=0,mostraErro=false,enviando=false;
  var $=function(i){return document.getElementById(i)},corpo=$('b-corpo'),nav=$('b-nav'),trilho=$('b-trilho'),topo=$('b-topo'),aviso=$('b-aviso');
  var esc=function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
  function vis(q){if(!q.se)return true;var v=A[q.se[0]];return Array.isArray(v)?v.indexOf(q.se[1])>-1:v===q.se[1]}
  function outro(q){return q.outro&&(q.tipo==='many'?(A[q.id]||[]).indexOf(q.outro)>-1:A[q.id]===q.outro)}
  function falta(q){if(!vis(q))return'';var v=A[q.id];
    if(q.tipo==='email'&&v&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()))return'Informe um e-mail válido.';
    if(q.tipo==='tel'&&v&&v.replace(/\D/g,'').length<10)return'Informe o número com DDD.';
    if(q.livre)return'';
    if(q.tipo==='many'){if(!v||!v.length)return'Escolha ao menos uma opção.'}else if(!v||!String(v).trim())return q.op?'Escolha uma opção.':'Preencha este campo.';
    if(outro(q)&&!(A[q.id+'_o']||'').trim())return'Especifique para continuar.';return''}
  function pend(i){return(S[i].qs||[]).some(function(q){return falta(q)})}
  function salva(){try{localStorage.setItem(CH,JSON.stringify({A:A,passo:passo,maior:maior}))}catch(e){}}
  try{var d=JSON.parse(localStorage.getItem(CH)||'null');if(d){A=d.A||{};passo=Math.min(d.passo||0,S.length-1);maior=Math.min(d.maior||passo,S.length-1)}}catch(e){}
  var mb=function(n){return n>1048576?(n/1048576).toFixed(1).replace('.',',')+' MB':Math.ceil(n/1024)+' KB'};
  function todos(){var r=[];S.forEach(function(s){(s.arquivos||[]).forEach(function(c,j){(F[j]||[]).forEach(function(f){r.push({categoria:c,file:f})})})});return r}

  function pergunta(q){if(!vis(q))return'';var v=A[q.id],m=q.tipo==='many',e=mostraErro&&falta(q),eid='e-'+q.id,tem=q.op&&q.op.some(function(o){return o[1]});
    var h='<div class="bq'+(e?' ruim':'')+'" data-q="'+q.id+'">';
    var rot=esc(q.t)+(q.livre?' <span class="opc">(opcional)</span>':'')+(m?' <span class="opc">(pode marcar mais de uma)</span>':'');
    var ds=e?' aria-invalid="true" aria-describedby="'+eid+'"':'';
    if(q.op)h+='<fieldset'+ds+'><legend>'+rot+'</legend>';else h+='<label for="c-'+q.id+'">'+rot+'</label>';
    if(q.dica)h+='<p class="dica">'+esc(q.dica)+'</p>';
    if(q.op){h+='<div class="ops'+(tem?' ilus':'')+'">'+q.op.map(function(o){var on=m?(v||[]).indexOf(o[0])>-1:v===o[0];
        return'<label class="op'+(on?' on':'')+'"><input type="'+(m?'checkbox':'radio')+'" name="'+q.id+'" data-id="'+q.id+'" value="'+esc(o[0])+'"'+(on?' checked':'')+'>'+(tem?'<span class="il">'+IL[o[1]||'duvida']+'</span>':'')+'<span class="ro"><i class="'+(m?'qd':'')+'"></i><span>'+esc(o[0])+(o[2]?'<small class="od">'+esc(o[2])+'</small>':'')+'</span></span></label>'}).join('')+'</div>';
      if(outro(q))h+='<input class="ci" type="text" data-id="'+q.id+'_o" aria-label="'+esc(q.rotulo)+'" placeholder="'+esc(q.rotulo)+'" value="'+esc(A[q.id+'_o'])+'" maxlength="300">';
      if(q.nota&&v===q.nota[0])h+='<p class="nota">'+esc(q.nota[1])+'</p>';h+='</fieldset>'}
    else if(q.tipo==='area')h+='<textarea class="ci" id="c-'+q.id+'" rows="5" data-id="'+q.id+'" maxlength="3000">'+esc(v)+'</textarea>';
    else h+='<input class="ci" id="c-'+q.id+'" type="'+q.tipo+'" data-id="'+q.id+'" value="'+esc(v)+'" maxlength="300" autocomplete="'+({nome:'name',email:'email',telefone:'tel'}[q.id]||'off')+'"'+ds+(q.tipo==='tel'?' placeholder="(00) 00000-0000"':'')+'>';
    return h+(e?'<p class="be" id="'+eid+'">'+e+'</p>':'')+'</div>'}

  function resp(q){var v=A[q.id];if(v==null||!v.length)return'';var f=function(x){return x===q.outro?x+': '+(A[q.id+'_o']||''):x};return q.tipo==='many'?v.map(f).join(', '):f(v)}
  function arquivos(s){return'<p class="dica">PDF, DWG, DXF, RVT, IFC, SKP, imagens, Word, Excel ou ZIP, até 50 MB por arquivo. Só a equipe da A12 acessa os arquivos.</p><div class="zonas">'+s.arquivos.map(function(c,j){var l=F[j]||[];
    return'<div class="zona" data-z="'+j+'"><div class="zt"><strong>'+esc(c)+'</strong><label class="btn btn-contorno btn-pequeno">Anexar<input class="sr" type="file" multiple data-f="'+j+'" accept="'+A12Envio.ACEITA+'" aria-label="Anexar: '+esc(c)+'"></label></div>'+
      (l.length?'<ul>'+l.map(function(f,i){return'<li><span>'+esc(f.name)+' <small>'+mb(f.size)+'</small></span><button type="button" data-a="tira" data-c="'+j+'" data-i="'+i+'">Remover</button></li>'}).join('')+'</ul>':'<p class="zv">ou arraste os arquivos para cá</p>')+
      (EF[j]||[]).map(function(x){return'<p class="be">'+esc(x)+'</p>'}).join('')+'</div>'}).join('')+'</div>'}
  function revisao(){var h='';S.forEach(function(s,i){if(!s.qs)return;h+='<section class="rev"><header><h3>'+esc(s.t)+'</h3><button type="button" data-a="ir" data-i="'+i+'">Editar</button></header><dl>';
      s.qs.filter(vis).forEach(function(q){var r=resp(q);if(!r&&q.livre)return;h+='<div><dt>'+esc(q.t)+'</dt><dd>'+(esc(r)||'<span class="be">Sem resposta</span>')+'</dd></div>'});
      (s.arquivos||[]).forEach(function(c,j){var l=F[j]||[];if(l.length)h+='<div><dt>'+esc(c)+'</dt><dd>'+l.map(function(f){return esc(f.name)}).join('<br>')+'</dd></div>'});
      if(s.arquivos&&!todos().length)h+='<div><dt>Arquivos</dt><dd>Nenhum arquivo anexado</dd></div>';h+='</dl></section>'});
    return h+'<label class="aceite bac"><input type="checkbox" id="b-aceite"'+(A._aceite?' checked':'')+'><span>Concordo com o uso destes dados para a elaboração da proposta e do projeto, conforme a <a href="/privacidade" target="_blank">política de privacidade</a>.</span></label>'}

  function desenha(){var s=S[passo],fim=passo===S.length-1,n=S.length;
    trilho.innerHTML=S.map(function(x,i){var c=i===passo?'atual':i<=maior?(i<maior&&!pend(i)?'ok':'visto'):'';return'<li class="'+c+'"><button type="button" data-a="ir" data-i="'+i+'"'+(i>maior?' disabled':'')+(i===passo?' aria-current="step"':'')+'>'+esc(x.t)+'</button></li>'}).join('');
    topo.innerHTML='<span>Etapa '+(passo+1)+' de '+n+'</span><div class="barra"><i style="width:'+((passo+1)/n*100)+'%"></i></div>';
    var h=s.foto?'<figure class="bfoto"><img src="'+s.foto[0]+'" alt="" width="1200" height="400"><figcaption>'+esc(s.foto[1])+'</figcaption></figure>':'';
    h+='<h2 id="b-tit" tabindex="-1">'+esc(s.t)+'</h2><p class="bd">'+esc(s.d)+'</p>';
    (s.listas||[]).forEach(function(l){h+='<h3 class="blt">'+esc(l[0])+'</h3><ul class="lista-check">'+l[1].map(function(x){return'<li>'+esc(x)+'</li>'}).join('')+'</ul>'});
    if(s.arquivos)h+=arquivos(s);h+=(s.qs||[]).map(pergunta).join('');if(s.revisao)h+=revisao();
    corpo.innerHTML=h;
    nav.innerHTML=(passo?'<button type="button" class="btn btn-contorno" data-a="volta">Voltar</button>':'<span></span>')+(fim?'<button type="button" class="btn btn-dourado" data-a="envia" id="b-envia">Enviar briefing</button>':'<button type="button" class="btn btn-azul" data-a="avanca">'+(passo===n-2?'Revisar respostas':'Continuar')+'</button>');
    aviso.textContent=''}
  function vai(i,foco){passo=i;maior=Math.max(maior,i);mostraErro=false;salva();desenha();$('briefing').scrollIntoView({block:'start'});if(foco!==false)$('b-tit').focus({preventScroll:true})}
  function erros(){mostraErro=true;desenha();var r=corpo.querySelector('.ruim');if(r){r.scrollIntoView({block:'center'});var c=r.querySelector('input,textarea');c&&c.focus({preventScroll:true})}}
  function redesenha(q){ // troca só o necessário e devolve o foco
    var at=document.activeElement,k=at&&at.dataset&&at.dataset.id?[at.dataset.id,at.value]:null;desenha();
    if(k){var el=[].slice.call(corpo.querySelectorAll('[data-id="'+k[0]+'"]')).filter(function(e){return e.value===k[1]})[0];el&&el.focus({preventScroll:true})}}
  function junta(j,l){var e=[],ok=[],qt=todos().length;[].forEach.call(l,function(f){var x=A12Envio.valida(f);
      if(!x&&qt+ok.length>=A12Envio.MAX_ARQ)x=f.name+': limite de '+A12Envio.MAX_ARQ+' arquivos. Junte em um ZIP.';x?e.push(x):ok.push(f)});
    F[j]=(F[j]||[]).concat(ok);EF[j]=e;desenha()}

  function envia(){if(enviando)return;
    for(var i=0;i<S.length-1;i++)if(pend(i)){vai(i);erros();return}
    if(!A._aceite){aviso.textContent='Marque a concordância com a política de privacidade para enviar.';$('b-aceite').focus();return}
    enviando=true;var bt=$('b-envia');bt.disabled=true;bt.textContent='Enviando…';corpo.inert=true;trilho.inert=true;
    var rs=[];S.forEach(function(s){(s.qs||[]).filter(vis).forEach(function(q){var r=resp(q);if(r)rs.push({etapa:s.t,pergunta:q.t,resposta:r})})});
    var aq=todos();
    A12Envio.enviar({tipo:B.tipo,titulo:B.nome,contato:{nome:A.nome,email:A.email,telefone:A.telefone,local:A.endereco},respostas:rs,arquivos:aq,site:$('b-site').value},function(p){if(aq.length)bt.textContent='Enviando arquivos… '+Math.round(p*100)+'%'})
    .then(function(r){try{localStorage.removeItem(CH)}catch(e){}
      $('b-area').hidden=true;$('b-lado').hidden=true;$('b-fim').hidden=false;$('b-prot').textContent=r.protocolo;$('b-mail').textContent=A.email;
      $('b-zap').href='https://api.whatsapp.com/send/?phone='+B.zap+'&text='+encodeURIComponent('Olá! Acabei de enviar o '+B.nome.toLowerCase()+' pelo site. Protocolo '+r.protocolo+'.');
      $('briefing').scrollIntoView({block:'start'});$('b-fim').querySelector('h2').focus({preventScroll:true})})
    .catch(function(e){enviando=false;bt.disabled=false;bt.textContent='Tentar de novo';corpo.inert=false;trilho.inert=false;
      aviso.innerHTML=e&&e.message==='limite'?'Recebemos muitos envios seguidos desta conexão. Aguarde uma hora ou fale com a gente pelo <a href="'+B.wpp+'" target="_blank" rel="noopener">WhatsApp</a>.':'Não conseguimos enviar agora. Suas respostas continuam aqui: tente de novo ou fale com a gente pelo <a href="'+B.wpp+'" target="_blank" rel="noopener">WhatsApp</a>.'})}

  document.addEventListener('change',function(e){var t=e.target;if(!t.closest||!t.closest('#b-area'))return;
    if(t.dataset.f!=null){junta(+t.dataset.f,t.files);return}
    if(t.id==='b-aceite'){A._aceite=t.checked;return}
    var id=t.dataset.id;if(!id)return;
    if(t.type==='radio'){A[id]=t.value;salva();redesenha()}
    else if(t.type==='checkbox'){var l=(A[id]||[]).filter(function(x){return x!==t.value});if(t.checked){var nh=/^Nenhum/;l=nh.test(t.value)?[]:l.filter(function(x){return!nh.test(x)});l.push(t.value)}A[id]=l;salva();redesenha()}});
  corpo.addEventListener('input',function(e){var t=e.target;if(t.dataset.id&&t.type!=='radio'&&t.type!=='checkbox'){A[t.dataset.id]=t.value;salva();
    var r=t.closest('.ruim'),q=r&&S[passo].qs.filter(function(x){return x.id===r.dataset.q})[0];if(q&&!falta(q)){r.classList.remove('ruim');t.removeAttribute('aria-invalid');var m=r.querySelector('.be');m&&m.remove()}}});
  document.addEventListener('click',function(e){var a=e.target.closest('#b-area [data-a],#b-lado [data-a]');if(!a||enviando)return;var x=a.dataset.a;
    if(x==='avanca'){pend(passo)?erros():vai(passo+1)}else if(x==='volta')vai(passo-1);else if(x==='ir')vai(+a.dataset.i);else if(x==='envia')envia();
    else if(x==='tira'){F[a.dataset.c].splice(+a.dataset.i,1);desenha()}});
  ['dragover','dragleave','drop'].forEach(function(ev){corpo.addEventListener(ev,function(e){var z=e.target.closest&&e.target.closest('.zona');if(!z)return;e.preventDefault();z.classList.toggle('solta',ev==='dragover');if(ev==='drop')junta(+z.dataset.z,e.dataTransfer.files)})});
  window.addEventListener('beforeunload',function(e){if(enviando&&$('b-fim').hidden)e.preventDefault()});
  desenha();
})();
