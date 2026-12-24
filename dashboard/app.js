"use strict";
const $ = s => document.querySelector(s);
const esc = v => String(v ?? "").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const labels = {all:"全部职位",strong_fit:"高匹配",adjacent:"相关职位",needs_review:"待确认",excluded:"排除",
    remote:"远程",onsite:"现场",hybrid:"混合",unknown:"未说明",Unknown:"未说明",Management:"管理",IC:"IC",
    ok:"招聘板正常",limited:"近 30 天",failed:"同步失败",unverified:"未确认",open:"开放",closed:"已关闭"};
const label = x => labels[x] || x;
const date = t => Date.parse(t) ? new Date(t).toLocaleDateString("zh-CN") : "未知";
const link = (url,title) => /^https:\/\//i.test(url) ? '<a target="_blank" rel="noopener noreferrer" href="'+esc(url)+'">'+esc(title)+' ↗</a>' : "";
const day = 86400000;
const recent = (t,n) => Date.now()-Date.parse(t)<n*day && Date.parse(t)<=Date.now();
const url = "https://raw.githubusercontent.com/incandescentxxc/ai-infra-job-search/dashboard-data/feed.json";
let data, companies, jobs, visible, tab="all", page=0;
const companyView=()=>tab==="companies";
const options = (id,values) => '<select aria-label="'+esc(values[0][1])+'" id="'+id+'">'+values.map(([k,v])=>'<option value="'+esc(k)+'">'+esc(v)+'</option>').join("")+'</select>';
const multiple = (key,title,values)=>'<details><summary data-name="'+title+'">'+title+'</summary><div class="pop">'+values.map(v=>'<label><input type="checkbox" name="'+key+'" value="'+esc(v)+'">'+esc(label(v))+'</label>').join("")+'</div></details>';
function setup(next="all",company=""){
    tab=next;
    document.querySelectorAll("nav button").forEach(b=>b.classList.toggle("active",b.dataset.tab===tab));
    $("#summary").textContent="美国 AI 基础设施职位　·　追踪 "+data.companies.length+" 家公司";
    $("#query").value="";
    $("#query").placeholder=companyView()?"搜索公司或来源":"搜索职位、公司或地点";
    $("#sort").hidden=companyView();
    $("#filters").innerHTML=companyView()?"":options("company",[["","所有公司"]])+
        multiple("level","职级",tiers)+
        multiple("city","城市",rankCities(jobs).map(([city])=>city))+
        options("age",[["","发布时间"],["1","24 小时内"],["7","近 7 天"],["30","近 30 天"]]);
    if(!companyView()){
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
    }
    if(company) $("#company").add(new Option(companies[company].name,company,true,true));
    render();
}
function group(rows){
    const byKey=new Map();
    for(const j of rows){
        const key=[j.signature,j.status,j.fit].join("/");
        if(!byKey.has(key)) byKey.set(key,{...j,links:[]});
        byKey.get(key).links.push(j);
    }
    return [...byKey.values()];
}
function render(){
    page=0;
    const q=$("#query").value.trim().toLowerCase();
    const include=$("#expand").checked;
    $("#todayCount").textContent=jobs.filter(j=>showFit(j,include)&&recent(j.firstSeen,1)).length;
    const totals=new Map();
    for(const j of jobs) if(showFit(j,include)) totals.set(j.company,(totals.get(j.company)||0)+1);
    for(const c of data.companies)c.total=totals.get(c.slug)||0;
    if(companyView()){
        $("#strong-count").textContent=jobs.filter(j=>j.fit==="strong_fit").length;
        $("#extra").textContent="+"+jobs.filter(j=>j.fit==="adjacent").length;
        visible=data.companies.filter(c=>(c.name+" "+c.source).toLowerCase().includes(q)).sort((a,b)=>b.total-a.total);

        return draw();
    }
    const selected=k=>Array.from(document.querySelectorAll('input[name="'+k+'"]:checked'),e=>e.value);
    const levels=selected("level"), places=selected("city");
    document.querySelectorAll("#filters summary").forEach((s,i)=>{
        const n=[levels,places][i].length;
        s.textContent=s.dataset.name+(n?" · "+n:"");
    });
    const base=data.jobs.filter(j=>
        j.status==="open" && (tab!=="today" || recent(j.firstSeen,1)) &&
        matchesTier(j.tier,levels)&&
        (!$("#age").value||recent(j.published,+$("#age").value))&&
        [companies[j.company].name,j.location,j.title,...j.departments].join(" ").toLowerCase().includes(q));
    // Each dropdown uses the other active filters but excludes its own selection.
    const allowed=matchingCompanies(base,include,places);
    const select=$("#company"), previous=select.value;
    const choices=data.companies.filter(c=>allowed.has(c.slug)).sort((a,b)=>a.name.localeCompare(b.name));
    select.replaceChildren(new Option("所有公司",""),...choices.map(c=>new Option(c.name,c.slug)));
    select.value=allowed.has(previous)?previous:"";
    const candidates=base.filter(j=>!select.value||j.company===select.value);
    // Count distinct roles before applying the city filter so multi-selection stays stable.
    const cityInputs=[...document.querySelectorAll('input[name="city"]')];
    const byCity=new Map(cityInputs.map(input=>[input.value,input]));
    const ranked=rankCities(group(candidates.filter(j=>showFit(j,include))),[...byCity.keys()]);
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
    const filtered=group(candidates.filter(j=>!places.length||j.cities.some(c=>places.includes(c))));
    $("#strong-count").textContent=filtered.filter(j=>j.fit==="strong_fit").length;
    $("#extra").textContent="+"+filtered.filter(j=>j.fit==="adjacent").length;
    const key=$("#sort").value;
    visible=filtered.filter(j=>showFit(j,include)).sort((a,b)=>key==="company"?companies[a.company].name.localeCompare(companies[b.company].name):(Date.parse(b[key])||0)-(Date.parse(a[key])||0));
    draw();
}
function org(c,title,info){
    const tone=c.name.charCodeAt(0)*13%360;
    return '<span class="org"><span class="mark" style="background:hsl('+tone+' 38% 93%);color:hsl('+tone+' 36% 30%)">'+esc(c.name.slice(0,2).toUpperCase())+'</span><span><b>'+esc(title)+'</b><span class="sub">'+esc(info)+'</span></span></span>';
}
const pill=k=>'<span class="pill '+esc(k)+'">'+esc(label(k))+'</span>';
function jobRow(j){
    const locations=[...new Set(j.links.flatMap(l=>l.cities))];
    return org(companies[j.company],j.title,companies[j.company].name)+
        '<span class="place">'+esc(locations.join(" · ")||j.location)+'</span>'+
        '<span class="level">'+esc(j.tier)+'</span>'+pill(j.fit)+
        '<span class="date">'+date(j.published)+'</span>';
}
function companyRow(c){
    return org(c,c.name,c.category)+'<span>'+esc(c.source||"—")+'</span><span>'+c.total+' 个职位</span>'+pill(c.health)+'<span class="date">'+date(c.fetched)+'</span>';
}
function draw(){
    const size=25, start=page*size;
    $("#count").textContent=visible.length+(companyView()?" 家公司":" 个职位");
    const heads=companyView()?["公司","来源","开放职位","覆盖情况","最近同步"]:["职位 / 公司","地点","职级","匹配度","发布日期"];
    $("#rows").innerHTML=visible.length?'<div class="row head">'+heads.map(h=>'<span>'+h+'</span>').join("")+'</div>'+
        visible.slice(start,start+size).map((v,i)=>'<button class="row" data-index="'+(start+i)+'" '+(companyView()&&!v.total?"disabled":"")+' >'+(companyView()?companyRow(v):jobRow(v))+'<span class="arrow">›</span></button>').join(""):
        '<div class="empty">没有符合条件的结果。<button id="clear">查看全部职位 →</button></div>';
    $("#pages").innerHTML=visible.length<=size?"":'<button data-page="-1" '+(page?"":"disabled")+'>上一页</button>'+(page+1)+' / '+Math.ceil(visible.length/size)+'<button data-page="1" '+(start+size>=visible.length?"disabled":"")+'>下一页</button>';
}
// Rebuild the description with inert text and a small set of formatting tags.
function description(body, value){
    if(value.plain){
        body.classList.add("plain");
        body.textContent=value.text.trim().replace(/\n{3,}/g,"\n\n");
        return;
    }
    const template=document.createElement("template");
    template.innerHTML=value.text;
    if(value.encoded) template.innerHTML=template.content.textContent;
    const allowed=new Set("P BR UL OL LI B STRONG EM I H1 H2 H3 H4 DIV BLOCKQUOTE PRE".split(" "));
    function append(parent,node){
        if(node.nodeType===3) return parent.append(node.textContent);
        if(["SCRIPT","STYLE","NOSCRIPT","IFRAME","OBJECT","SVG"].includes(node.nodeName)) return;
        const target=allowed.has(node.nodeName)?document.createElement(node.nodeName):parent;
        for(const child of node.childNodes)append(target,child);
        if(target!==parent)parent.append(target);
    }
    body.replaceChildren();
    append(body,template.content);
    for(const p of body.querySelectorAll("p"))if(!p.textContent.trim())p.remove();
    if(!body.textContent.trim())throw Error("Empty description");
}
const descriptions=new Map();
async function detail(j){
    const why=j.reason || (j.signals.length?"标题包含 "+j.signals.join("、"):"");
    const locations=[...new Set(j.links.flatMap(l=>l.cities))].join(" · ")||j.location;
    const dialog=$("dialog");
    $("article").innerHTML='<small>'+esc(companies[j.company].name)+'</small><h2 id="job-title">'+esc(j.title)+'</h2>'+
        '<div class="meta">'+esc(locations)+' · '+esc(j.tier)+'</div>'+
        '<div class="times">发布于 '+date(j.published)+'　首次发现 '+date(j.firstSeen)+'</div>'+
        '<div class="apply">'+j.links.map(l=>link(l.url,j.links.length===1?"查看原职位并申请":l.location)).join("")+'</div>'+
        (why?'<details class="why"><summary>匹配依据</summary><p>'+esc(why)+'</p></details>':"")+
        '<h3>职位描述</h3><div class="jd" aria-live="polite">正在读取原始职位描述…</div>';
    const body=$(".jd");
    dialog.setAttribute("aria-labelledby","job-title");
    dialog.showModal();
    dialog.scrollTop=0;
    try{
        const value=descriptions.get(j.id)||await read("/description?id="+encodeURIComponent(j.id));
        description(body,value);
        descriptions.set(j.id,value);
    }catch{
        body.textContent="目前无法加载职位描述。请通过上方链接查看原文。";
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
    jobs=group(data.jobs.filter(j=>j.status==="open"));

    data.companies=Object.values(companies);
    $("#sync").textContent=(fallback?"离线快照 ":"更新于 ")+new Date(data.updated).toLocaleString("zh-CN",{month:"numeric",day:"numeric",hour:"2-digit",minute:"2-digit"});
    const gaps=data.companies.filter(c=>["failed","unverified"].includes(c.health));
    const warnings=[fallback&&"无法读取云端，已加载部署快照",!recent(data.updated,1.5)&&"数据超过 36 小时未更新",gaps.length&&gaps.length+" 家来源未确认",data.pending&&data.pending+" 条待精筛",data.discoveryErrors.length&&"部分公司发现查询失败"].filter(Boolean);
    const urgent=warnings.filter(w=>w.includes("快照")||w.includes("36 小时"));
    $("#alert").hidden=!urgent.length;
    $("#alert").textContent=urgent.join(" · ");
    $("#health").hidden=!warnings.length;
    $("#sync").classList.toggle("warning",!!warnings.length);
    $("#health").innerHTML="<summary>"+"覆盖提醒</summary><div>"+warnings.join(" · ")+"　"+esc(gaps.map(c=>c.name).join("、"))+"　仅展示已确认开放的职位。</div>";
    setup();
    $("#expand").onchange=render;
    $("#query").oninput=render;
    $("#filters").onchange=$("#sort").onchange=render;
    document.onclick=e=>{
        document.querySelectorAll("#filters details[open]").forEach(d=>{if(!d.contains(e.target))d.open=false});
        const btn=e.target.closest("button"); if(!btn)return;
        const d=btn.dataset;
        if(d.tab)setup(d.tab);
        if(btn.id==="reset"){$("#expand").checked=false;setup(tab)}
        if(btn.id==="clear")setup();

        if(d.page){page+=Number(d.page);draw();$("section").scrollIntoView()}
        if(d.index!==undefined){
            const item=visible[d.index];
            if(companyView())setup("all",item.slug);else detail(item);
        }
    };
}
async function read(path){
    const res=await fetch(path,{cache:"no-store",signal:AbortSignal.timeout(9000)});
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
