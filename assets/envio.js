/* Envio do site: registra o pedido, manda cada arquivo direto para o armazenamento privado e avisa a equipe.
   Uso: A12Envio.enviar({tipo,titulo,contato,respostas,arquivos:[{categoria,file}],site}, aoProgredir) */
(function(){
  var MAX=50*1024*1024, MAX_ARQ=30, EXT=['pdf','dwg','dxf','rvt','ifc','skp','jpg','jpeg','png','zip','rar','7z','doc','docx','xls','xlsx'];
  var sessao=null;
  function url(){return window.A12_ENVIO}
  function api(corpo){return fetch(url(),{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(corpo)})
    .then(function(r){return r.json().catch(function(){return{}}).then(function(d){if(!r.ok||!d.ok)throw new Error(d.erro||'envio');return d})})}
  function subir(dest,file,prog){return new Promise(function(ok,nao){var x=new XMLHttpRequest();x.open('PUT',dest);
    x.setRequestHeader('content-type',file.type||'application/octet-stream');
    x.upload.onprogress=function(e){prog(e.loaded)};x.onload=function(){x.status<300?ok():nao(new Error('arquivo'))};x.onerror=function(){nao(new Error('arquivo'))};x.send(file)})}
  function tentar(f,n){return f().catch(function(e){if(n<=1)throw e;return new Promise(function(r){setTimeout(r,1200)}).then(function(){return tentar(f,n-1)})})}
  function valida(file){var x=(file.name.split('.').pop()||'').toLowerCase();
    if(EXT.indexOf(x)<0)return file.name+': formato não aceito.';
    if(file.size>MAX)return file.name+': maior que 50 MB. Envie por link.';
    if(!file.size)return file.name+': arquivo vazio.';return ''}
  function enviar(p,prog){
    prog=prog||function(){};
    var lista=p.arquivos.map(function(a){return{nome:a.file.name,tamanho:a.file.size,categoria:a.categoria||'Arquivos'}});
    var corpo={acao:'iniciar',tipo:p.tipo,titulo:p.titulo,contato:p.contato,respostas:p.respostas,arquivos:lista,site:p.site||''};
    var chave=JSON.stringify(corpo),total=lista.reduce(function(s,a){return s+a.tamanho},0);
    // se a conexão cair no meio, a nova tentativa continua de onde parou
    var ini=sessao&&sessao.chave===chave?Promise.resolve():api(corpo).then(function(d){sessao={chave:chave,id:d.id,protocolo:d.protocolo,envios:d.envios||[],feitos:{}}});
    return ini.then(function(){
      var pronto=0;
      return p.arquivos.reduce(function(fila,a,i){return fila.then(function(){
        if(sessao.feitos[i]){pronto+=a.file.size;return}
        return tentar(function(){return subir(sessao.envios[i],a.file,function(n){prog(Math.min(1,(pronto+n)/(total||1)))})},3).then(function(){sessao.feitos[i]=true;pronto+=a.file.size;prog(pronto/(total||1))})
      })},Promise.resolve());
    }).then(function(){return tentar(function(){return api({acao:'concluir',id:sessao.id})},2)})
      .then(function(){var r={protocolo:sessao.protocolo};sessao=null;return r});
  }
  window.A12Envio={enviar:enviar,valida:valida,MAX_ARQ:MAX_ARQ,ACEITA:'.'+EXT.join(',.')};
})();
