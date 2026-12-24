"use strict";
const $ = s => document.querySelector(s);
const esc = v => String(v ?? "").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const labels = {all:"全部职位",strong_fit:"高匹配",adjacent:"相关职位",needs_review:"待确认",excluded:"排除",
    remote:"远程",onsite:"现场",hybrid:"混合",unknown:"未说明",Unknown:"未说明",Management:"管理",IC:"IC",
    ok:"招聘板正常",limited:"近 30 天",failed:"同步失败",unverified:"未确认",open:"开放",closed:"已关闭"};
const label = x => labels[x] || x;
const date = t => Number.isFinite(Date.parse(t)) ? new Date(t).toLocaleDateString("zh-CN") : "未知";
const link = (url,title) => /^https:\/\//i.test(url) ? '<a target="_blank" rel="noopener noreferrer" href="'+esc(url)+'">'+esc(title)+'</a>' : "";
const recent=withinDays;
const readKey="ai-infra-scout.read.v1";
const seen=new Set();
try{
    for(const key of JSON.parse(localStorage.getItem(readKey)||"[]"))seen.add(key);
}catch{}
function markRead(job){
    seen.add(job.signature);
    try{localStorage.setItem(readKey,JSON.stringify([...seen].slice(-3000)))}catch{}
}
const url = "https://raw.githubusercontent.com/incandescentxxc/ai-infra-job-search/dashboard-data/feed.json";
let data, companies, jobs, visible, tab="all", page=0;
const companyView=()=>tab==="companies";
const options = (id,values) => '<select aria-label="'+esc(values[0][1])+'" id="'+id+'">'+values.map(([k,v])=>'<option value="'+esc(k)+'">'+esc(v)+'</option>').join("")+'</select>';
const multiple = (key,title,values)=>'<details><summary data-name="'+title+'">'+title+'</summary><div class="pop">'+values.map(v=>'<label><input type="checkbox" name="'+key+'" value="'+esc(v)+'">'+esc(label(v))+'</label>').join("")+'</div></details>';
const prefsKey="ai-infra-scout.filters.v1";
let state;
function restore(){
    let stored="";
    try{stored=localStorage.getItem(prefsKey)||""}catch{}
    state=parseFilters(location.hash.slice(1),stored);
    setup();
}
function remember(push=true){
    state.tab=tab;
    state.page=page;
    const encoded=encodeFilters(state);
    history[push?"pushState":"replaceState"]({},"","#"+encoded);
}
function setup(){
    tab=state.tab;
    $("#expand").checked=state.include;
    $("#sort").value=state.sort;
    document.querySelectorAll("nav button").forEach(b=>{
        b.classList.toggle("active",b.dataset.tab===tab);
        b.setAttribute("aria-pressed",String(b.dataset.tab===tab));
    });
    $("#summary").textContent="美国 AI 基础设施职位　·　追踪 "+data.companies.length+" 家公司";
    $("#query").value=companyView()?state.directory:state.q;
    $("#query").placeholder=companyView()?"搜索公司或来源":"搜索职位、公司或地点";
    $("#sort").hidden=companyView();
    $("#filters").hidden=companyView();
    $("#filters").innerHTML=options("company",[["","所有公司"]])+
        multiple("level","职级",tiers)+
        multiple("city","城市",Array.from(new Set([...rankCities(jobs).map(([city])=>city),...state.city])))+
        options("age",[["","发布时间"],["1","24 小时内"],["7","近 7 天"],["30","近 30 天"]]);
    $("#age").value=state.age;
    for(const el of document.querySelectorAll("#filters input"))el.checked=state[el.name].includes(el.value);
    $('input[name="level"]').closest(".pop").insertAdjacentHTML("beforeend",
        '<div class="tier-hint">选择非管理岗时，默认包含职级未注明的岗位。</div>');
    const pop=$('input[name="city"]')?.closest(".pop");
    if(pop){
        pop.insertAdjacentHTML("afterbegin",'<input class="city-search" type="search" placeholder="搜索城市" aria-label="搜索城市">');
        pop.firstChild.oninput=e=>{
            const input=e.target.value.trim().toLowerCase();
            const term=input==="la"?"los angeles":input;
            for(const row of pop.querySelectorAll("label"))row.hidden=!row.querySelector("input").value.toLowerCase().includes(term);
        };
    }
    render();
}
function chips(){
    const entries=companyView()?[["directory",state.directory]]:[
        ["q",state.q],["company",companies[state.company]?.name||state.company],
        ...state.level.map(v=>["level",v]),...state.city.map(v=>["city",v]),
        ["age",state.age?$("#age").selectedOptions[0].text:""]];
    $("#chips").replaceChildren();
    for(const [key,value] of entries){
        if(!value)continue;
        const button=document.createElement("button");
        button.textContent=value+" ×";
        button.setAttribute("aria-label","移除 "+value);
        button.onclick=()=>{
            if(Array.isArray(state[key]))state[key]=state[key].filter(v=>v!==value);
            else state[key]="";
            update(true,key==="level"||key==="city");
        };
        $("#chips").append(button);
    }
}
function update(rebuild=false,persist=false,push=true){
    if(persist){
        try{localStorage.setItem(prefsKey,encodeFilters({city:state.city,level:state.level}))}catch{}
    }
    state.page=0;
    if(rebuild)setup();else render();
    remember(push);
}
function clearFilters(){
    if(companyView())state.directory="";
    else state={...parseFilters("tab="+tab),directory:state.directory};
    update(true,!companyView());
}
function bindFilters(){
    $("#query").oninput=e=>{
        state[companyView()?"directory":"q"]=e.target.value;
        update(false,false,false);
    };
    $("#filters").onchange=e=>{
        const el=e.target;
        if(el.name==="city"||el.name==="level"){
            state[el.name]=Array.from(document.querySelectorAll('input[name="'+el.name+'"]:checked'),x=>x.value);
            update(false,true);
        }else if(el.tagName==="SELECT"){
            if(el.id==="age")delete state.priorAge;
            state[el.id]=el.value;
            update();
        }
    };
    $("#expand").onchange=e=>{state.include=e.target.checked;update()};
    $("#sort").onchange=e=>{state.sort=e.target.value;update()};
    window.onpopstate=readerHistory;
    restore();
    remember(false);
}

