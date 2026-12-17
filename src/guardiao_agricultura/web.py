"""Trilingual page for ARA 1098 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1098 — Urban Agriculture Guardian</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -12%,#5a2c0c,transparent),radial-gradient(820px 520px at 112% 112%,#2e3d12,transparent),#150c05;color:#fff3e6}
.wrap{max-width:1200px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ffe2c4;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#ff8a3d,#ffb03d);color:#2a1400}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px;line-height:1.05}.sub{color:#e8c39a;max-width:760px;line-height:1.55}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:20px}
.kpi{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:16px;backdrop-filter:blur(14px)}
.kpi b{font-size:32px;display:block;color:#ffab66}.kpi span{color:#e8c39a;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.grid{display:grid;grid-template-columns:1.55fr 1fr;gap:18px;margin-top:18px}@media(max-width:900px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.matrix{display:grid;grid-template-columns:minmax(96px,1.5fr) repeat(4,minmax(46px,1fr)) minmax(58px,.75fr);gap:7px;align-items:stretch}
.mhead{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:#ffcf9e;display:flex;align-items:flex-end;justify-content:center;text-align:center;padding:4px 2px;overflow-wrap:anywhere}
.mname{display:flex;flex-direction:column;justify-content:center;padding:8px 10px;border-radius:14px;background:rgba(255,255,255,.06);cursor:pointer;border:1px solid transparent;min-width:0}
.mname strong{overflow-wrap:anywhere}.mname small{color:#d9a878}
.mrow{display:contents}.mrow.sel .mname{border-color:#ff8a3d}
.cell{display:flex;align-items:center;justify-content:center;border-radius:14px;font-weight:800;font-size:17px;min-height:52px;cursor:pointer;color:#1c0f02}
.cell.dom{outline:3px solid #fff3e6;outline-offset:-3px}
.score{display:flex;align-items:center;justify-content:center;border-radius:14px;font-weight:900;font-size:18px;background:rgba(0,0,0,.35);cursor:pointer}
.act{display:flex;gap:10px;padding:12px 14px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:9px;line-height:1.45}
.act i{flex:0 0 auto;width:14px;height:14px;border-radius:50%;margin-top:4px}
.act small{display:block;color:#d9a878;text-transform:uppercase;letter-spacing:.06em;font-size:11px}
.bar{display:grid;grid-template-columns:minmax(90px,1fr) 2fr minmax(44px,auto);gap:10px;align-items:center;margin-top:10px}
.track{height:16px;border-radius:999px;background:rgba(255,255,255,.12);overflow:hidden}.fill{height:100%;border-radius:999px;background:linear-gradient(90deg,#ffb03d,#ff8a3d)}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#120a04;color:#fff3e6;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#ff8a3d,#ffb03d);color:#2a1400;cursor:pointer;margin-top:12px}
.note{color:#d9a878;font-size:14px;line-height:1.55;margin-top:14px}
@media(max-width:560px){.cell{font-size:14px;min-height:44px}.score{font-size:15px}.mname{padding:6px}.card{padding:16px}}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1098</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="gardens"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="average"></span><b id="k-avg">–</b></div>
<div class="kpi"><span data-i18n="urgent"></span><b id="k-urgent">–</b></div>
<div class="kpi"><span data-i18n="area"></span><b id="k-area">–</b></div></div>
<div class="grid">
<section class="card"><h2 data-i18n="matrix"></h2><div class="matrix" id="matrix"></div>
<p class="note" data-i18n="matrixhint"></p></section>
<section class="card"><h2 data-i18n="actions"></h2><div id="sel-head"></div><div id="acts"></div>
<h2 data-i18n="ranking"></h2><div id="rank"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="assess"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Urban Agriculture Guardian",subtitle:"A risk shield for city gardens: pests, soil contamination, drought and theft scored 0–10, weighted into one level per garden with a preventive action plan — private and offline.",gardens:"Gardens",average:"Average risk",urgent:"Urgent actions",area:"Total area m²",matrix:"Risk matrix",matrixhint:"Click a garden row to see its preventive plan. The outlined cell is the dominant risk.",actions:"Preventive actions",ranking:"Ranking by risk",try:"Assess your gardens",tryhint:"Paste JSON like the example and assess locally; nothing leaves this machine.",assess:"Assess risks",limits:"Honest limits: a local scoring aid based on the 0–10 notes you provide, with a fictional fixed-date demo. It does not replace an agronomist, a soil laboratory or an official agency, and it never diagnoses contamination by itself.",score:"score",dominant:"dominant",pests:"Pests",soil:"Soil contamination",drought:"Drought",theft:"Theft",low:"low",moderate:"moderate",high:"high",critical:"critical",sev_urgent:"urgent",sev_planned:"planned",sev_monitor:"monitor",act_pests_urgent:"Inspect leaves today, isolate infested beds and remove affected plants before it spreads.",act_pests_planned:"Set traps and check undersides of leaves twice a week; rotate crops next cycle.",act_pests_monitor:"Keep weekly scouting and encourage ladybirds and other natural allies.",act_soil_urgent:"Stop harvesting from this bed until a laboratory soil test clears it; use raised beds with clean substrate meanwhile.",act_soil_planned:"Book a soil test, add compost and cover bare soil to cut dust and splash.",act_soil_monitor:"Renew mulch and compost each season and retest the soil yearly.",act_drought_urgent:"Water deeply at dawn today, mulch thickly and shade seedlings until moisture recovers.",act_drought_planned:"Install drip lines or ollas and group thirsty crops together.",act_drought_monitor:"Check soil moisture weekly and keep rain barrels topped up.",act_theft_urgent:"Harvest ripe produce now, add lighting and a lockable gate, and agree watch shifts with neighbours.",act_theft_planned:"Add a low fence, signage naming the community and a shared harvest schedule.",act_theft_monitor:"Keep paths visible and the garden clearly cared for.",ok:"Assessment updated.",err:"Invalid JSON or gardens."},
pt:{title:"Guardião de Agricultura Urbana",subtitle:"Um escudo de riscos para hortas urbanas: pragas, contaminação do solo, seca e furto com notas de 0–10, ponderados num nível por horta com plano de ações preventivas — privado e offline.",gardens:"Hortas",average:"Risco médio",urgent:"Ações urgentes",area:"Área total m²",matrix:"Matriz de risco",matrixhint:"Clique numa linha de horta para ver o plano preventivo. A célula contornada é o risco dominante.",actions:"Ações preventivas",ranking:"Ranking por risco",try:"Avalie suas hortas",tryhint:"Cole JSON como o exemplo e avalie localmente; nada sai desta máquina.",assess:"Avaliar riscos",limits:"Limites honestos: ajuda local de pontuação a partir das notas 0–10 que você fornece, com demo fictícia de data fixa. Não substitui agrônomo, laboratório de análise de solo nem órgão oficial, e nunca diagnostica contaminação sozinho.",score:"nota",dominant:"dominante",pests:"Pragas",soil:"Contaminação do solo",drought:"Seca",theft:"Furto",low:"baixo",moderate:"moderado",high:"alto",critical:"crítico",sev_urgent:"urgente",sev_planned:"planejado",sev_monitor:"monitorar",act_pests_urgent:"Inspecione as folhas hoje, isole os canteiros infestados e remova plantas afetadas antes de espalhar.",act_pests_planned:"Instale armadilhas e verifique o verso das folhas duas vezes por semana; rotacione culturas no próximo ciclo.",act_pests_monitor:"Mantenha vistoria semanal e incentive joaninhas e outros aliados naturais.",act_soil_urgent:"Pare de colher deste canteiro até um exame laboratorial do solo liberar; use canteiros elevados com substrato limpo enquanto isso.",act_soil_planned:"Agende análise de solo, adicione composto e cubra o solo nu para reduzir poeira e respingos.",act_soil_monitor:"Renove cobertura morta e composto a cada estação e repita a análise do solo anualmente.",act_drought_urgent:"Regue profundamente ao amanhecer hoje, cubra com palha grossa e sombreie mudas até a umidade voltar.",act_drought_planned:"Instale gotejamento ou potes de barro enterrados e agrupe culturas sedentas.",act_drought_monitor:"Verifique a umidade do solo semanalmente e mantenha as cisternas cheias.",act_theft_urgent:"Colha já o que está maduro, adicione iluminação e portão com cadeado e combine turnos de vigia com vizinhos.",act_theft_planned:"Adicione cerca baixa, placa com o nome da comunidade e calendário compartilhado de colheita.",act_theft_monitor:"Mantenha caminhos visíveis e a horta claramente cuidada.",ok:"Avaliação atualizada.",err:"JSON ou hortas inválidos."},
es:{title:"Guardián de Agricultura Urbana",subtitle:"Un escudo de riesgos para huertos urbanos: plagas, contaminación del suelo, sequía y robo con notas de 0–10, ponderados en un nivel por huerto con plan de acciones preventivas — privado y sin conexión.",gardens:"Huertos",average:"Riesgo medio",urgent:"Acciones urgentes",area:"Área total m²",matrix:"Matriz de riesgo",matrixhint:"Haz clic en una fila de huerto para ver su plan preventivo. La celda con contorno es el riesgo dominante.",actions:"Acciones preventivas",ranking:"Ranking por riesgo",try:"Evalúa tus huertos",tryhint:"Pega JSON como el ejemplo y evalúa localmente; nada sale de esta máquina.",assess:"Evaluar riesgos",limits:"Límites honestos: ayuda local de puntuación a partir de las notas 0–10 que aportas, con demo ficticia de fecha fija. No sustituye a un agrónomo, un laboratorio de análisis de suelo ni un organismo oficial, y nunca diagnostica contaminación por sí solo.",score:"nota",dominant:"dominante",pests:"Plagas",soil:"Contaminación del suelo",drought:"Sequía",theft:"Robo",low:"bajo",moderate:"moderado",high:"alto",critical:"crítico",sev_urgent:"urgente",sev_planned:"planificado",sev_monitor:"vigilar",act_pests_urgent:"Inspecciona las hojas hoy, aísla los bancales infestados y retira las plantas afectadas antes de que se extienda.",act_pests_planned:"Instala trampas y revisa el envés de las hojas dos veces por semana; rota cultivos el próximo ciclo.",act_pests_monitor:"Mantén la inspección semanal y fomenta mariquitas y otros aliados naturales.",act_soil_urgent:"Deja de cosechar de este bancal hasta que un análisis de laboratorio del suelo lo autorice; usa bancales elevados con sustrato limpio mientras tanto.",act_soil_planned:"Reserva un análisis de suelo, añade compost y cubre el suelo desnudo para reducir polvo y salpicaduras.",act_soil_monitor:"Renueva acolchado y compost cada temporada y repite el análisis del suelo cada año.",act_drought_urgent:"Riega en profundidad al amanecer hoy, acolcha grueso y sombrea los plantines hasta recuperar la humedad.",act_drought_planned:"Instala riego por goteo u ollas de barro y agrupa los cultivos sedientos.",act_drought_monitor:"Revisa la humedad del suelo cada semana y mantén llenos los depósitos de lluvia.",act_theft_urgent:"Cosecha ya lo maduro, añade iluminación y puerta con candado y acuerda turnos de vigilancia con vecinos.",act_theft_planned:"Añade una cerca baja, un cartel con el nombre de la comunidad y un calendario compartido de cosecha.",act_theft_monitor:"Mantén los caminos visibles y el huerto claramente cuidado.",ok:"Evaluación actualizada.",err:"JSON o huertos no válidos."}};
let lang=localStorage.getItem("ara1098-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
const RISKS=["pests","soil","drought","theft"];
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}
function heat(v){return v<3?"rgba(125,216,125,.85)":v<5.5?"rgba(255,210,61,.9)":v<7.5?"rgba(255,138,61,.95)":"rgba(255,77,77,.95)";}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-avg").textContent=d.average_score.toFixed(2);
 document.getElementById("k-urgent").textContent=d.urgent_actions;
 document.getElementById("k-area").textContent=d.total_area_m2;
 let html='<div class="mhead"></div>'+RISKS.map(r=>'<div class="mhead">'+t[r]+"</div>").join("")+'<div class="mhead">'+t.score+"</div>";
 html+=d.gardens.map((g,i)=>'<div class="mrow'+(i===sel?" sel":"")+'"><div class="mname" data-i="'+i+'"><strong>'+esc(g.name)+"</strong><small>"+esc(g.crops)+" · "+g.area_m2+" m²</small></div>"+
  RISKS.map(r=>'<div class="cell'+(r===g.dominant?" dom":"")+'" data-i="'+i+'" style="background:'+heat(g.risks[r])+'">'+g.risks[r].toFixed(1)+"</div>").join("")+
  '<div class="score" data-i="'+i+'" style="color:'+heat(g.score)+'">'+g.score.toFixed(2)+"</div></div>").join("");
 document.getElementById("matrix").innerHTML=html;
 const g=d.gardens[sel];
 document.getElementById("sel-head").innerHTML="<strong>"+esc(g.name)+"</strong> · "+t[g.level]+" · "+g.score.toFixed(2)+" · "+t.dominant+": "+t[g.dominant];
 document.getElementById("acts").innerHTML=g.actions.map(a=>'<div class="act"><i style="background:'+heat(a.value)+'"></i><div><small>'+t[a.risk]+" · "+t["sev_"+a.severity]+" · "+a.value.toFixed(1)+"</small>"+t["act_"+a.risk+"_"+a.severity]+"</div></div>").join("");
 document.getElementById("rank").innerHTML=d.ranking.map(r=>'<div class="bar"><span>'+esc(r.name)+'</span><div class="track"><div class="fill" style="width:'+(r.score*10)+'%"></div></div><strong>'+r.score.toFixed(2)+"</strong></div>").join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1098-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/guardiao",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({gardens:[{name:"Horta Exemplo",area_m2:60,crops:"kale",risks:{pests:6,soil:4,drought:7,theft:3}}]},null,2);
apply();
</script></body></html>
"""
