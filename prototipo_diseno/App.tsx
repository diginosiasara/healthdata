import React, { useEffect, useMemo, useState } from 'react';
import { Search, LayoutDashboard, BookOpenCheck, Users, FolderOpen, BarChart3, BookOpen, GraduationCap, Gavel, Lock, Bell, ChevronRight, ShieldCheck, AlertTriangle, CheckCircle2, Plus, Sparkles, FileText, Clock, CalendarDays, BedDouble, Stethoscope, ArrowRight, ArrowUpRight, Eye, CircleHelp, FlaskConical, Menu, X, Info, HeartPulse, ClipboardCheck, BookMarked, Activity, Play, Award, Medal, TrendingUp, Layers } from 'lucide-react';
import logoUrl from "container:///mnt/data/src/assets/9fa38b30d0b22075-img-u7533494109259453443-1.png";
import iconUrl from "container:///mnt/data/src/assets/e06b1b551d865c29-img-u7533494109259453443-2.png";

type Module = 'inicio'|'codificacion'|'admision'|'documentos'|'indicadores'|'wiki'|'academy'|'decisiones'|'paciente';
type EpStatus = 'Pendiente'|'Validado'|'Rechazado';
type Episode = { id:string; paciente:string; dept:string; episodio:string; motivo:string; propuesta:string; desc:string; confianza:number; estado:EpStatus; origen:string; unidad:string; cama?:string; cita?:string };
type DocItem = { id:string; titulo:string; asignatura:string; version:string; licencia:string; estado:'Validado'|'En revisión'|'Solo consulta interna'; modulo:string; revisado:string };

const demoEpisodes: Episode[] = [
  { id:'EP-2417', paciente:'Paciente Demo 01', dept:'Medicina Interna', episodio:'Episodio DEMO-2417', motivo:'Ingreso por control y revisión', propuesta:'I10', desc:'Propuesta para hipertensión — revisar contexto clínico', confianza:92, estado:'Pendiente', origen:'Codificación sanitaria · Sesión 3', unidad:'UF1 · Fundamentos', cama:'Cama 12 · Planta 3', cita:'Hoy · 10:30' },
  { id:'EP-2418', paciente:'Paciente Demo 02', dept:'Neumología', episodio:'Episodio DEMO-2418', motivo:'Seguimiento respiratorio', propuesta:'J45.909', desc:'Propuesta para asma — confirmar especificidad', confianza:84, estado:'Pendiente', origen:'Extracción de diagnósticos · UF2', unidad:'UF2 · Extracción', cama:'Cama 04 · Planta 2', cita:'Hoy · 11:15' },
  { id:'EP-2419', paciente:'Paciente Demo 03', dept:'Endocrinología', episodio:'Episodio DEMO-2419', motivo:'Revisión metabólica', propuesta:'E11.9', desc:'Propuesta para diabetes tipo 2 — validar sin complicación', confianza:78, estado:'Pendiente', origen:'Sistemas de información · UF2', unidad:'UF2 · Clasificación', cama:'Cama 21 · Planta 4', cita:'Hoy · 12:00' },
  { id:'EP-2420', paciente:'Paciente Demo 04', dept:'Cardiología', episodio:'Episodio DEMO-2420', motivo:'Control post-alta ficticio', propuesta:'I25.10', desc:'Propuesta para cardiopatía — verificar documentación', confianza:88, estado:'Validado', origen:'Terminología clínica · UF4', unidad:'UF4 · Patología', cama:'Alta ficticia', cita:'Ayer · 09:40' },
  { id:'EP-2421', paciente:'Paciente Demo 05', dept:'Atención Primaria', episodio:'Episodio DEMO-2421', motivo:'Consulta programada', propuesta:'M17.0', desc:'Propuesta para gonartrosis — pendiente de apoyo documental', confianza:71, estado:'Pendiente', origen:'Gestión de pacientes · UF3', unidad:'UF3 · Episodios', cama:'Consulta 3', cita:'Hoy · 16:20' },
  { id:'EP-2422', paciente:'Paciente Demo 06', dept:'Digestivo', episodio:'Episodio DEMO-2422', motivo:'Revisión ambulatoria', propuesta:'K21.9', desc:'Propuesta para reflujo — confirmar exclusiones', confianza:65, estado:'Rechazado', origen:'Archivo y documentación · UF2', unidad:'UF2 · Documentación', cama:'Consulta 1', cita:'Ayer · 17:05' },
];

const docs: DocItem[] = [
  { id:'BIB-001', titulo:'Tomo I CIE-10-ES — Consulta humana', asignatura:'Sistemas de información y clasificación', version:'CIE-10-ES · 6ª ed. 2026', licencia:'Consulta interna', estado:'En revisión', modulo:'CIE-10-ES', revisado:'Pendiente de importación oficial' },
  { id:'BIB-014', titulo:'Guía de gestión documental sanitaria', asignatura:'Archivo y documentación sanitarios', version:'Edición depurada · 2026', licencia:'Solo consulta interna', estado:'Solo consulta interna', modulo:'Gestión documental', revisado:'Revisar derechos B-02' },
  { id:'BIB-032', titulo:'Banco de preguntas — Codificación por sesiones', asignatura:'Codificación sanitaria', version:'CIE-10-ES · 6ª ed. 2026', licencia:'Pendiente de confirmar', estado:'En revisión', modulo:'CIE-10-ES', revisado:'No usar como verdad hasta revalidar' },
  { id:'BIB-048', titulo:'Apuntes de extracción de diagnósticos', asignatura:'Extracción de diagnósticos', version:'CIE-10-ES · 6ª ed. 2026', licencia:'Solo consulta interna', estado:'Validado', modulo:'CIE-10-ES', revisado:'Revisado · 28 nov 2026' },
  { id:'BIB-061', titulo:'Gestión de pacientes: admisión, camas y citas', asignatura:'Gestión de pacientes', version:'Material de apoyo · 2026', licencia:'Solo consulta interna', estado:'Validado', modulo:'Admisión', revisado:'Revisado · 27 nov 2026' },
  { id:'BIB-077', titulo:'Cuadernos de estadística e indicadores', asignatura:'Validación y explotación de datos', version:'Cuadernos con solución', licencia:'Solo consulta interna', estado:'Validado', modulo:'Indicadores', revisado:'Revisado · 26 nov 2026' },
  { id:'BIB-089', titulo:'Glosario de terminología clínica', asignatura:'Terminología clínica y patología', version:'Glosario · 2026', licencia:'Pendiente de confirmar', estado:'En revisión', modulo:'Wiki', revisado:'Vídeos pendientes de transcribir' },
  { id:'BIB-102', titulo:'Digitalización: conceptos de IA y nube', asignatura:'Digitalización aplicada', version:'Conceptual · UF7', licencia:'Solo consulta interna', estado:'Solo consulta interna', modulo:'Academy', revisado:'Solo contexto, no material técnico' },
];

const wikiTopics = [
  { t:'Glosario clínico', d:'Términos y definiciones para documentación coherente.', n:'142 entradas demo', tag:'Wiki', color:'#00B8A9', bg:'#D9F5F1', icon:BookOpen },
  { t:'Codificación CIE-10-ES', d:'Reglas, versiones y cómo validar un código propuesto.', n:'6ª ed. 2026 · Obligatorio', tag:'Codificación', color:'#2A7ABF', bg:'#E0EEF9', icon:BookOpenCheck },
  { t:'Gestión documental', d:'Ciclo de vida del documento y metadatos mínimos.', n:'UF1–UF6', tag:'Documentos', color:'#5B3FBF', bg:'#EDEAFF', icon:FolderOpen },
  { t:'Admisión y gestión de pacientes', d:'Episodios, camas, ingresos, altas y citas.', n:'Módulo nuevo P1', tag:'Admisión', color:'#00B8A9', bg:'#D9F5F1', icon:Users },
  { t:'Expedientes', d:'Expedientes administrativos y trazabilidad.', n:'Casos prácticos', tag:'Expedientes', color:'#2A7ABF', bg:'#E0EEF9', icon:FileText },
  { t:'Estadística e indicadores', d:'Cómo leer indicadores sin línea base todavía.', n:'UF1–UF6', tag:'Indicadores', color:'#5B3FBF', bg:'#EDEAFF', icon:BarChart3 },
  { t:'Organización sanitaria', d:'Niveles, departamentos y especialidades.', n:'22 capítulos CIE', tag:'Organización', color:'#00B8A9', bg:'#D9F5F1', icon:Activity },
  { t:'Preguntas frecuentes del sistema', d:'Fase 0, DEMO, versiones y límites del prototipo.', n:'Actualizado 1 dic 2026', tag:'FAQ', color:'#2A7ABF', bg:'#E0EEF9', icon:CircleHelp },
];

const courses = [
  { id:'HDA-003', nombre:'Gestión documental sanitaria', estado:'Hay material', pct:72, fuente:'Archivo y documentación', color:'#00B8A9', grad:'linear-gradient(135deg,#00B8A9,#2A7ABF)' },
  { id:'HDA-004', nombre:'Expedientes y procedimientos', estado:'Parcial', pct:48, fuente:'Gestión administrativa + Gestión de pacientes', color:'#FFB020', grad:'linear-gradient(135deg,#FFB020,#FF7A5C)' },
  { id:'HDA-005', nombre:'Introducción a CIE-10-ES', estado:'Hay material', pct:64, fuente:'Codificación, Extracción y Sistemas · Sujeto a B-01', color:'#2A7ABF', grad:'linear-gradient(135deg,#2A7ABF,#5B3FBF)' },
  { id:'HDA-006', nombre:'Indicadores e informes', estado:'Hay material', pct:58, fuente:'Validación y explotación', color:'#00B8A9', grad:'linear-gradient(135deg,#00B8A9,#5B3FBF)' },
  { id:'HDA-007', nombre:'Cuadros de mando', estado:'Hay material', pct:35, fuente:'Validación y explotación · Faltan casos con herramienta real', color:'#2A7ABF', grad:'linear-gradient(135deg,#2A7ABF,#00B8A9)' },
  { id:'HDA-008', nombre:'Uso responsable del asistente IA', estado:'Hay que redactar', pct:12, fuente:'Digitalización UF7 · Solo conceptual', color:'#F05A6E', grad:'linear-gradient(135deg,#F05A6E,#5B3FBF)' },
];

const decisions = [
  { id:'D-01', titulo:'Edición y licencia de Oracle, APEX / ORDS y búsqueda vectorial', por:'Determina arquitectura, coste y entorno', resp:'Promotor / técnico', crit:true },
  { id:'D-02', titulo:'Derechos de uso del material formativo y apuntes', por:'Condiciona Academy, RAG y demos externas', resp:'Promotor / asesoría jurídica', crit:true },
  { id:'D-03', titulo:'Aportar o retirar AI Data Intelligence Platform y NexoTAD', por:'El plan los cita como base técnica', resp:'Promotor', crit:true },
  { id:'D-04', titulo:'Alcance de la v1.0 y solape de Demo y Academy', por:'Fija calendario y equipo', resp:'Promotor', crit:false },
  { id:'D-05', titulo:'Fuente y política de versiones de CIE-10-ES', por:'Evita mezclar ediciones', resp:'Responsable de codificación', crit:false },
  { id:'D-06', titulo:'Convención de nombres y diccionario de datos', por:'Evita colisiones antes de crear tablas', resp:'Arquitecto de datos', crit:false },
  { id:'D-07', titulo:'Hardware y política de modelos de IA local', por:'Condiciona OCR, RAG y rendimiento', resp:'Técnico', crit:false },
  { id:'D-08', titulo:'Responsable del tratamiento, DPD y calendario de la EIPD', por:'Imprescindible antes de datos reales', resp:'Dirección / DPD', crit:false },
];