function render(){
    page=state.page;
    chips();
    const {include,level:levels,city:places}=state;
    const q=state.q.trim().toLowerCase();
    document.querySelectorAll("#filters summary").forEach((s,i)=>{
        const n=[levels,places][i].length;
        s.textContent=s.dataset.name+(n?" · "+n:"");
    });
    const matchesPlace=j=>!places.length||j.cities.some(c=>places.includes(c));
    const eligible=jobs.filter(j=>j.status==="open"&&matchesTier(j.tier,levels)&&
        (!state.age||recent(j.published,+state.age))&&
        [companies[j.company].name,j.location,...j.links.map(l=>l.location),...j.cities,j.title,...j.departments].join(" ").toLowerCase().includes(q));
    const {today}=discover(eligible);
    $("#todayCount").textContent=today.filter(j=>showFit(j,include)&&matchesPlace(j)&&
        (!state.company||j.company===state.company)).length;
    const totals=new Map();
    for(const j of jobs) if(showFit(j,include)) totals.set(j.company,(totals.get(j.company)||0)+1);
    for(const c of data.companies)c.total=totals.get(c.slug)||0;
    if(companyView()){
        $("#strong-count").textContent=jobs.filter(j=>j.fit==="strong_fit").length;
        $("#extra").textContent="+"+jobs.filter(j=>j.fit==="adjacent").length;
        visible=data.companies.filter(c=>(c.name+" "+c.source).toLowerCase().includes(state.directory.toLowerCase().trim())).sort((a,b)=>b.total-a.total);

        return draw();
    }
    const base=tab==="today"?today:eligible;
    // Each dropdown uses the other active filters but excludes its own selection.
    const allowed=matchingCompanies(base,include,places);
    const select=$("#company"), previous=state.company;
    const choices=data.companies.filter(c=>allowed.has(c.slug)).sort((a,b)=>a.name.localeCompare(b.name));
    select.replaceChildren(new Option("所有公司",""),...choices.map(c=>new Option(c.name,c.slug)));
    if(previous&&!allowed.has(previous)){
        const unavailable=new Option("已选公司无结果",previous);
        unavailable.disabled=true;
        select.add(unavailable);
    }
    select.value=previous;
    const candidates=base.filter(j=>!select.value||j.company===select.value);
    // Count distinct roles before applying the city filter so multi-selection stays stable.
    const cityInputs=[...document.querySelectorAll('input[name="city"]')];
    const byCity=new Map(cityInputs.map(input=>[input.value,input]));
    const ranked=rankCities(candidates.filter(j=>showFit(j,include)),[...byCity.keys()]);
    ranked.forEach(([city,count],index)=>{
        const input=byCity.get(city),row=input.parentElement;
        if(!row.querySelector("span")){
            const name=document.createElement("span");
            name.textContent=city;
            row.replaceChildren(input,name,document.createElement("span"));
        }
        row.lastElementChild.textContent=count;
        input.disabled=!count&&!input.checked;
        const current=row.parentElement.children[index+1]; // Search input comes first.
        if(current!==row)row.parentElement.insertBefore(row,current||null);
    });
    const filtered=candidates.filter(matchesPlace);
    $("#strong-count").textContent=filtered.filter(j=>j.fit==="strong_fit").length;
    $("#extra").textContent="+"+filtered.filter(j=>j.fit==="adjacent").length;
    const key=$("#sort").value;
    visible=filtered.filter(j=>showFit(j,include)).sort((a,b)=>key==="company"?companies[a.company].name.localeCompare(companies[b.company].name):(Date.parse(b[key])||0)-(Date.parse(a[key])||0));
    draw();
}
function companyMark(c){
    const initials=esc(c.name.slice(0,2).toUpperCase());
    const ext=["meta","modal"].includes(c.slug)?"jpg":"png";
    const src="/logos/"+encodeURIComponent(c.slug)+"."+ext;
    return '<span class="mark" aria-hidden="true">'+initials+'<img alt="" loading="lazy" src="'+src+'"></span>';
}
document.addEventListener("error",event=>{
    if(event.target.matches?.(".mark img"))event.target.remove();
},true);
function org(c,title,info){
    return '<span class="org">'+companyMark(c)+'<span><b>'+esc(title)+'</b><span class="sub">'+esc(info)+'</span></span></span>';
}
const pill=k=>'<span class="pill '+esc(k)+'">'+esc(label(k))+'</span>';
function jobRow(j){
    const when=tab==="today"?"发现 "+date(j.firstSeen)+" <br>发布 "+date(j.published):date(j.published);
    return org(companies[j.company],j.title,companies[j.company].name)+
        '<span class="place">'+esc(locationSummary(j,state.city))+'</span>'+
        '<span class="level">'+esc(j.tier)+'</span>'+(state.include?pill(j.fit):"")+
        '<span class="date">'+when+'</span>';
}
function companyRow(c){
    return org(c,c.name,c.category)+'<span>'+esc(c.source||"—")+'</span><span>'+c.total+' 个职位</span>'+pill(c.health)+'<span class="date">'+date(c.fetched)+'</span>';
}
const pageSize=25;
function draw(){
    const size=pageSize;
    page=Math.min(page,Math.max(0,Math.ceil(visible.length/size)-1));
    const start=page*size;
    const daily=tab==="today";
    $("#count").textContent=daily?"24 小时内发现 "+visible.length+" 个":visible.length+(companyView()?" 家公司":" 个职位");
    const shortcut=$("#publishedToday");
    shortcut.hidden=!daily;
    if(daily)shortcut.textContent=state.age==="1"?"取消 24 小时发布限制":"其中 "+discover(visible).published+" 个刚发布";
    $("#rows").classList.toggle("single",!companyView()&&!state.include);
    $("#rows").classList.toggle("daily",daily);
    const heads=companyView()?["公司","来源","开放职位","覆盖情况","最近同步"]:
        ["职位 / 公司","地点","职级",...(state.include?["匹配度"]:[]),daily?"首次发现 / 发布于":"发布日期"];
    $("#rows").innerHTML=visible.length?'<div class="row head">'+heads.map(h=>'<span>'+h+'</span>').join("")+'</div>'+
        visible.slice(start,start+size).map((v,i)=>'<button class="row '+(!companyView()&&seen.has(v.signature)?"read":"")+'" data-index="'+(start+i)+'" '+(companyView()&&!v.total?"disabled":"")+' >'+(companyView()?companyRow(v):jobRow(v))+'<span class="arrow">›</span></button>').join(""):
        '<div class="empty">当前条件下没有结果。可移除上方条件，或<button id="clear">重置筛选</button></div>';
    $("#pages").innerHTML=visible.length<=size?"":'<button data-page="-1" '+(page?"":"disabled")+'>上一页</button>'+(page+1)+' / '+Math.ceil(visible.length/size)+'<button data-page="1" '+(start+size>=visible.length?"disabled":"")+'>下一页</button>';
}
// Only reconstruct text and known structural elements. Employer markup stays inert.
function description(body,value){
    const template=document.createElement("template");
    if(value.plain)template.content.append(value.text);
    else{
        template.innerHTML=value.text;
        if(value.encoded)template.innerHTML=template.content.textContent;
    }
    body.replaceChildren();
    const shortcuts=$("#sections");
    shortcuts.replaceChildren();
    const sections=new Set();
    let line="",bold="",inBold=false;
    function flush(parent,kind=""){
        const text=line.trim();
        const standalone=bold.trim()===text&&text.length<85;
        line=bold="";
        if(!text)return;
        const group=sectionType(text);
        const heading=kind==="h4"||(!kind&&(standalone||group||isLabel(text)));
        const bullet=!kind&&/^(?:[-*•▪‣–]\s+|•)/.test(text);
        if(bullet){
            if(parent.lastElementChild?.tagName!=="UL")parent.append(document.createElement("ul"));
            parent=parent.lastElementChild;
        }
        const element=document.createElement(heading?"h4":bullet?"li":kind||"p");
        element.textContent=bullet?text.replace(/^(?:[-*•▪‣–]\s+|•)/,""):text;
        parent.append(element);
        if(!heading||!group||sections.has(group))return;
        sections.add(group);
        const button=document.createElement("button");
        button.textContent=group;
        button.onclick=()=>{
            element.tabIndex=-1;
            element.focus({preventScroll:true});
            element.scrollIntoView({block:"start"});
        };
        shortcuts.append(button);
    }
    function visit(parent,node,kind=""){
        const tag=node.nodeName;
        if(node.nodeType===3){
            const lines=node.textContent.replace(/\r/g,"").split("\n");
            lines.forEach((part,i)=>{
                if(i&&!kind&&(value.plain||!value.text.includes("<")||lines.length>2))flush(parent);
                else if(i)line+=" ";
                line+=part;
                if(inBold)bold+=part;
            });
            return;
        }
        if(["SCRIPT","STYLE","NOSCRIPT","IFRAME","OBJECT","SVG","TEMPLATE"].includes(tag))return;
        if(tag==="BR"){flush(parent,kind);return}
        if(["UL","OL"].includes(tag)){
            flush(parent,kind);
            const list=document.createElement(tag);
            for(const child of node.childNodes)visit(list,child);
            flush(list,"li");
            if(list.childElementCount)parent.append(list);
            return;
        }
        const block=/^(DIV|P|H[1-6]|LI|SECTION|PRE|BLOCKQUOTE|TR|TD|HR)$/.test(tag);
        if(block)flush(parent,kind);
        const next=tag==="LI"?"li":/^H[1-6]$/.test(tag)?"h4":tag==="PRE"?"pre":kind;
        const prior=inBold;
        inBold=prior||tag==="B"||tag==="STRONG";
        for(const child of node.childNodes)visit(parent,child,next);
        inBold=prior;
        if(block)flush(parent,next);
    }
    visit(body,template.content);
    flush(body);
    if(!body.textContent.trim())throw Error("Empty description");
}

