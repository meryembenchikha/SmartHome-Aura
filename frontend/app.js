const $ = id => document.getElementById(id);
const api = async (path, options={}) => {
  const r=await fetch('/api'+path,{headers:{'Content-Type':'application/json'},...options});
  const data=await r.json(); if(!r.ok) throw new Error(data.error||'Erreur API'); return data;
};
const post=(path,data={})=>api(path,{method:'POST',body:JSON.stringify(data)});
function toast(msg){const t=$('toast');t.textContent=msg;t.classList.add('show');setTimeout(()=>t.classList.remove('show'),2600)}
function showPage(page){
 document.querySelectorAll('.page').forEach(p=>p.classList.add('hidden'));
 $('page-'+page).classList.remove('hidden');
 document.querySelectorAll('.nav').forEach(b=>b.classList.toggle('active',b.dataset.page===page));
 $('page-title').textContent={overview:'Vue générale',sensors:'Capteurs simulés',habits:'Habitudes utilisateur',history:'Historique',settings:'Paramètres'}[page];
 if(page==='history') loadHistory(); if(page==='habits') loadHabits(); if(page==='sensors') loadState();
}
document.querySelectorAll('.nav').forEach(b=>b.addEventListener('click',()=>showPage(b.dataset.page)));
function contextHtml(s){
 const items=[['Température intérieure',s.indoor_temperature+' °C'],['Température extérieure',s.outdoor_temperature+' °C'],['Présence',s.presence?'Présent':'Absent'],['Fenêtre',s.window_open?'Ouverte':'Fermée'],['Heure simulée',s.simulation_time],['Retour prévu',s.expected_arrival]];
 $('context-summary').innerHTML=items.map(([a,b])=>`<div class="context-item"><small>${a}</small><b>${b}</b></div>`).join('');
}
async function loadState(){
 const d=await api('/state'),s=d.sensors,c=d.settings,a=d.ac;
 $('indoor').innerHTML=s.indoor_temperature+'<span>°C</span>';
 $('presence').textContent=s.presence?'Présent':'Absent';
 $('presence-foot').textContent=s.presence?'Utilisateur à la maison':'Maison inoccupée';
 $('arrival').textContent=d.predicted_arrival||s.expected_arrival;
 $('ac-status').textContent=a.status;$('ac-foot').textContent='Cible : '+a.target_temperature+'°C';
 $('target-temp').textContent=a.target_temperature+'°';
 $('mode-pill').textContent=c.automatic_mode?'MODE AUTO':'MODE MANUEL';
 $('in-temp').value=s.indoor_temperature;$('out-temp').value=s.outdoor_temperature;
 $('in-val').textContent=s.indoor_temperature+'°C';$('out-val').textContent=s.outdoor_temperature+'°C';
 $('sim-time').value=s.simulation_time;$('expected').value=s.expected_arrival;
 $('present').checked=s.presence;$('window').checked=s.window_open;
 $('pref-temp').value=c.preferred_temperature;$('anticipation').value=c.anticipation_minutes;
 $('alpha').value=c.ema_alpha;$('auto-mode').checked=c.automatic_mode;$('alpha-view').textContent=Number(c.ema_alpha).toFixed(2);
 contextHtml(s);
}
async function evaluate(){
 const d=await post('/evaluate');
 $('decision-action').textContent='Climatiseur '+d.decision.action;
 $('decision-action').style.color=d.decision.action==='ON'?'#168a65':'#78869a';
 $('decision-reason').textContent=d.decision.reason;
 $('decision-rule').textContent=d.decision.rule;
 await loadState();toast('Contexte analysé · Décision : '+d.decision.action);
}
$('in-temp').addEventListener('input',e=>$('in-val').textContent=e.target.value+'°C');
$('out-temp').addEventListener('input',e=>$('out-val').textContent=e.target.value+'°C');
$('save-sensors').onclick=async()=>{
 try{await post('/sensors',{indoor_temperature:+$('in-temp').value,outdoor_temperature:+$('out-temp').value,presence:$('present').checked,window_open:$('window').checked,simulation_time:$('sim-time').value,expected_arrival:$('expected').value});await evaluate();}catch(e){toast(e.message)}
};
$('eval-btn').onclick=()=>evaluate().catch(e=>toast(e.message));
$('manual-on').onclick=async()=>{try{await post('/manual',{action:'ON'});await loadState();toast('Climatiseur simulé : ON')}catch(e){toast(e.message)}};
$('manual-off').onclick=async()=>{try{await post('/manual',{action:'OFF'});await loadState();toast('Climatiseur simulé : OFF')}catch(e){toast(e.message)}};
$('save-settings').onclick=async()=>{try{await post('/settings',{preferred_temperature:+$('pref-temp').value,anticipation_minutes:+$('anticipation').value,ema_alpha:+$('alpha').value,automatic_mode:$('auto-mode').checked});await loadState();toast('Paramètres enregistrés')}catch(e){toast(e.message)}};
$('add-arrival').onclick=async()=>{try{const d=await post('/arrivals',{arrival_time:$('arrival-input').value});toast('Arrivée enregistrée · Prédiction : '+d.predicted_arrival);loadHabits();loadState()}catch(e){toast(e.message)}};
async function loadHabits(){
 const [d,arrivals]=await Promise.all([api('/state'),api('/arrivals')]);
 $('predicted').textContent=d.predicted_arrival||d.sensors.expected_arrival;
 $('alpha-view').textContent=Number(d.settings.ema_alpha).toFixed(2);
 $('arrival-count').textContent=arrivals.length+' observation(s) enregistrée(s).';
 $('arrival-list').innerHTML=arrivals.length?arrivals.map(a=>`<div class="history-row"><b>${a.arrival_time}</b><span class="tag">ARRIVÉE</span><p>Heure de retour observée</p><small>${new Date(a.created_at).toLocaleDateString()}</small></div>`).join(''):'<p class="muted">Aucune arrivée enregistrée pour le moment.</p>';
}
async function loadHistory(){
 const rows=await api('/history');
 $('history-list').innerHTML=rows.length?rows.map(r=>`<div class="history-row"><b>${r.simulation_time||'—'}</b><span class="tag ${r.action==='OFF'?'off':''}">${r.action}</span><p>${r.reason}<br><small>${r.rule}</small></p><small>${new Date(r.created_at).toLocaleString()}</small></div>`).join(''):'<p class="muted">Aucune décision enregistrée. Lancez une analyse depuis le tableau de bord.</p>';
}
$('refresh-history').onclick=()=>loadHistory().catch(e=>toast(e.message));
$('reset').onclick=async()=>{if(confirm('Réinitialiser les données de simulation et l’historique ?')){await post('/reset');await loadState();$('decision-action').textContent='En attente d’analyse';$('decision-reason').textContent='Lancez une analyse pour obtenir une décision contextualisée.';$('decision-rule').textContent='—';toast('Simulation réinitialisée')}};
loadState().then(()=>evaluate()).catch(e=>toast('Backend inaccessible : '+e.message));
setInterval(()=>loadState().catch(()=>{}),10000);