const weekBars = [{d:'Sem 1',v:18},{d:'Sem 2',v:32},{d:'Sem 3',v:27},{d:'Sem 4',v:44},{d:'Sem 5',v:39},{d:'Sem 6',v:58}];
const beds = [
  {n:'Cama 01', p:'Planta 2', s:'Ocupada', color:'#5B3FBF', bg:'#EDEAFF'},
  {n:'Cama 02', p:'Planta 2', s:'Libre', color:'#1FA47A', bg:'#DDF5EA'},
  {n:'Cama 03', p:'Planta 2', s:'Limpieza', color:'#9A6500', bg:'#FFF3D6'},
  {n:'Cama 04', p:'Planta 2', s:'Ocupada', color:'#5B3FBF', bg:'#EDEAFF'},
  {n:'Cama 05', p:'Planta 3', s:'Libre', color:'#1FA47A', bg:'#DDF5EA'},
  {n:'Cama 06', p:'Planta 3', s:'Ocupada', color:'#5B3FBF', bg:'#EDEAFF'},
  {n:'Cama 07', p:'Planta 3', s:'Libre', color:'#1FA47A', bg:'#DDF5EA'},
  {n:'Cama 08', p:'Planta 3', s:'Limpieza', color:'#9A6500', bg:'#FFF3D6'},
  {n:'Cama 09', p:'Planta 4', s:'Ocupada', color:'#5B3FBF', bg:'#EDEAFF'},
  {n:'Cama 10', p:'Planta 4', s:'Libre', color:'#1FA47A', bg:'#DDF5EA'},
  {n:'Cama 11', p:'Planta 4', s:'Ocupada', color:'#5B3FBF', bg:'#EDEAFF'},
  {n:'Cama 12', p:'Planta 3', s:'Ocupada', color:'#5B3FBF', bg:'#EDEAFF'},
];

async function callApi(action:string, args:any){
  const res = await fetch("actions", {method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({action, args})});
  const json = await res.json().catch(()=>({}));
  if(!res.ok || json.error) throw new Error(json.error || `Error ${res.status}`);
  return json.data;
}
function initials(name:string){ return name.replace('Paciente Demo','PD').trim().slice(0,3); }
function avatarColor(dept:string){ if(dept.includes('Cardi')) return '#F05A6E'; if(dept.includes('Neumo')) return '#2A7ABF'; if(dept.includes('Endo')) return '#5B3FBF'; if(dept.includes('Digest')) return '#FFB020'; if(dept.includes('Primaria')) return '#00B8A9'; return '#0E5A66'; }
function docColor(modulo:string){ if(modulo==='CIE-10-ES') return {c:'#2A7ABF',bg:'#E0EEF9',grad:'linear-gradient(135deg,#2A7ABF,#00B8A9)'}; if(modulo==='Admisión') return {c:'#00B8A9',bg:'#D9F5F1',grad:'linear-gradient(135deg,#00B8A9,#2A7ABF)'}; if(modulo==='Indicadores') return {c:'#5B3FBF',bg:'#EDEAFF',grad:'linear-gradient(135deg,#5B3FBF,#2A7ABF)'}; if(modulo==='Academy') return {c:'#F05A6E',bg:'#FFE8EB',grad:'linear-gradient(135deg,#F05A6E,#5B3FBF)'}; if(modulo==='Wiki') return {c:'#FF8A00',bg:'#FFF3D6',grad:'linear-gradient(135deg,#FFB020,#FF7A5C)'}; return {c:'#5B3FBF',bg:'#EDEAFF',grad:'linear-gradient(135deg,#5B3FBF,#00B8A9)'}; }

function Sparkline({points, color}:{points:number[]; color:string}){
  const w=110, h=36, max=Math.max(...points), min=Math.min(...points);
  const coords = points.map((p,i)=>`${(i/(points.length-1))*w},${h-4-((p-min)/Math.max(1,max-min))*(h-10)}`).join(' ');
  return <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} className="overflow-visible"><polyline points={coords} fill="none" stroke={color} strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round"/><circle cx={w} cy={parseFloat(coords.split(' ').pop()!.split(',')[1])} r="3.5" fill={color}/></svg>;
}
function LineChart({points}:{points:number[]}){
  const w=320, h=150, max=Math.max(...points), min=Math.min(...points);
  const coords = points.map((p,i)=>[(i/(points.length-1))*w, h-18-((p-min)/Math.max(1,max-min))*(h-36)] as const);
  const line = coords.map((c,i)=>`${i===0?'M':'L'}${c[0]},${c[1]}`).join(' ');
  const area = `${line} L${w},${h} L0,${h} Z`;
  return <svg width="100%" height={h} viewBox={`0 0 ${w} ${h}`} preserveAspectRatio="none" className="overflow-visible"><defs><linearGradient id="lineFill" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#00B8A9" stopOpacity=".28"/><stop offset="100%" stopColor="#5B3FBF" stopOpacity="0"/></linearGradient></defs><path d={area} fill="url(#lineFill)"/><path d={line} fill="none" stroke="url(#lineStroke)" strokeWidth="3" strokeLinecap="round"/><defs><linearGradient id="lineStroke" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stopColor="#00B8A9"/><stop offset="100%" stopColor="#5B3FBF"/></linearGradient></defs>{coords.map((c,i)=><g key={i}><circle cx={c[0]} cy={c[1]} r="4" fill="white" stroke="#2A7ABF" strokeWidth="2.5"/></g>)}</svg>;
}
function Donut({value, size=118, stroke=13, color='#00B8A9', center, label}:{value:number; size?:number; stroke?:number; color?:string; center:string; label:string}){
  const r = (size - stroke)/2; const c = 2*Math.PI*r; const off = c - (value/100)*c;
  return <div className="flex flex-col items-center"><div className="relative" style={{width:size,height:size}}><svg width={size} height={size} viewBox={`0 0 ${size} ${size}`} className="-rotate-90"><circle cx={size/2} cy={size/2} r={r} stroke="#EAF5F7" strokeWidth={stroke} fill="none"/><circle cx={size/2} cy={size/2} r={r} stroke={color} strokeWidth={stroke} fill="none" strokeLinecap="round" strokeDasharray={c} strokeDashoffset={off}/></svg><div className="absolute inset-0 flex flex-col items-center justify-center"><span className="font-display leading-none" style={{fontSize: size>100?26:20}}>{center}</span></div></div><span className="text-[11px] font-bold text-[var(--muted)] mt-2 text-center">{label}</span></div>;
}
function Ring({pct, color, size=84}:{pct:number; color:string; size?:number}){
  const r=(size-10)/2; const c=2*Math.PI*r; const off=c-(pct/100)*c;
  return <div className="relative shrink-0" style={{width:size,height:size}}><svg width={size} height={size} className="-rotate-90"><circle cx={size/2} cy={size/2} r={r} stroke="#EAF5F7" strokeWidth={9} fill="none"/><circle cx={size/2} cy={size/2} r={r} stroke={color} strokeWidth={9} fill="none" strokeLinecap="round" strokeDasharray={c} strokeDashoffset={off}/></svg><span className="absolute inset-0 flex items-center justify-center font-extrabold text-[15px]">{pct}%</span></div>;
}
function ModuleHead({kicker, title, sub, icon:Icon}:{kicker:string; title:string; sub:string; icon:any}){
  return <div className="module-grad rounded-[28px] border border-[var(--line)] p-5 sm:p-7 flex gap-4 items-start overflow-hidden relative"><div className="w-14 h-14 sm:w-16 sm:h-16 rounded-[22px] hero-grad text-white flex items-center justify-center shrink-0 shadow-lg shadow-blue-500/20"><Icon size={30}/></div><div className="min-w-0"><p className="text-[11px] font-extrabold tracking-[0.16em] text-[#0E5A66]">{kicker}</p><h1 className="font-display leading-[1.05] mt-1" style={{fontSize:'clamp(32px,4vw,40px)'}}>{title}</h1><p className="text-[var(--muted)] text-[14px] mt-1.5 leading-relaxed max-w-[640px]">{sub}</p></div><img src={iconUrl} alt="" className="hidden md:block absolute -right-3 -bottom-4 w-28 h-28 object-contain opacity-25 rotate-6 pointer-events-none" /></div>;
}