const descriptions=new Map();
const dialog=$("dialog");
let current=-1, pendingJD;
function viewJob(index,mode="replaceState"){
    if(!visible[index]||companyView())return;
    current=index;
    const job=visible[index];
    history[mode]({job:job.id},"");
    $("#position").textContent=(index+1)+" / "+visible.length;
    $("#prevJob").disabled=index===0;
    $("#nextJob").disabled=index===visible.length-1;
    const links=job.links.map(l=>link(l.url,job.links.length===1?"去官网申请":l.location));
    $("#apply").innerHTML=links.length===1?links[0]:
        '<details><summary>申请地点 ('+links.length+')</summary><div>'+links.join("")+'</div></details>';
    detail(job);
}
function readerHistory(){
    if(history.state?.job){
        const index=visible.findIndex(j=>j.id===history.state.job);
        if(index!==-1)viewJob(index);
        return;
    }
    if(!dialog.open){restore();return}
    pendingJD?.abort();
    dialog.close();
    page=Math.floor(current/pageSize);
    draw();
    remember(false);
    const row=$('[data-index="'+current+'"]');
    current=-1;
    requestAnimationFrame(()=>{
        row?.focus({preventScroll:true});
        row?.scrollIntoView({block:"nearest"});
    });
}
function bindReader(){
    $("#prevJob").onclick=()=>viewJob(current-1);
    $("#nextJob").onclick=()=>viewJob(current+1);
    $("#closeJob").onclick=()=>history.back();
    dialog.oncancel=e=>{e.preventDefault();history.back()};
    dialog.onkeydown=e=>{
        if(e.target.closest('input,textarea,select,[contenteditable]')||e.altKey||e.metaKey||e.ctrlKey)return;
        if(e.key==="ArrowLeft"||e.key==="ArrowRight"){
            e.preventDefault();
            viewJob(current+(e.key==="ArrowLeft"?-1:1));
        }
    };
}

async function detail(j){
    pendingJD?.abort();
    const request=pendingJD=new AbortController();
    markRead(j);
    const why=j.reason || (j.signals?.length?"标题包含 "+j.signals.join("、"):"");
    const locations=[...new Set(j.links.flatMap(l=>l.cities))].join(" · ")||j.location;
    const company=companies[j.company];
    const pin='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.6"/></svg>';
    const level='<svg aria-hidden="true" viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="14" rx="3"/><path d="M8 7V4h8v3M3 12q9 4 18 0M12 13v3"/></svg>';
    $("article").innerHTML='<div class="jobIntro">'+
        '<div class="employer">'+companyMark(company)+esc(company.name)+'</div>'+
        '<h2 id="job-title">'+esc(j.title)+'</h2>'+
        '<div class="meta"><span>'+pin+esc(locations)+'</span><span>'+level+esc(j.tier)+'</span></div>'+
        '<div class="times"><span>发布于 '+date(j.published)+'</span><span>首次发现 '+date(j.firstSeen)+'</span></div></div>'+
        (why?'<details class="why"><summary>匹配依据</summary><p>'+esc(why)+'</p></details>':"")+
        '<div class="jdHead"><h3>职位描述</h3><div id="sections"></div></div>'+
        '<div class="jd" lang="en" aria-live="polite">正在读取原始职位描述…</div>';
    const body=$(".jd");
    if(!dialog.open)dialog.showModal();
    dialog.scrollTop=0;
    try{
        const value=descriptions.get(j.signature)||await read("/description?id="+encodeURIComponent(j.id),request.signal);
        if(request.signal.aborted)return;
        description(body,value);
        descriptions.set(j.signature,value);
    }catch{
        if(request.signal.aborted)return;
        body.classList.remove("plain");
        body.innerHTML='目前无法加载职位描述，请通过上方申请入口查看原文。 <button>重试</button>';
        body.querySelector("button").onclick=()=>detail(j);
    }
}
function start(feed,fallback){
    data=feed;
    data.jobs=data.jobs.filter(j=>showFit(j,true));
    companies=Object.fromEntries(data.companies.map(c=>[c.slug,{...c,total:0}]));
    for(const j of data.jobs){
        j.tier=jobTier(j);
        j.cities=cities(j.location);
    }
    jobs=groupJobs(data.jobs.filter(j=>j.status==="open"));

    data.companies=Object.values(companies);
    $("#sync").textContent=(fallback?"离线快照 ":"更新于 ")+new Date(data.updated).toLocaleString("zh-CN",{month:"numeric",day:"numeric",hour:"2-digit",minute:"2-digit"});
    const gaps=data.companies.filter(c=>["failed","unverified"].includes(c.health));
    const warnings=[fallback&&"无法读取云端，已加载部署快照",!recent(data.updated,1.5)&&"数据超过 36 小时未更新",gaps.length&&gaps.length+" 家来源未确认",data.pending&&data.pending+" 条待精筛",data.discoveryErrors.length&&"部分公司发现查询失败"].filter(Boolean);
    const urgent=warnings.filter(w=>w.includes("快照")||w.includes("36 小时"));
    $("#alert").hidden=!urgent.length;
    $("#alert").textContent=urgent.join(" · ");
    $("#health").hidden=!warnings.length;
    $("#sync").classList.toggle("warning",!!warnings.length);
    $("#health").innerHTML="<summary>覆盖提醒</summary><div>"+warnings.join(" · ")+"　"+esc(gaps.map(c=>c.name).join("、"))+"　仅展示已确认开放的职位。</div>";
    bindFilters();
    $("#publishedToday").onclick=()=>{
        if(state.age==="1"){
            state.age=state.priorAge||"";
            delete state.priorAge;
        }else{
            state.priorAge=state.age;
            state.age="1";
        }
        update(true);
    };
    bindReader();
    $("#refresh").onclick=()=>location.reload();
    let lastCheck=0;
    document.onvisibilitychange=async()=>{
        if(document.hidden||Date.now()-lastCheck<60000)return;
        lastCheck=Date.now();
        if(!recent(data.updated,1.5)){
            $("#alert").hidden=false;
            $("#alert").textContent="数据超过 36 小时未更新";
        }
        try{
            const latest=await read(url);
            if(Date.parse(latest.updated)>Date.parse(data.updated)||fallback)$("#refresh").hidden=false;
        }catch{
            $("#alert").hidden=false;
            $("#alert").textContent="暂时无法检查更新，仍显示上一次的数据。";
        }
    };
    document.onclick=e=>{
        document.querySelectorAll("#filters details[open]").forEach(d=>{if(!d.contains(e.target))d.open=false});
        const btn=e.target.closest("button"); if(!btn)return;
        const d=btn.dataset;
        if(d.tab){state.tab=d.tab;update(true)}
        if(btn.id==="reset"||btn.id==="clear")clearFilters();
        if(d.page){page+=Number(d.page);draw();remember();$("section").scrollIntoView()}
        if(d.index!==undefined){
            const item=visible[d.index];
            if(companyView()){
                state.tab="all";
                state.company=item.slug;
                update(true);
            }else viewJob(+d.index,"pushState");
        }
    };
}
async function read(path,signal){
    const timeout=AbortSignal.timeout(9000);
    const res=await fetch(path,{cache:"no-store",signal:signal?AbortSignal.any([signal,timeout]):timeout});
    if(!res.ok)throw Error("unavailable");
    return res.json();
}
(async()=>{
    try{start(await read(url),false)}
    catch{
        try{start(await read("./feed.json"),true)}
        catch{$("#sync").textContent="同步失败";$("#alert").hidden=false;$("#alert").textContent="数据加载失败，请刷新重试。";$("#count").textContent="无法读取数据，请刷新重试。"}
    }
})();