export default function App(){
  const [module, setModule] = useState<Module>('inicio');
  const [episodes, setEpisodes] = useState<Episode[]>(demoEpisodes);
  const [selected, setSelected] = useState<Episode>(demoEpisodes[0]);
  const [search, setSearch] = useState('');
  const [global, setGlobal] = useState('');
  const [showGlobal, setShowGlobal] = useState(false);
  const [deptFilter, setDeptFilter] = useState('Todos');
  const [docQ, setDocQ] = useState('');
  const [docFilter, setDocFilter] = useState('Todos');
  const [wikiQ, setWikiQ] = useState('');
  const [decisionFilter, setDecisionFilter] = useState('Todas');
  const [showNew, setShowNew] = useState(false);
  const [mobileNav, setMobileNav] = useState(false);
  const [notice, setNotice] = useState('');
  const [apiNote, setApiNote] = useState('Sincronizando cambios guardados…');
  const [busyId, setBusyId] = useState('');
  const [newEp, setNewEp] = useState({ paciente:'Paciente Demo 07', dept:'Medicina Interna', motivo:'', codigo:'' });
  const [quiz, setQuiz] = useState<number|null>(null);
  const [quizMsg, setQuizMsg] = useState('');
  const [showMore, setShowMore] = useState(false);

  async function reloadRecords(){
    try{
      const [eps, vals] = await Promise.all([
        callApi('records.list', {collection:'hdi_episodios'}),
        callApi('records.list', {collection:'hdi_validaciones'})
      ]);
      const created: Episode[] = (eps.records||[]).map((r:any)=>({
        id: r.value.episodeId, paciente:r.value.paciente, dept:r.value.dept, episodio:r.value.episodeId, motivo:r.value.motivo, propuesta:r.value.codigo||'—', desc:'Episodio creado desde el prototipo', confianza:0, estado:'Pendiente' as EpStatus, origen:'Prototipo HDI', unidad:'Admisión', cama:'Por asignar', cita:'Nuevo'
      }));
      const valMap = new Map<string, EpStatus>((vals.records||[]).map((r:any)=>[r.value.episodeId, r.value.decision] as [string, EpStatus]));
      const mergedBase = demoEpisodes.map(e=> valMap.has(e.id) ? {...e, estado: valMap.get(e.id) as EpStatus} : e);
      const byId = new Map<string, Episode>();
      [...mergedBase, ...created].forEach(e=>{ if(!byId.has(e.id)) byId.set(e.id, e); else { const prev=byId.get(e.id)!; byId.set(e.id, {...prev, ...e, estado: valMap.get(e.id) || prev.estado}); }});
      setEpisodes(Array.from(byId.values()));
      setApiNote('Cambios guardados sincronizados.');
    }catch(e){ setApiNote('Modo prototipo: el guardado no está disponible en esta vista previa. Los cambios se muestran solo en esta sesión.'); }
  }
  useEffect(()=>{ reloadRecords(); },[]);

  const pending = episodes.filter(e=>e.estado==='Pendiente').length;
  const validated = episodes.filter(e=>e.estado==='Validado').length;
  const globalPct = Math.round((validated/Math.max(1,episodes.length))*100);
  const nextPending = episodes.find(e=>e.estado==='Pendiente') || episodes[0];
  function quickValidate(){ if(nextPending){ setSelected(nextPending); setModule('codificacion'); setSearch(''); setDeptFilter('Todos'); window.scrollTo({top:0}); } }
  const quickActions = [
    {label:'Validar siguiente', sub:`${pending} pendientes · ${nextPending?.propuesta || ''}`, icon:BookOpenCheck, go:quickValidate, primary:true},
    {label:'Nuevo episodio', sub:'Admisión · Demo', icon:Plus, go:()=>{setModule('admision'); setShowNew(true);}, primary:false},
    {label:'Revisar documentos', sub:'3 en revisión', icon:FolderOpen, go:()=>go('documentos'), primary:false},
    {label:'Seguir Academy', sub:'HDA-005 · 64%', icon:GraduationCap, go:()=>go('academy'), primary:false},
  ];

  async function decide(ep:Episode, decision:EpStatus){
    setBusyId(ep.id); setNotice('');
    try{
      await callApi('records.create', {collection:'hdi_validaciones', value:{episodeId:ep.id, decision, at:new Date().toISOString()}, idempotency_key:`hdi-val-${ep.id}-${decision}`});
      await reloadRecords();
      setNotice(decision==='Validado' ? `Código ${ep.propuesta} validado. La IA solo propuso; tu validación lo confirma.` : `Propuesta ${ep.propuesta} rechazada. Queda registrada para revisión.`);
    }catch(e){ setNotice('No se pudo guardar la decisión. Inténtalo de nuevo; el contador no ha cambiado.'); }
    setBusyId('');
  }

  async function createEpisode(e:React.FormEvent){
    e.preventDefault();
    const id = `EP-${Math.floor(2400+Math.random()*400)}`;
    setBusyId('new'); setNotice('');
    try{
      await callApi('records.create', {collection:'hdi_episodios', value:{episodeId:id, paciente:newEp.paciente, dept:newEp.dept, motivo:newEp.motivo||'Episodio creado desde Admisión', codigo:newEp.codigo}, idempotency_key:`hdi-ep-${id}`});
      await reloadRecords();
      setShowNew(false); setNotice(`Episodio ${id} creado y guardado.`);
      setModule('admision');
    }catch(err){ setNotice('No se pudo guardar el episodio. Revisa la conexión e inténtalo de nuevo.'); }
    setBusyId('');
  }

  const filteredEpisodes = episodes.filter(e=> (deptFilter==='Todos'||e.dept===deptFilter) && (e.paciente+' '+e.propuesta+' '+e.motivo+' '+e.dept).toLowerCase().includes(search.toLowerCase()));
  const filteredDocs = docs.filter(d=> (docFilter==='Todos'||d.estado===docFilter) && (d.titulo+' '+d.asignatura+' '+d.id).toLowerCase().includes(docQ.toLowerCase()));
  const filteredWiki = wikiTopics.filter(w=> (w.t+w.d).toLowerCase().includes(wikiQ.toLowerCase()));
  const globalResults = useMemo(()=>{
    if(global.trim().length<2) return [];
    const q=global.toLowerCase();
    return [
      ...episodes.filter(e=>(e.paciente+e.propuesta).toLowerCase().includes(q)).map(e=>({label:`${e.paciente} · ${e.propuesta}`, sub:'Codificación / Admisión', go:()=>{setSelected(e); setModule('codificacion'); setShowGlobal(false);}})),
      ...docs.filter(d=>(d.titulo+d.id).toLowerCase().includes(q)).map(d=>({label:`${d.id} · ${d.titulo}`, sub:'Gestión Documental', go:()=>{setModule('documentos'); setShowGlobal(false);}})),
      ...wikiTopics.filter(w=>w.t.toLowerCase().includes(q)).map(w=>({label:w.t, sub:'Wiki', go:()=>{setModule('wiki'); setShowGlobal(false);}})),
    ].slice(0,6);
  },[global, episodes]);

  const nav: {id:Module; label:string; icon:any}[] = [
    {id:'inicio', label:'Inicio', icon:LayoutDashboard},
    {id:'codificacion', label:'Codificación CIE-10-ES', icon:BookOpenCheck},
    {id:'admision', label:'Admisión y Episodios', icon:Users},
    {id:'documentos', label:'Gestión Documental', icon:FolderOpen},
    {id:'indicadores', label:'Indicadores', icon:BarChart3},
    {id:'wiki', label:'Wiki / Conocimiento', icon:BookOpen},
    {id:'academy', label:'Academy', icon:GraduationCap},
    {id:'decisiones', label:'Decisiones D-01 a D-08', icon:Gavel},
  ];

  function go(m:Module){ setModule(m); setMobileNav(false); window.scrollTo({top:0}); }

  const kpis = [
    {label:'Episodios hoy (demo)', val:String(episodes.length), sub:'6 ficticios · 3 pendientes de revisión', icon:Users, grad:'linear-gradient(135deg,#2A7ABF,#5B3FBF)', spark:[3,4,3,5,4,6], trend:'+2 hoy'},
    {label:'Documentos pendientes', val:'3', sub:'En revisión o solo consulta interna', icon:FolderOpen, grad:'linear-gradient(135deg,#5B3FBF,#00B8A9)', spark:[4,3,5,4,3,3], trend:'Sin cambios'},
    {label:'Códigos por validar', val:String(pending), sub:`${validated} ya validados en esta sesión`, icon:BookOpenCheck, grad:'linear-gradient(135deg,#00B8A9,#2A7ABF)', spark:[5,4,6,5,4,3], trend:'Prioridad hoy'},
    {label:'Progreso Academy', val:'52%', sub:'HDA-003 a HDA-008 · 6 cursos', icon:GraduationCap, grad:'linear-gradient(135deg,#FFB020,#FF7A5C)', spark:[2,3,4,4,5,6], trend:'+6 pts'},
  ];
  const nextSteps = [
    {t:'Validar el siguiente código', s:'CIE-10-ES · 6ª ed. 2026', m:'codificacion' as Module, pct:38, av:'S', col:'#00B8A9'},
    {t:'Revisar documentos en revisión', s:'BIB-001 · BIB-032 · BIB-089', m:'documentos' as Module, pct:62, av:'B', col:'#5B3FBF'},
    {t:'Seguir HDA-005 · CIE-10-ES', s:'64% completado', m:'academy' as Module, pct:64, av:'H', col:'#2A7ABF'},
    {t:'Cerrar decisiones críticas', s:'D-01 · D-02 · D-03 pendientes', m:'decisiones' as Module, pct:0, av:'D', col:'#F05A6E'},
  ];

  return (
    <div data-safe-area-inset-root style={{boxSizing:'border-box', paddingTop:'var(--safe-area-inset-top)'}} className="min-h-screen bg-[var(--bg)] text-[var(--ink)]">
      <div className="hero-grad text-white px-4 sm:px-6 py-2.5 flex items-center gap-2 text-[12px] sm:text-[13px] font-semibold">
        <span className="w-2 h-2 rounded-full bg-[#FFB020] shrink-0" />
        <span className="overflow-wrap:anywhere">Entorno DEMO — datos ficticios, sin datos reales de pacientes</span>
        <span className="ml-auto hidden md:inline-flex items-center gap-1 opacity-90"><ShieldCheck size={15}/> Fase 0 · No lista para Fase 1</span>
      </div>

      <div className="flex items-start gap-2 sm:gap-3 p-2 sm:p-3 lg:p-4">
        <aside className="hidden lg:flex flex-col w-[302px] shrink-0 sticky top-[var(--safe-area-inset-top)] h-[calc(100vh-var(--safe-area-inset-top)-1rem)]" data-safe-area-sticky-top>
          <div className="card !rounded-[28px] p-5 flex-1 flex flex-col overflow-y-auto !shadow-[0_18px_44px_rgba(15,45,80,.10)]">
            <div className="mt-1 flex items-center gap-3">
              <img src={iconUrl} alt="Icono de HealthData Intelligence" className="w-13 h-13 w-[52px] h-[52px] rounded-[18px] object-cover shadow-md" />
              <div><p className="font-extrabold leading-tight text-[16px]">HealthData<br/>Intelligence</p><span className="chip bg-[var(--primary-soft)] text-[#0E5A66] mt-1">v1.0 · Fase 0</span></div>
              <span className="ml-auto chip bg-[#DDF5EA] text-emerald-700"><span className="w-2 h-2 rounded-full bg-emerald-500"/> DEMO</span>
            </div>
            <nav className="mt-6 space-y-1.5">
              {nav.map(n=>{ const Icon=n.icon; const active=module===n.id; return <button key={n.id} onClick={()=>go(n.id)} className={`w-full flex items-center gap-3 px-4 py-3 rounded-full text-left text-[13.5px] font-bold transition ${active?'nav-active':'hover:bg-[var(--surface-2)]'}`}><Icon size={18}/>{n.label}{active && <ChevronRight size={16} className="ml-auto"/>}</button>})}
              <button onClick={()=>go('paciente')} className="w-full flex items-center gap-3 px-4 py-3 rounded-full text-left text-[13.5px] font-bold text-[var(--muted)] hover:bg-[var(--surface-2)]"><Lock size={18}/>Portal del Paciente<span className="chip bg-[var(--amber-soft)] text-[#7A4A00] ml-auto">Próximamente</span></button>
            </nav>
            <div className="mt-auto pt-5">
              <div className="hero-grad text-white rounded-[24px] p-4 relative overflow-hidden"><img src={iconUrl} alt="" className="absolute -right-3 -bottom-3 w-16 h-16 object-contain opacity-30"/><p className="font-bold text-[13px] flex gap-1.5 relative"><Sparkles size={16} className="text-[#FFE9A8]"/>Regla de oro</p><p className="text-[12px] leading-relaxed opacity-90 mt-1 relative">Ningún código es definitivo sin validación profesional. La IA solo propone.</p></div>
              <div className="flex items-center gap-3 mt-4"><div className="w-11 h-11 rounded-full bg-gradient-to-br from-[#00B8A9] to-[#5B3FBF] text-white flex items-center justify-center font-extrabold">S</div><div className="min-w-0"><p className="font-bold text-[13px] truncate">Sara</p><p className="text-[12px] text-[var(--muted)] truncate overflow-wrap:anywhere">Documentación Clínica</p></div><span className="chip bg-[var(--green-soft)] text-emerald-700 ml-auto">Activa</span></div>
            </div>
          </div>
        </aside>

        <main className="flex-1 min-w-0 px-1 sm:px-3 lg:px-4 pb-44 lg:pb-28 overflow-x-clip">
          <header data-safe-area-sticky-top className="sticky top-[var(--safe-area-inset-top)] z-30 pt-2 sm:pt-3 pb-3">
            <div className="glass rounded-[24px] border border-[var(--line)] shadow-[0_10px_28px_rgba(15,45,80,.07)] px-3 sm:px-4 py-3">
              <div className="flex flex-wrap items-center gap-2 sm:gap-3">
                <span className="chip bg-[#0E5A66] text-white !py-2 !px-3"><CalendarDays size={14}/> Hoy · 1 de diciembre de 2026</span>
                <span className="chip bg-[#FFF3D6] text-[#7A4A00] !py-2 !px-3"><span className="w-2 h-2 rounded-full bg-[#FFB020]"/> DEMO · Fase 0</span>
                <div className="flex items-center gap-2 ml-auto min-w-[150px]"><span className="text-[11px] font-bold text-[var(--muted)] whitespace-nowrap">Validación global</span><div className="progress w-20 sm:w-28"><div style={{width:`${globalPct}%`}}/></div><b className="text-[13px]">{globalPct}%</b></div>
              </div>
              <div className="flex items-center gap-2 sm:gap-3 mt-3">
                <button className="lg:hidden btn-ghost !p-2.5" onClick={()=>setMobileNav(!mobileNav)} aria-label="Abrir navegación">{mobileNav?<X size={19}/>:<Menu size={19}/>}</button>
                <span className="lg:hidden font-extrabold text-[15px] leading-none">HealthData<br/><span className="text-[11px] text-[var(--muted)]">Intelligence</span></span>
                <div className="relative flex-1 max-w-[620px]">
                  <Search size={18} className="absolute left-4 top-1/2 -translate-y-1/2 text-[var(--muted)]"/>
                  <input aria-label="Buscar episodios, documentos y wiki" type="search" value={global} onChange={e=>{setGlobal(e.target.value); setShowGlobal(true);}} onFocus={()=>setShowGlobal(true)} onKeyDown={e=>{ if(e.key==='Enter' && globalResults[0]) globalResults[0].go(); if(e.key==='Escape') setShowGlobal(false); }} placeholder="Buscar episodios, documentos, wiki…  Pulsa Enter para abrir el primer resultado" className="input !pl-11 !pr-11 !rounded-full !py-3 !shadow-[0_8px_20px_rgba(15,45,80,.06)] !border-[#E6EDF5]" />
                  {global && <button aria-label="Limpiar búsqueda" onClick={()=>{setGlobal(''); setShowGlobal(false);}} className="absolute right-3 top-1/2 -translate-y-1/2 w-7 h-7 rounded-full bg-[var(--surface-2)] flex items-center justify-center font-bold">×</button>}
                  {showGlobal && global.trim().length>=2 && <div className="absolute left-0 right-0 top-[112%] card p-2 z-40">
                    {globalResults.length===0 ? <p className="text-[13px] p-2 text-[var(--muted)]">Sin resultados para “{global}”. Prueba con “Demo”, “BIB” o “CIE”.</p> : globalResults.map((r,i)=><button key={i} onClick={r.go} className="w-full text-left px-3 py-2.5 rounded-xl hover:bg-[var(--surface-2)] flex justify-between gap-2"><span className="font-bold text-[13px] overflow-wrap:anywhere">{r.label}</span><span className="text-[11px] text-[var(--muted)] shrink-0">{r.sub}</span></button>)}
                    <button onClick={()=>setShowGlobal(false)} className="w-full text-center text-[12px] font-bold py-2 text-[var(--muted)]">Cerrar buscador</button>
                  </div>}
                </div>
                <div className="hidden md:flex items-center gap-2 ml-auto">
                  <span className="chip bg-[var(--primary-soft)] text-[#0E5A66] !py-2">CIE-10-ES · 6ª ed. 2026</span>
                  <button className="btn-ghost !p-2.5 !rounded-full relative" aria-label="Notificaciones"><Bell size={18}/><span className="absolute top-2 right-2 w-2 h-2 bg-[#F05A6E] rounded-full"/></button>
                </div>
                <div className="flex items-center gap-2 ml-auto md:ml-0"><div className="w-10 h-10 rounded-full bg-gradient-to-br from-[#00B8A9] to-[#5B3FBF] text-white flex items-center justify-center font-extrabold text-[13px] shadow-md">S</div><div className="hidden sm:block leading-tight"><p className="font-bold text-[13px]">Sara</p><p className="text-[11px] text-[var(--muted)]">Documentación Clínica</p></div></div>
              </div>
            </div>
            {mobileNav && <nav className="lg:hidden card mt-3 p-2 grid grid-cols-2 gap-1">{nav.map(n=>{const Icon=n.icon; return <button key={n.id} onClick={()=>go(n.id)} className={`flex items-center gap-2 px-3 py-2.5 rounded-full text-left text-[13px] font-bold ${module===n.id?'nav-active':'bg-[var(--surface-2)]'}`}><Icon size={16}/>{n.label}</button>})}</nav>}
          </header>

          {notice && <div role="status" className="card !rounded-2xl p-3.5 mb-3 flex gap-2 items-start bg-[var(--green-soft)]"><CheckCircle2 size={18} className="text-emerald-600 shrink-0 mt-0.5"/><p className="text-[13px] font-semibold overflow-wrap:anywhere">{notice}</p><button className="ml-auto font-bold text-[12px]" onClick={()=>setNotice('')}>Cerrar</button></div>}

          <div className="flex gap-2.5 overflow-x-auto no-scrollbar pb-1 -mx-1 px-1" aria-label="Acciones rápidas">
            {quickActions.map(a=>{ const I=a.icon; return <button key={a.label} onClick={a.go} className={`shrink-0 flex items-center gap-2.5 rounded-full pl-2 pr-4 py-2 text-left shadow-sm border transition ${a.primary?'hero-grad text-white border-transparent shadow-blue-500/25':'bg-white border-[var(--line)]'}`}><span className={`w-9 h-9 rounded-full flex items-center justify-center shrink-0 ${a.primary?'bg-white/25 text-white':'bg-[var(--surface-2)] text-[#0E5A66]'}`}><I size={18}/></span><span className="leading-tight"><span className="block text-[13px] font-extrabold">{a.label}</span><span className={`block text-[11px] ${a.primary?'text-white/85':'text-[var(--muted)]'}`}>{a.sub}</span></span></button>})}
            <span className="shrink-0 self-center text-[11px] font-bold text-[var(--muted)] pl-1 hidden sm:block">← Un toque para la tarea de hoy</span>
          </div>

          {module==='inicio' && <section>
            <div className="hero-animated rounded-[32px] p-5 sm:p-8 text-white relative overflow-hidden shadow-[0_24px_50px_rgba(42,122,191,.30)]">
              <div className="absolute -right-10 -top-16 w-72 h-72 rounded-full bg-white/15 blur-2xl" /><div className="absolute right-24 bottom-0 w-44 h-44 rounded-full bg-[#FFB020]/30 blur-2xl" />
              <div className="relative flex flex-col lg:flex-row gap-6 items-start lg:items-center">
                <div className="flex-1 min-w-0">
                  <p className="text-[11px] font-extrabold tracking-[0.18em] text-white/85">1 DE DICIEMBRE DE 2026 · INFORME V1.0 · FASE 0</p>
                  <h1 className="font-display leading-[1.02] mt-3" style={{fontSize:'clamp(32px,5vw,54px)'}}>Todo listo para la <span className="underline decoration-[#FFD97A] decoration-4 underline-offset-4">Fase 0.</span><br/>Sin prisas hacia la Fase 1.</h1>
                  <p className="text-white/90 mt-3 max-w-[620px] text-[14px] leading-relaxed">Este prototipo ordena la auditoría, la codificación y la formación en un solo lugar. Primero una base verificable, después los datos, después la inteligencia.</p>
                  <div className="flex flex-wrap gap-2 mt-5"><button className="bg-white text-[#0E5A66] rounded-full px-5 py-3 font-extrabold text-[13px] shadow-lg" onClick={()=>go('decisiones')}>Ver 8 decisiones →</button><button className="bg-white/15 border border-white/30 text-white rounded-full px-5 py-3 font-bold text-[13px]" onClick={()=>go('codificacion')}>Validar códigos</button></div>
                  <div className="flex flex-wrap gap-2 mt-4"><span className="chip bg-white/20 text-white">CIE-10-ES · 6ª ed. 2026</span><span className="chip bg-white/20 text-white"><Sparkles size={13}/> IA solo propone</span><span className="chip bg-white/20 text-white"><ShieldCheck size={13}/> Tú validas</span></div>
                </div>
                <div className="bg-white rounded-[28px] p-4 sm:p-5 w-full lg:w-[340px] shrink-0 shadow-2xl text-[#102A2A]">
                  <img src={logoUrl} alt="HealthData Intelligence — logotipo final" className="w-full h-auto object-contain" />
                  <div className="flex items-center gap-3 mt-4"><div className="w-12 h-12 rounded-2xl hero-grad text-white flex items-center justify-center font-extrabold shadow">S</div><div><p className="font-extrabold text-[14px] leading-tight">Bienvenida, Sara</p><p className="text-[12px] text-[var(--muted)]">Documentación Clínica · Hoy tienes {pending} códigos por validar</p></div></div>
                  <div className="mt-4"><div className="flex justify-between text-[12px] font-bold"><span>Progreso Academy</span><span>52%</span></div><div className="progress mt-2"><div style={{width:'52%'}}/></div></div>
                </div>
              </div>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-4 mt-5">
              {kpis.map(k=>{ const I=k.icon; return <article key={k.label} className="card card-hover p-5"><div className="flex items-start justify-between"><div className="w-14 h-14 rounded-full flex items-center justify-center text-white shadow-lg" style={{background:k.grad}}><I size={26}/></div><span className="chip bg-[var(--surface-2)] text-[var(--muted)]">{k.trend}</span></div><p className="text-[12px] font-bold text-[var(--muted)] mt-4">{k.label}</p><p className="font-display leading-none mt-1" style={{fontSize:'clamp(34px,4vw,36px)'}}>{k.val}</p><p className="text-[12px] text-[var(--muted)] mt-2 overflow-wrap:anywhere">{k.sub}</p><div className="mt-3 flex justify-end opacity-90"><Sparkline points={k.spark} color="#2A7ABF"/></div></article>})}
            </div>

            <div className="grid lg:grid-cols-5 gap-4 mt-4">
              <div className="lg:col-span-3 card p-5 sm:p-6">
                <div className="flex items-center justify-between"><h2 className="font-extrabold text-[18px] flex items-center gap-2"><span className="w-10 h-10 rounded-2xl bg-[#FFE8EB] text-[#D43A4E] flex items-center justify-center"><AlertTriangle size={18}/></span>Alertas de auditoría</h2><span className="chip bg-[var(--amber-soft)] text-[#7A4A00]">3 prioritarias</span></div>
                <div className="mt-4 space-y-3">
                  <div className="flex gap-3 p-4 rounded-[20px] bg-[var(--rose-soft)]"><AlertTriangle className="text-[#D43A4E] shrink-0"/><div><p className="font-bold text-[13px]">B-01 · La edición CIE no es coherente en el material</p><p className="text-[12.5px] text-[var(--muted)] leading-relaxed">Tres documentos citan la 5ª edición. En HDI solo vale la 6ª ed. 2026.</p></div><button className="ml-auto btn-ghost !py-2 shrink-0" onClick={()=>go('codificacion')}>Revisar</button></div>
                  <div className="flex gap-3 p-4 rounded-[20px] bg-[var(--amber-soft)]"><AlertTriangle className="text-[#9A6500] shrink-0"/><div><p className="font-bold text-[13px]">B-02 · Derechos de uso sin confirmar</p><p className="text-[12.5px] text-[var(--muted)] leading-relaxed">Sin licencia clara, el material queda en “solo consulta interna”.</p></div><button className="ml-auto btn-ghost !py-2 shrink-0" onClick={()=>go('documentos')}>Ver docs</button></div>
                  <div className="flex gap-3 p-4 rounded-[20px] bg-[var(--green-soft)]"><CheckCircle2 className="text-emerald-600 shrink-0"/><div><p className="font-bold text-[13px]">P-03 · Admisión y Episodios ya está en el backlog</p><p className="text-[12.5px] text-[var(--muted)] leading-relaxed">Nuevo módulo P1, antes que Indicadores y CIE aplicado.</p></div><button className="ml-auto btn-ghost !py-2 shrink-0" onClick={()=>go('admision')}>Abrir</button></div>
                </div>
                <div className="mt-4 p-4 rounded-2xl soft-grad border border-[var(--line)] flex flex-wrap gap-2 items-center"><FlaskConical size={18} className="text-[#0E5A66]"/><p className="text-[13px] font-semibold">Flujo de conocimiento: <b>Recibido → Normalizado → Extraído → Catalogado → Validado → Publicado</b></p><span className="text-[12px] text-[var(--muted)]">Solo lo Validado se publica.</span></div>
              </div>
              <div className="lg:col-span-2 card p-5 sm:p-6">
                <h2 className="font-extrabold text-[18px]">Próximos pasos</h2>
                <div className="mt-4 space-y-3">
                  {nextSteps.map(x=> <button key={x.t} onClick={()=>go(x.m)} className="w-full flex items-center gap-3 text-left p-3 rounded-[20px] hover:bg-[var(--surface-2)] border border-transparent hover:border-[var(--line)] transition"><span className="w-11 h-11 rounded-full text-white flex items-center justify-center font-extrabold shrink-0" style={{background:x.col}}>{x.av}</span><span className="flex-1 min-w-0"><span className="block font-bold text-[13px] overflow-wrap:anywhere">{x.t}</span><span className="block text-[12px] text-[var(--muted)]">{x.s}</span><span className="block progress mt-2"><span style={{width:`${x.pct}%`}}/></span></span><span className="text-[12px] font-extrabold shrink-0">{x.pct}%</span><ChevronRight size={16} className="text-[var(--muted)] shrink-0"/></button>)}
                </div>
                <div className="mt-4 rounded-[20px] overflow-hidden border border-[var(--line)]"><div className="hero-grad h-[72px] flex items-center justify-center text-white font-display text-[22px]">La IA propone. Tú validas.</div><div className="p-3"><p className="font-bold text-[13px]">La IA propone. Tú validas.</p><p className="text-[12px] text-[var(--muted)]">{apiNote}</p></div></div>
              </div>
            </div>

            <div className="grid lg:grid-cols-5 gap-4 mt-4">
              <div className="lg:col-span-3 card p-5 sm:p-6"><div className="flex justify-between items-start"><div><h2 className="font-extrabold text-[18px]">Codificación validada por semana</h2><p className="text-[12px] text-[var(--muted)] mt-1">Sem 1 → Sem 6 · Datos demo · <b className="text-[#0E5A66]">58 en la última semana</b></p></div><span className="chip bg-[var(--primary-soft)] text-[#0E5A66]">Demo</span></div><div className="flex items-end gap-3 sm:gap-5 h-[200px] mt-6 px-1">{weekBars.map((b,i)=><div key={b.d} className="flex-1 flex flex-col items-center gap-2"><div className="w-full max-w-[64px] rounded-t-2xl bar" style={{height:`${b.v*2.6}px`, background: i>=4?'linear-gradient(180deg,#00B8A9,#5B3FBF)':'linear-gradient(180deg,#2A7ABF,#00B8A9)'}}/><b className="text-[12px]">{b.v}</b><span className="text-[11px] text-[var(--muted)]">{b.d}</span></div>)}</div><div className="flex gap-4 mt-4 text-[11px] font-bold text-[var(--muted)]"><span>● Semanas 1–4 · Base</span><span>● Semanas 5–6 · Crecimiento demo</span></div></div>
              <div className="lg:col-span-2 card p-5 sm:p-6 flex flex-col items-center"><h2 className="font-extrabold self-start text-[18px]">Reparto de episodios</h2><div className="mt-5"><Donut value={globalPct} size={170} stroke={16} color="#5B3FBF" center={`${validated}/${episodes.length}`} label="Validados sobre el total demo" /></div><div className="w-full space-y-2 mt-5 text-[12px] font-bold"><p className="flex justify-between"><span><span className="text-[#5B3FBF]">●</span> Validados</span><span>{validated}</span></p><p className="flex justify-between"><span><span className="text-[#FFB020]">●</span> Pendientes</span><span>{pending}</span></p><p className="flex justify-between"><span><span className="text-[#F05A6E]">●</span> Rechazados</span><span>{episodes.filter(e=>e.estado==='Rechazado').length}</span></p></div><p className="text-[11.5px] text-[var(--muted)] mt-3 self-start">La IA propone; el profesional valida. La precisión real se mide con línea base.</p></div>
            </div>

            <div className="card p-5 mt-4 flex flex-col md:flex-row gap-4 items-start md:items-center"><div className="w-11 h-11 rounded-2xl bg-[#0E5A66] text-white flex items-center justify-center shrink-0"><Lock size={20}/></div><div><h3 className="font-extrabold">Portal del Paciente · Fuera de la v1.0</h3><p className="text-[13px] text-[var(--muted)]">Se recupera como v1.5 o v2.0 cuando se resuelvan los requisitos legales y D-08.</p></div><button className="btn-ghost md:ml-auto" onClick={()=>go('paciente')}>Ver por qué está bloqueado</button></div>
          </section>}

          {module==='codificacion' && <section>
            <ModuleHead kicker="CODIFICACIÓN · CIE-10-ES" title="La IA propone. Tú validas." sub="Revisa cada propuesta con su contexto clínico. Ningún código es definitivo sin tu validación profesional." icon={BookOpenCheck} />
            <div className="flex flex-wrap gap-2 mt-4"><span className="chip bg-[#D9F5F1] text-[#0E5A66] !py-2 !px-3">✦ 6ª ed. 2026 · Siempre visible</span><span className="chip bg-[#EDEAFF] text-[#5B3FBF] !py-2 !px-3">{pending} pendientes</span><span className="chip bg-[#DDF5EA] text-emerald-700 !py-2 !px-3">{validated} validados</span><span className="chip bg-white border border-[var(--line)] !py-2 !px-3">CIE-10-ES · Enero 2026</span></div>
            <div className="card p-3 mt-4 flex flex-col sm:flex-row gap-2"><div className="relative flex-1"><Search className="absolute left-3 top-1/2 -translate-y-1/2 text-[var(--muted)]" size={17}/><input className="input !pl-9 !rounded-full" placeholder="Buscar por paciente, código o motivo…" value={search} onChange={e=>setSearch(e.target.value)} /></div><select className="input sm:!w-[210px] !rounded-full" value={deptFilter} onChange={e=>setDeptFilter(e.target.value)}><option>Todos</option>{[...new Set(episodes.map(e=>e.dept))].map(d=><option key={d}>{d}</option>)}</select></div>
            <div className="grid lg:grid-cols-5 gap-4 mt-4">
              <div className="lg:col-span-3 space-y-4">{filteredEpisodes.map(ep=>(
                <article key={ep.id} onClick={()=>setSelected(ep)} className={`card card-hover p-5 cursor-pointer flex flex-col sm:flex-row gap-4 ${selected.id===ep.id?'!border-[#2A7ABF] ring-2 ring-[#2A7ABF]/20':''}`}>
                  <div className="flex-1 min-w-0">
                    <div className="flex flex-wrap gap-2 items-center"><span className="w-11 h-11 rounded-full text-white flex items-center justify-center font-extrabold text-[12px] shrink-0" style={{background:avatarColor(ep.dept)}}>{initials(ep.paciente)}</span><div className="min-w-0"><b className="text-[14px] block">{ep.paciente}</b><span className="text-[12px] text-[var(--muted)]">{ep.dept} · {ep.episodio}</span></div><span className={`chip ml-auto ${ep.estado==='Validado'?'bg-[var(--green-soft)] text-emerald-700':ep.estado==='Rechazado'?'bg-[var(--rose-soft)] text-[#A52A3B]':'bg-[var(--amber-soft)] text-[#7A4A00]'}`}><span className={`w-2 h-2 rounded-full ${ep.estado==='Validado'?'bg-emerald-500':ep.estado==='Rechazado'?'bg-[#F05A6E]':'bg-[#FFB020]'}`}/>{ep.estado}</span></div>
                    <p className="text-[13px] text-[var(--muted)] mt-3 overflow-wrap:anywhere">{ep.motivo} · {ep.desc}</p>
                    <div className="mt-4"><div className="flex justify-between text-[11px] font-bold"><span className="flex items-center gap-1"><Sparkles size={13} className="text-[#5B3FBF]"/> Confianza IA</span><span>{ep.confianza}%</span></div><div className="progress mt-1.5 !h-[10px]"><div style={{width:`${ep.confianza}%`}}/></div></div>
                    <div className="flex flex-wrap items-center gap-2 mt-4"><button className="btn-primary !py-2.5 flex items-center gap-1.5" disabled={busyId===ep.id||ep.estado!=='Pendiente'} onClick={e=>{e.stopPropagation(); decide(ep,'Validado')}}><CheckCircle2 size={16}/>{busyId===ep.id?'Guardando…':'Validar'}</button><button className="btn-ghost !py-2.5 !border-[#F05A6E]/40 !text-[#A52A3B]" disabled={busyId===ep.id||ep.estado!=='Pendiente'} onClick={e=>{e.stopPropagation(); decide(ep,'Rechazado')}}>Rechazar</button><button className="ml-auto text-[12px] font-bold text-[#2A7ABF]" onClick={e=>{e.stopPropagation(); setSelected(ep)}}>Ver detalle →</button></div>
                  </div>
                  <div className="shrink-0 sm:w-[118px] sm:border-l sm:border-[var(--line)] sm:pl-4 flex sm:flex-col items-center sm:items-end justify-between sm:justify-center gap-1"><span className="text-[11px] font-extrabold tracking-widest text-[var(--muted)]">CÓDIGO</span><span className="font-display leading-none hero-grad bg-clip-text text-transparent" style={{fontSize:'clamp(36px,4vw,44px)'}}>{ep.propuesta}</span><span className="text-[11px] text-[var(--muted)]">6ª ed. 2026</span></div>
                </article>))}
                {filteredEpisodes.length===0 && <div className="card p-8 text-center"><p className="font-bold">Sin episodios con ese filtro</p><p className="text-[13px] text-[var(--muted)]">Prueba con “Todos” o borra la búsqueda.</p><button className="btn-ghost mt-3" onClick={()=>{setSearch(''); setDeptFilter('Todos')}}>Limpiar filtros</button></div>}
              </div>
              <aside className="lg:col-span-2 card p-5 h-fit lg:sticky lg:top-[150px] overflow-hidden relative"><div className="absolute top-0 left-0 right-0 h-1.5 hero-grad"/><p className="text-[11px] font-extrabold tracking-widest text-[var(--muted)]">DETALLE · {selected.episodio}</p><div className="flex items-start justify-between gap-3"><h2 className="font-display text-[38px] leading-none mt-1 hero-grad bg-clip-text text-transparent">{selected.propuesta}</h2><span className="chip bg-[#D9F5F1] text-[#0E5A66]">6ª ed. 2026</span></div><p className="text-[13px] text-[var(--muted)] leading-relaxed mt-2 overflow-wrap:anywhere">{selected.desc}. Recuerda: ningún código es definitivo sin validación profesional.</p><div className="mt-4 space-y-2 text-[13px]"><p><b>Paciente:</b> {selected.paciente}</p><p><b>Departamento:</b> {selected.dept}</p><p><b>Motivo:</b> {selected.motivo}</p><p><b>Estado:</b> {selected.estado}</p></div><div className="mt-4 p-3 rounded-2xl soft-grad border border-[var(--line)]"><p className="text-[11px] font-extrabold tracking-widest text-[#0E5A66]">CITA DE ORIGEN · RAG</p><p className="text-[13px] font-semibold mt-1 overflow-wrap:anywhere">{selected.origen}</p><p className="text-[12px] text-[var(--muted)]">{selected.unidad} · CIE-10-ES 6ª ed. 2026</p></div><div className="flex gap-2 mt-4"><button className="btn-primary flex-1" disabled={busyId===selected.id||selected.estado!=='Pendiente'} onClick={()=>decide(selected,'Validado')}>Validar código</button><button className="btn-ghost flex-1" disabled={busyId===selected.id||selected.estado!=='Pendiente'} onClick={()=>decide(selected,'Rechazado')}>Rechazar</button></div><p className="text-[11.5px] text-[var(--muted)] mt-3">Los solucionarios sin validar nunca se muestran como respuesta correcta.</p></aside>
            </div>
          </section>}

          {module==='admision' && <section>
            <ModuleHead kicker="ADMISIÓN Y EPISODIOS · MÓDULO NUEVO P1" title="Episodios, camas y citas." sub="Todos los nombres son claramente ficticios. Gestiona el flujo sin perder de vista la cama ni la cita." icon={Users} />
            <div className="flex justify-end mt-4"><button className="btn-primary flex items-center gap-1.5" onClick={()=>setShowNew(true)}><Plus size={17}/> Nuevo episodio</button></div>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mt-3"><div className="card card-hover p-5"><div className="w-12 h-12 rounded-full bg-gradient-to-br from-[#5B3FBF] to-[#2A7ABF] text-white flex items-center justify-center"><BedDouble size={22}/></div><p className="font-display text-[36px] leading-none mt-3">18 / 24</p><p className="text-[12px] text-[var(--muted)]">Camas ocupadas · Demo</p><div className="progress mt-3"><div style={{width:'75%'}}/></div></div><div className="card card-hover p-5"><div className="w-12 h-12 rounded-full bg-gradient-to-br from-[#2A7ABF] to-[#00B8A9] text-white flex items-center justify-center"><CalendarDays size={22}/></div><p className="font-display text-[36px] leading-none mt-3">12 citas</p><p className="text-[12px] text-[var(--muted)]">Hoy · Agenda ficticia</p><p className="text-[11px] font-bold text-[#2A7ABF] mt-2">Próxima: 10:30 · Cama 12</p></div><div className="card card-hover p-5"><div className="w-12 h-12 rounded-full bg-gradient-to-br from-[#00B8A9] to-[#FFB020] text-white flex items-center justify-center"><Clock size={22}/></div><p className="font-display text-[36px] leading-none mt-3">42 min</p><p className="text-[12px] text-[var(--muted)]">Espera media · Demo</p><p className="text-[11px] font-bold text-[#00B8A9] mt-2">En objetivo</p></div></div>

            <h2 className="font-extrabold text-[18px] mt-7 flex items-center gap-2"><BedDouble size={20} className="text-[#5B3FBF]"/> Mapa de camas · Demo</h2>
            <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3 mt-3">{beds.map(b=><div key={b.n} className="card card-hover p-4 text-center"><div className="w-14 h-14 mx-auto rounded-full flex items-center justify-center shadow-sm" style={{background:b.bg,color:b.color}}><BedDouble size={24}/></div><p className="font-bold text-[13px] mt-3">{b.n}</p><p className="text-[11px] text-[var(--muted)]">{b.p}</p><span className="chip mt-2" style={{background:b.bg,color:b.color}}>{b.s}</span></div>)}</div>
            <div className="flex flex-wrap gap-2 mt-3 text-[11px] font-bold"><span className="chip bg-[#EDEAFF] text-[#5B3FBF]">● Ocupada</span><span className="chip bg-[#DDF5EA] text-emerald-700">● Libre</span><span className="chip bg-[#FFF3D6] text-[#7A4A00]">● Limpieza</span></div>

            <h2 className="font-extrabold text-[18px] mt-7">Kanban · Episodios demo</h2>
            <div className="grid md:grid-cols-3 gap-4 mt-3">{(['Pendiente','Validado','Rechazado'] as EpStatus[]).map(status=>{ const list=filteredEpisodes.filter(e=>e.estado===status); const head = status==='Pendiente'?['#FFF3D6','#7A4A00']:status==='Validado'?['#DDF5EA','#147A55']:['#FFE8EB','#A52A3B']; return <div key={status} className="card p-3 bg-[var(--surface)]"><div className="flex items-center justify-between px-1"><b className="text-[13px]">{status}</b><span className="chip" style={{background:head[0],color:head[1]}}>{list.length}</span></div><div className="space-y-2 mt-3">{list.map(e=><article key={e.id} className="border border-[var(--line)] rounded-[20px] p-3 bg-white/60"><div className="flex gap-2 items-center"><span className="w-12 h-12 rounded-full text-white flex items-center justify-center font-extrabold text-[11px] shrink-0 shadow-md" style={{background:avatarColor(e.dept)}}>{initials(e.paciente)}</span><div className="min-w-0"><p className="font-bold text-[12.5px] truncate">{e.paciente}</p><p className="text-[11px] text-[var(--muted)]">{e.dept}</p></div><b className="ml-auto font-display text-[18px]">{e.propuesta}</b></div><p className="text-[12px] text-[var(--muted)] mt-2 overflow-wrap:anywhere">{e.motivo}</p><p className="text-[11px] font-bold mt-1">{e.cama} · {e.cita}</p></article>)}{list.length===0 && <p className="text-[12px] text-[var(--muted)] p-2">Sin episodios en este estado.</p>}</div></div>})}</div>

            <div className="card p-3 mt-4 flex flex-col sm:flex-row gap-2"><div className="relative flex-1"><Search className="absolute left-3 top-1/2 -translate-y-1/2 text-[var(--muted)]" size={17}/><input className="input !pl-9 !rounded-full" placeholder="Filtrar episodios…" value={search} onChange={e=>setSearch(e.target.value)} /></div><select className="input sm:!w-[210px] !rounded-full" value={deptFilter} onChange={e=>setDeptFilter(e.target.value)}><option>Todos</option>{[...new Set(episodes.map(e=>e.dept))].map(d=><option key={d}>{d}</option>)}</select></div>
            <div className="card mt-3 overflow-hidden"><div className="overflow-x-auto"><table className="w-full min-w-[760px] text-left text-[13px]"><thead><tr className="bg-[var(--surface-2)] text-[11px] uppercase tracking-wider text-[var(--muted)]"><th className="p-4">Paciente demo</th><th className="p-4">Departamento</th><th className="p-4">Episodio</th><th className="p-4">Cama / Cita</th><th className="p-4">Código</th><th className="p-4">Estado</th></tr></thead><tbody>{filteredEpisodes.map(e=><tr key={e.id} className="border-t border-[var(--line)]"><td className="p-4 font-bold"><span className="flex items-center gap-2"><span className="w-10 h-10 rounded-full text-white flex items-center justify-center font-extrabold text-[10px] shrink-0" style={{background:avatarColor(e.dept)}}>{initials(e.paciente)}</span>{e.paciente}</span></td><td className="p-4">{e.dept}</td><td className="p-4 text-[var(--muted)]">{e.episodio}</td><td className="p-4">{e.cama}<br/><span className="text-[var(--muted)]">{e.cita}</span></td><td className="p-4 font-display">{e.propuesta}</td><td className="p-4"><span className="chip bg-[var(--primary-soft)] text-[#0E5A66]">{e.estado}</span></td></tr>)}</tbody></table></div></div>
            {showNew && <div className="fixed inset-0 overflow-y-auto z-50 bg-black/40 pt-[max(1rem,var(--safe-area-inset-top))]"><div className="min-h-full flex items-center justify-center p-4"><form onSubmit={createEpisode} className="card w-full max-w-[520px] p-6"><div className="flex justify-between"><h2 className="font-display text-[24px]">Nuevo episodio demo</h2><button type="button" onClick={()=>setShowNew(false)}><X/></button></div><p className="text-[13px] text-[var(--muted)] mt-1">Solo datos ficticios. No se pide ningún dato real.</p><label className="block text-[12px] font-bold mt-4">Paciente ficticio</label><input className="input mt-1" value={newEp.paciente} onChange={e=>setNewEp({...newEp, paciente:e.target.value})} required /><label className="block text-[12px] font-bold mt-3">Departamento</label><select className="input mt-1" value={newEp.dept} onChange={e=>setNewEp({...newEp, dept:e.target.value})}>{[...new Set(demoEpisodes.map(e=>e.dept))].map(d=><option key={d}>{d}</option>)}</select><label className="block text-[12px] font-bold mt-3">Motivo</label><input className="input mt-1" placeholder="Ej. Revisión programada ficticia" value={newEp.motivo} onChange={e=>setNewEp({...newEp, motivo:e.target.value})} /><label className="block text-[12px] font-bold mt-3">Código propuesto (opcional)</label><input className="input mt-1" placeholder="Ej. I10" value={newEp.codigo} onChange={e=>setNewEp({...newEp, codigo:e.target.value})} /><button className="btn-primary w-full mt-5" disabled={busyId==='new'}>{busyId==='new'?'Guardando…':'Crear episodio demo'}</button></form></div></div>}
          </section>}

          {module==='documentos' && <section>
            <ModuleHead kicker="GESTIÓN DOCUMENTAL" title="Solo lo Validado se publica." sub="Cada documento trae su versión, licencia y estado. Sin licencia clara, queda en solo consulta interna." icon={FolderOpen} />
            <div className="grid grid-cols-3 gap-3 mt-4">{[['Validados','3','#1FA47A','#DDF5EA'],['En revisión','3','#9A6500','#FFF3D6'],['Solo consulta','2','#5B3FBF','#EDEAFF']].map(([a,b,c,bg])=><div key={a} className="card p-4 text-center"><span className="chip" style={{background:bg,color:c}}>{a}</span><p className="font-display text-[36px] leading-none mt-2">{b}</p></div>)}</div>
            <div className="card p-3 mt-4 flex flex-col sm:flex-row gap-2"><div className="relative flex-1"><Search className="absolute left-3 top-1/2 -translate-y-1/2 text-[var(--muted)]" size={17}/><input className="input !pl-9 !rounded-full" placeholder="Buscar por BIB-, título o asignatura…" value={docQ} onChange={e=>setDocQ(e.target.value)} /></div><select className="input sm:!w-[210px] !rounded-full" value={docFilter} onChange={e=>setDocFilter(e.target.value)}><option>Todos</option><option>Validado</option><option>En revisión</option><option>Solo consulta interna</option></select></div>
            <div className="grid md:grid-cols-2 gap-4 mt-4">{filteredDocs.map(d=>{ const col=docColor(d.modulo); return (
              <article key={d.id} className="card card-hover p-5 flex gap-4"><div className="w-[72px] h-[72px] rounded-[20px] text-white flex flex-col items-center justify-center shrink-0 shadow-md" style={{background:col.grad}}><FileText size={26}/><span className="text-[10px] font-extrabold mt-1">{d.modulo.slice(0,6).toUpperCase()}</span></div><div className="min-w-0 flex-1"><div className="flex gap-2 items-start"><span className="chip bg-[var(--primary-soft)] text-[#0E5A66]">{d.id}</span><span className={`chip ml-auto ${d.estado==='Validado'?'bg-[var(--green-soft)] text-emerald-700':d.estado==='En revisión'?'bg-[var(--amber-soft)] text-[#7A4A00]':'bg-[var(--violet-soft)] text-[#5A4AC0]'}`}>{d.estado}</span></div><h3 className="font-bold mt-2 overflow-wrap:anywhere">{d.titulo}</h3><p className="text-[12.5px] text-[var(--muted)] mt-1 overflow-wrap:anywhere">{d.asignatura} · {d.modulo}</p><div className="flex flex-wrap gap-2 mt-3 text-[11.5px] font-bold"><span className="bg-[var(--surface-2)] px-2 py-1 rounded-full">{d.version}</span><span className="bg-[var(--surface-2)] px-2 py-1 rounded-full">Licencia: {d.licencia}</span></div><div className="progress mt-3"><div style={{width: d.estado==='Validado'?'100%':d.estado==='En revisión'?'58%':'30%', background: col.grad}}/></div><p className="text-[12px] text-[var(--muted)] mt-2">{d.revisado}</p></div></article>
            )})}</div>
            {filteredDocs.length===0 && <div className="card p-8 text-center mt-3"><p className="font-bold">Sin documentos con ese filtro</p><button className="btn-ghost mt-3" onClick={()=>{setDocQ(''); setDocFilter('Todos')}}>Limpiar búsqueda</button></div>}
            <div className="card p-4 mt-4 flex gap-2 items-start"><Info size={18} className="text-[#0E5A66] shrink-0 mt-0.5"/><p className="text-[13px] leading-relaxed"><b>Metadatos mínimos:</b> id, asignatura, unidad, tipo, idioma, clasificación y versión, licencia, estado, versión canónica, módulo, propietario y fecha de revisión. Los correos de personas se excluyen del índice.</p></div>
          </section>}

          {module==='indicadores' && <section>
            <ModuleHead kicker="INDICADORES · DATOS DEMO" title="Medir sin inventar una línea base." sub="Sin línea base aún — definir en Fase 0. Estos valores son de demostración y no deben usarse para decidir." icon={BarChart3} />
            <div className="bg-[var(--amber-soft)] border border-[#FFD97A] rounded-[24px] p-4 mt-4 flex gap-2"><AlertTriangle className="text-[#8A5A00] shrink-0"/><p className="text-[13px] font-semibold">Sin línea base aún — definir en Fase 0. Estos valores son de demostración y no deben usarse para decidir.</p></div>
            <div className="grid grid-cols-2 xl:grid-cols-4 gap-4 mt-4">{[['Codificación validada','68%','+9 pts vs. semana anterior','#00B8A9'],['Tiempo medio de búsqueda','2,4 min','Objetivo por definir','#2A7ABF'],['Documentos validados','38 / 120','Flujo: Validado → Publicado','#5B3FBF'],['Precisión de propuestas IA','84%','Siempre con validación humana','#FF8A00']].map(([a,b,c,col])=><div key={a} className="card card-hover p-5"><div className="w-12 h-12 rounded-full flex items-center justify-center text-white shadow-md" style={{background:col}}><Activity size={22}/></div><p className="text-[12px] font-bold text-[var(--muted)] mt-3">{a}</p><p className="font-display text-[36px] leading-none mt-1">{b}</p><p className="text-[12px] text-[var(--muted)]">{c}</p></div>)}</div>
            <div className="grid lg:grid-cols-5 gap-4 mt-4">
              <div className="lg:col-span-3 card p-5 sm:p-6"><div className="flex justify-between"><h2 className="font-extrabold text-[18px]">Codificación validada por semana</h2><span className="chip bg-[var(--primary-soft)] text-[#0E5A66]">Demo</span></div><p className="text-[13px] text-[var(--muted)] mt-1">Valor destacado: <b className="text-[#0E5A66]">58 códigos · Sem 6</b></p><div className="flex items-end gap-3 sm:gap-5 h-[220px] mt-6 px-1">{weekBars.map((b,i)=><div key={b.d} className="flex-1 flex flex-col items-center gap-2"><div className="w-full max-w-[64px] rounded-t-2xl bar" style={{height:`${b.v*2.6}px`, background: i>=4?'linear-gradient(180deg,#00B8A9,#5B3FBF)':'linear-gradient(180deg,#2A7ABF,#00B8A9)'}}/><b className="text-[12px]">{b.v}</b><span className="text-[11px] text-[var(--muted)]">{b.d}</span></div>)}</div><div className="flex gap-4 mt-4 text-[11px] font-bold text-[var(--muted)]"><span>● Semanas 1–4 · Base</span><span>● Semanas 5–6 · Crecimiento demo</span></div><p className="text-[12px] text-[var(--muted)] mt-2">Cada barra es un recuento semanal ficticio. La línea base real se fija en Fase 0.</p></div>
              <div className="lg:col-span-2 card p-5 sm:p-6 flex flex-col items-center"><h2 className="font-extrabold self-start text-[18px]">Reparto de episodios</h2><div className="mt-5"><Donut value={globalPct} size={170} stroke={16} color="#5B3FBF" center={`${validated}/${episodes.length}`} label="Validados sobre el total demo" /></div><div className="w-full space-y-2 mt-5 text-[12px] font-bold"><p className="flex justify-between"><span><span className="text-[#5B3FBF]">●</span> Validados</span><span>{validated}</span></p><p className="flex justify-between"><span><span className="text-[#FFB020]">●</span> Pendientes</span><span>{pending}</span></p><p className="flex justify-between"><span><span className="text-[#F05A6E]">●</span> Rechazados</span><span>{episodes.filter(e=>e.estado==='Rechazado').length}</span></p></div><p className="text-[11.5px] text-[var(--muted)] mt-3 self-start">La IA propone; el profesional valida. La precisión real se mide con línea base.</p></div>
            </div>
            <div className="card p-5 sm:p-6 mt-4"><div className="flex justify-between flex-wrap gap-2"><div><h2 className="font-extrabold text-[18px]">Tendencia de validación</h2><p className="text-[12px] text-[var(--muted)] mt-1">Evolución semanal · Datos demo</p></div><div className="text-right"><p className="font-display text-[36px] leading-none">58</p><p className="text-[12px] font-bold text-emerald-600 flex items-center gap-1 justify-end"><TrendingUp size={14}/> +19 en Sem 6</p></div></div><div className="mt-4"><LineChart points={[18,32,27,44,39,58,64]}/></div><div className="flex justify-between text-[11px] text-[var(--muted)] font-bold mt-2 px-1"><span>Sem 1</span><span>Sem 2</span><span>Sem 3</span><span>Sem 4</span><span>Sem 5</span><span>Sem 6</span><span>Sem 7</span></div></div>
          </section>}

          {module==='wiki' && <section>
            <ModuleHead kicker="WIKI / CONOCIMIENTO" title="Encuentra la regla, no el atajo." sub="El RAG responde siempre con cita al documento y a la unidad de origen." icon={BookOpen} />
            <div className="relative mt-4 max-w-[560px]"><Search className="absolute left-4 top-1/2 -translate-y-1/2 text-[var(--muted)]" size={18}/><input className="input !pl-11 !rounded-full !shadow-sm !py-3" placeholder="Buscar en la wiki en vivo…" value={wikiQ} onChange={e=>setWikiQ(e.target.value)} /></div>
            <p className="text-[12px] text-[var(--muted)] mt-2">{filteredWiki.length} temas visibles · El RAG responde siempre con cita al documento y a la unidad de origen.</p>
            <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4 mt-4">{filteredWiki.map(w=>{ const I=w.icon; return <article key={w.t} className="card card-hover p-5 overflow-hidden relative"><div className="absolute top-0 left-0 right-0 h-1.5" style={{background:w.color}}/><div className="w-[72px] h-[72px] rounded-[22px] flex items-center justify-center mt-1 shadow-md" style={{background:w.bg,color:w.color}}><I size={34}/></div><span className="chip mt-4" style={{background:w.bg,color:w.color}}>{w.tag}</span><h3 className="font-bold mt-2 overflow-wrap:anywhere">{w.t}</h3><p className="text-[13px] text-[var(--muted)] leading-relaxed mt-1 overflow-wrap:anywhere">{w.d}</p><p className="text-[12px] font-bold mt-3">{w.n}</p><button className="text-[12px] font-bold mt-2" style={{color:w.color}} onClick={()=>setNotice(`Abriendo “${w.t}” en vista previa de la wiki.`)}>Abrir tema →</button></article>})}</div>
            {filteredWiki.length===0 && <div className="card p-8 text-center mt-3"><p className="font-bold">Sin temas para “{wikiQ}”</p><button className="btn-ghost mt-3" onClick={()=>setWikiQ('')}>Ver todos los temas</button></div>}
          </section>}

          {module==='academy' && <section>
            <ModuleHead kicker="HEALTHDATA ACADEMY" title="Aprender con material verificado." sub="Solo material revisado. Los ejercicios sin fuente se crean desde cero, nunca se inventan." icon={GraduationCap} />
            <div className="grid lg:grid-cols-3 gap-4 mt-5">{courses.map(c=><article key={c.id} className="card card-hover overflow-hidden"><div className="p-5 text-white relative overflow-hidden" style={{background:c.grad}}><img src={iconUrl} alt="" className="absolute -right-2 -bottom-2 w-16 h-16 object-contain opacity-25 rotate-6"/><div className="flex justify-between relative"><span className="chip bg-white/25 text-white">{c.id}</span><span className="chip bg-white text-[#102A2A] flex items-center gap-1"><Medal size={13} style={{color:c.color}}/>{c.estado}</span></div><h3 className="font-bold mt-10 relative overflow-wrap:anywhere text-[17px]">{c.nombre}</h3><p className="text-[12px] text-white/90 mt-1 relative overflow-wrap:anywhere">{c.fuente}</p></div><div className="p-5 flex items-center gap-4"><Ring pct={c.pct} color={c.color} size={88}/><div className="flex-1 min-w-0"><p className="text-[12px] font-bold text-[var(--muted)]">Progreso del curso</p><div className="progress mt-2"><div style={{width:`${c.pct}%`, background:c.color}}/></div><p className="text-[12px] font-bold mt-2 flex items-center gap-1"><Award size={14} style={{color:c.color}}/> {c.pct>=64?'Medalla · Avanzado':c.pct>=35?'En progreso':'Empezando'}</p></div><button className="btn-primary !px-3 !py-2 flex items-center gap-1 shrink-0" onClick={()=>{setNotice(`Continuando ${c.id} · ${c.nombre}.`); window.scrollTo({top:document.body.scrollHeight});}}><Play size={14}/> Continuar</button></div></article>)}</div>
            <div className="grid lg:grid-cols-5 gap-4 mt-4">
              <div className="lg:col-span-3 card p-5"><p className="text-[11px] font-extrabold tracking-widest text-[var(--muted)]">EJERCICIO DE EJEMPLO · HDA-005</p><h2 className="font-bold text-[17px] mt-2">Un código propuesto por IA aparece con 71% de confianza. ¿Qué haces?</h2><div className="space-y-2 mt-4">{['Lo acepto tal cual, porque la IA lo propone.','Lo reviso contra la documentación y la 6ª ed. 2026 antes de decidir.','Lo uso en una demo externa sin validar.'].map((opt,i)=><button key={opt} onClick={()=>{setQuiz(i); setQuizMsg(i===1?'Correcto. La IA solo propone; la validación profesional decide.':'Revisa la regla de oro: ningún código es definitivo sin validación profesional.')}} className={`w-full text-left p-3.5 rounded-2xl border text-[13px] font-semibold ${quiz===i?'border-[#0FA3A3] bg-[var(--primary-soft2)]':'border-[var(--line)] hover:bg-[var(--surface-2)]'}`}>{opt}</button>)}</div>{quizMsg && <p className={`mt-3 text-[13px] font-bold p-3 rounded-xl ${quiz===1?'bg-[var(--green-soft)] text-emerald-800':'bg-[var(--amber-soft)] text-[#7A4A00]'}`}>{quizMsg}</p>}</div>
              <div className="lg:col-span-2 card p-5"><h3 className="font-extrabold flex items-center gap-2"><BookMarked size={18} className="text-[#5B3FBF]"/>Activos reutilizables</h3><ul className="mt-3 space-y-2.5 text-[13px] text-[var(--muted)] leading-relaxed"><li>· Banco de 115 preguntas de Validación, según su cabecera.</li><li>· Banco de codificación por sesiones y niveles.</li><li>· Cuadernos de estadística con solución.</li><li>· Guías de estudio final y casos prácticos.</li></ul><p className="text-[12px] mt-4 bg-[var(--rose-soft)] p-3 rounded-xl font-semibold text-[#7A2A35]">Ejercicios SQL / PL/SQL / RAG: hay que crearlos. Hoy no tienen fuente.</p></div>
            </div>
          </section>}

          {module==='decisiones' && <section>
            <ModuleHead kicker="PARA EL PROMOTOR" title="8 decisiones antes de la Fase 1." sub="Sin cerrarlas o asignarles fecha, el proyecto no debe pasar a infraestructura." icon={Gavel} />
            <div className="flex flex-wrap gap-2 mt-4">{['Todas','Críticas','Pendientes'].map(f=><button key={f} onClick={()=>setDecisionFilter(f)} className={`btn-ghost ${decisionFilter===f?'!bg-[#0E5A66] !text-white':''}`}>{f}</button>)}</div>
            <div className="relative mt-6 pl-2"><div className="absolute left-[38px] top-2 bottom-2 w-1 rounded-full bg-gradient-to-b from-[#00B8A9] via-[#2A7ABF] to-[#5B3FBF] opacity-30" />
              <div className="space-y-4">{decisions.filter(d=> decisionFilter==='Todas' || (decisionFilter==='Críticas' ? d.crit : true)).map((d,i)=>(
              <article key={d.id} className="relative flex gap-3 sm:gap-4 items-start pl-[52px] sm:pl-[64px]"><span className="absolute left-0 sm:left-[6px] top-4 w-12 h-12 sm:w-14 sm:h-14 rounded-full hero-grad text-white flex items-center justify-center font-display text-[15px] shadow-lg shadow-blue-500/30 border-4 border-[var(--bg)] z-10">{d.id}</span><div className="card card-hover p-5 flex flex-col sm:flex-row gap-3 sm:items-center flex-1"><div className="min-w-0"><h3 className="font-bold text-[14px] overflow-wrap:anywhere">{d.titulo}</h3><p className="text-[12.5px] text-[var(--muted)] overflow-wrap:anywhere">{d.por} · Responsable propuesto: {d.resp}</p><p className="text-[11px] font-bold text-[#2A7ABF] mt-1">Paso {i+1} de {decisions.filter(x=> decisionFilter==='Todas' || (decisionFilter==='Críticas' ? x.crit : true)).length}</p></div><div className="sm:ml-auto flex gap-2 shrink-0">{d.crit && <span className="chip bg-[var(--rose-soft)] text-[#A52A3B]">Crítica</span>}<span className="chip bg-[var(--amber-soft)] text-[#7A4A00]"><Clock size={13}/> Pendiente</span></div></div></article>
            ))}</div></div>
            <div className="card p-4 mt-5 flex gap-2"><FileText className="text-[#0E5A66] shrink-0"/><p className="text-[13px] leading-relaxed">Siguiente paso recomendado: responder D-01 a D-08, aportar o descartar las dos fuentes técnicas ausentes y redactar el documento maestro unificado.</p></div>
          </section>}

          {module==='paciente' && <section className="max-w-[760px] mx-auto text-center pt-2">
            <div className="hero-grad rounded-[28px] p-6 sm:p-8 text-white relative overflow-hidden"><img src={iconUrl} alt="Icono de HealthData Intelligence" className="w-20 h-20 rounded-[24px] object-cover mx-auto shadow-2xl floaty bg-white p-1"/><p className="text-[11px] font-extrabold tracking-[0.18em] mt-5 text-white/85">FUERA DE LA V1.0</p><h1 className="font-display leading-tight mt-2" style={{fontSize:'clamp(32px,5vw,46px)'}}>Portal del Paciente<br/>Próximamente · v1.5+</h1><p className="text-white/90 mt-3 leading-relaxed max-w-[600px] mx-auto">Esta versión es para profesionales sanitarios y documentación clínica. El Portal del Paciente depende de autenticación reforzada, representación, interoperabilidad y una EIPD resuelta.</p></div>
            <div className="grid sm:grid-cols-3 gap-3 mt-4 text-left">{[['Autenticación','Cl@ve o certificado, por resolver.'],['Datos reales','Sin EIPD ni base jurídica: no se conecta DB2.'],['Alcance','Se recupera tras la v1.0 y D-08.']].map(([a,b])=><div key={a} className="card card-hover p-4"><p className="font-bold text-[13px]">{a}</p><p className="text-[12.5px] text-[var(--muted)] mt-1">{b}</p></div>)}</div>
            <button className="btn-dark mt-6" onClick={()=>go('inicio')}>Volver a Inicio</button>
            {showMore && <p className="text-[13px] text-[var(--muted)] mt-4 leading-relaxed">El Portal requeriría también integración con citas y laboratorio, y encaje con la Ley 41/2002. Por eso su diseño se separa desde ahora, pero su construcción espera.</p>}
            <button className="block mx-auto mt-4 text-[12px] font-bold text-[#2A7ABF]" onClick={()=>setShowMore(!showMore)}>{showMore?'Mostrar menos':'Mostrar más detalle'}</button>
          </section>}

          <footer className="mt-10 pt-5 border-t border-[var(--line)] flex flex-col sm:flex-row gap-2 justify-between text-[12px] text-[var(--muted)]">
            <p>HealthData Intelligence · Prototipo navegable · 1 diciembre 2026</p><p>CIE-10-ES 6ª ed. 2026 · Entorno DEMO · Sin datos reales de pacientes</p>
          </footer>
        </main>
      </div>

      <nav aria-label="Navegación rápida y acción principal" className="fixed bottom-3 left-1/2 -translate-x-1/2 z-40 w-[calc(100%-1.5rem)] max-w-[680px]">
        <div className="glass rounded-[28px] border border-[var(--line)] shadow-[0_18px_40px_rgba(15,45,80,.18)] px-2 py-2 flex flex-col lg:flex-row lg:items-center gap-2">
          <div className="flex lg:hidden flex-1 justify-between min-w-0">
            {[{id:'inicio' as Module,label:'Inicio',icon:LayoutDashboard},{id:'codificacion' as Module,label:'Códigos',icon:BookOpenCheck},{id:'admision' as Module,label:'Admisión',icon:Users},{id:'indicadores' as Module,label:'Datos',icon:BarChart3},{id:'academy' as Module,label:'Academy',icon:GraduationCap}].map(n=>{ const I=n.icon; const active=module===n.id; return <button key={n.id} onClick={()=>go(n.id)} aria-label={n.label} className={`dock-btn flex-1 min-w-0 flex flex-col items-center justify-center gap-0.5 rounded-[20px] text-[10px] font-extrabold ${active?'hero-grad text-white':'text-[var(--muted)]'}`}><I size={20}/>{n.label}</button>})}
          </div>
          <div className="hidden lg:flex items-center gap-3 flex-1 min-w-0 pl-2">
            <span className="w-10 h-10 rounded-full hero-grad text-white flex items-center justify-center font-extrabold shrink-0">{pending}</span>
            <span className="min-w-0 leading-tight"><span className="block text-[13px] font-extrabold truncate">Siguiente código por validar</span><span className="block text-[11px] text-[var(--muted)] truncate">{nextPending?.paciente} · {nextPending?.propuesta} · {nextPending?.dept}</span></span>
          </div>
          <div className="flex items-center gap-2 w-full lg:w-auto">
            <button onClick={quickValidate} className="btn-primary !py-3 !px-5 flex-1 lg:flex-none flex items-center justify-center gap-1.5"><CheckCircle2 size={17}/>Validar siguiente</button>
            <button onClick={()=>{setModule('admision'); setShowNew(true);}} aria-label="Nuevo episodio" className="dock-btn w-11 h-11 rounded-full bg-[#0E5A66] text-white flex items-center justify-center shrink-0"><Plus size={20}/></button>
          </div>
        </div>
      </nav>
    </div>
  );
}
