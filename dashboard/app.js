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
let data, companies, jobs, visible, tab="all", fit="all", page=0, feedback={};
try { feedback=JSON.parse(localStorage.getItem("infra-scout")) || {}; } catch {}
const companyView=()=>tab==="companies";
const options = (id,values) => '<select aria-label="'+esc(values[0][1])+'" id="'+id+'">'+values.map(([k,v])=>'<option value="'+esc(k)+'">'+esc(v)+'</option>').join("")+'</select>';
const multiple = (key,title,values)=>'<details><summary data-name="'+title+'">'+title+'</summary><div class="pop">'+values.map(v=>'<label><input type="checkbox" name="'+key+'" value="'+esc(v)+'">'+esc(label(v))+'</label>').join("")+'</div></details>';
function setup(next="all",company=""){
    tab=next; fit="all";
    document.querySelectorAll("nav button").forEach(b=>b.classList.toggle("active",b.dataset.tab===tab));
    $("#heading").textContent=companyView()?"追踪公司":tab==="today"?"今日新增":"职位看板";
    $("#summary").textContent=companyView()?"本轮发现 "+data.discovered+" 家候选公司，尚未核验":tab==="today"?"过去 24 小时首次发现 · 仅开放岗位":data.companies.length+" 家公司 · 美国岗位 · 全职级";
    $("#query").value="";
    $("#query").placeholder=companyView()?"搜索公司或来源":"搜索职位、公司或地点";
    $("#sort").hidden=companyView();
    $("#filters").innerHTML=companyView()?"":options("company",[["","所有公司"],...Object.values(companies).sort((a,b)=>a.name.localeCompare(b.name)).map(c=>[c.slug,c.name])])+
        multiple("level","职级",["Intern","Entry","Mid","Senior","Staff","Senior Staff","Principal","Director","VP","Other","Unknown"])+
        multiple("track","方向",["IC","Management","Unknown"])+
        options("mode",[["","办公方式"],...["remote","hybrid","onsite","unknown"].map(k=>[k,label(k)])])+
        options("age",[["","发布时间"],["1","24 小时内"],["7","近 7 天"],["30","近 30 天"]])+
        (tab==="today"?"":options("status",[["open","开放"],["unverified","未确认"],["closed","已关闭"],["","所有状态"]]))+
        options("rating",[["","所有反馈"],["yes","感兴趣"],["no","不相关"]]);
    if(company) $("#company").value=company;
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
    if(companyView()){
        visible=data.companies.filter(c=>(c.name+" "+c.source).toLowerCase().includes(q)).sort((a,b)=>b.total-a.total);
        $("#cards").innerHTML="";
        return draw();
    }
    const selected=k=>Array.from(document.querySelectorAll('input[name="'+k+'"]:checked'),e=>e.value);
    const levels=selected("level"), tracks=selected("track");
    document.querySelectorAll("#filters summary").forEach((s,i)=>{
        const n=[levels,tracks][i].length;
        s.textContent=s.dataset.name+(n?" · "+n:"");
    });
    const matches=(id,v)=>!$(id)?.value || $(id).value===v;
    const filtered=group(data.jobs.filter(j=>
        (tab!=="today" || (recent(j.firstSeen,1)&&j.status==="open")) &&
        matches("#company",j.company)&&matches("#status",j.status)&&matches("#mode",j.mode)&&matches("#rating",feedback[j.id])&&
        (!levels.length||levels.includes(j.level))&&(!tracks.length||tracks.includes(j.track))&&
        (!$("#age").value||recent(j.published,+$("#age").value))&&
        [companies[j.company].name,j.location,j.title,...j.departments].join(" ").toLowerCase().includes(q)));
    $("#cards").innerHTML=["all","strong_fit","adjacent","needs_review"].map((k,i)=>
        '<button class="card '+(fit===k?"active":"")+'" data-fit="'+k+'"><i class="'+k+'">'+["≡","✦","◎","?"][i]+'</i>'+label(k)+'<b>'+filtered.filter(j=>k==="all"||j.fit===k).length.toLocaleString("en-US")+'</b></button>').join("");
    const key=$("#sort").value;
    visible=filtered.filter(j=>fit==="all"||j.fit===fit).sort((a,b)=>key==="company"?companies[a.company].name.localeCompare(companies[b.company].name):(Date.parse(b[key])||0)-(Date.parse(a[key])||0));
    draw();
}
function org(c,title,info){
    const tone=c.name.charCodeAt(0)*13%360;
    return '<span class="org"><span class="mark" style="background:hsl('+tone+' 38% 93%);color:hsl('+tone+' 36% 30%)">'+esc(c.name.slice(0,2).toUpperCase())+'</span><span><b>'+esc(title)+'</b><span class="sub">'+esc(info)+'</span></span></span>';
}
const pill=k=>'<span class="pill '+esc(k)+'">'+esc(label(k))+'</span>';
function jobRow(j){
    const c=companies[j.company], saved=feedback[j.id];
    return org(c,j.title,c.name+(saved==="yes"?" · ★ 感兴趣":saved?" · 不相关":"")+(j.status==="open"?"":" · "+label(j.status)))+
        '<span class="place">'+esc(j.location)+(j.links.length>1?" 等 "+j.links.length+" 条":"")+'<span class="sub">'+label(j.mode)+'</span></span>'+
        '<span class="level">'+label(j.level)+'<span class="sub">'+label(j.track)+'</span></span>'+pill(j.fit)+
        '<span class="date">'+date(j.published)+'</span>';
}
function companyRow(c){
    return org(c,c.name,c.category)+'<span>'+esc(c.source||"—")+'</span><span>'+c.total+' 个职位</span>'+pill(c.health)+'<span class="date">'+date(c.fetched)+'</span>';
}
function draw(){
    const size=25, start=page*size;
    $("#count").textContent=visible.length+(companyView()?" 家公司":" 个职位");
    const heads=companyView()?["公司","来源","开放职位","覆盖情况","最近同步"]:["职位 / 公司","地点","职级 / 方向","匹配度","发布日期"];
    $("#rows").innerHTML=visible.length?'<div class="row head">'+heads.map(h=>'<span>'+h+'</span>').join("")+'</div>'+
        visible.slice(start,start+size).map((v,i)=>'<button class="row" data-index="'+(start+i)+'">'+(companyView()?companyRow(v):jobRow(v))+'<span class="arrow">›</span></button>').join(""):
        '<div class="empty">没有符合条件的结果。<button id="clear">查看全部职位 →</button></div>';
    $("#pages").innerHTML=visible.length<=size?"":'<button data-page="-1" '+(page?"":"disabled")+'>上一页</button>'+(page+1)+' / '+Math.ceil(visible.length/size)+'<button data-page="1" '+(start+size>=visible.length?"disabled":"")+'>下一页</button>';
}
function detail(j){
    const c=companies[j.company];
    const why=j.reason|| (j.signals.length?"标题包含 "+j.signals.join("、"):"模型基于职位描述分类，未返回逐条理由。");
    $("article").innerHTML='<small>'+esc(c.name)+'</small><h2>'+esc(j.title)+'</h2>'+pill(j.fit)+
        '<p>'+esc([label(j.level),label(j.track),label(j.mode),label(j.status)].join(" · "))+'</p><h3>匹配依据</h3><p>'+esc(why)+'</p><p>Jev · '+label(j.jev)+'　Luna · '+(j.luna?label(j.luna):"未复核")+'</p><p>'+esc(j.flags.join(" · "))+'</p>'+
        '<h3>职位记录</h3><p>'+esc(c.source)+' · '+esc(j.departments.join(" / "))+'</p><p>发布于 '+date(j.published)+'<br>首次发现 '+date(j.firstSeen)+'<br>最后确认 '+date(j.lastSeen)+'</p>'+
        '<h3>我的反馈</h3>'+["yes","no"].map(k=>'<button class="'+(feedback[j.id]===k?"active":"")+'" data-rate="'+k+'">'+(k==="yes"?"★ 感兴趣":"不相关")+'</button>').join("")+'<p class="sub" id="saved">仅保存在当前浏览器，再点一次取消。</p><h3>原始职位</h3>'+j.links.map(l=>link(l.url,l.location)).join("");
    $("article").onclick=e=>{
        const k=e.target.dataset.rate;
        if(!k)return;
        const remove=feedback[j.id]===k;
        for(const l of j.links) if(remove) delete feedback[l.id]; else feedback[l.id]=k;
        detail(j);render();
        try{localStorage.setItem("infra-scout",JSON.stringify(feedback))}catch{$("#saved").textContent="当前浏览器无法保存反馈，请勿刷新。"}
    };
    if(!$("dialog").open) $("dialog").showModal();
}
function start(feed,fallback){
    data=feed;
    companies=Object.fromEntries(data.companies.map(c=>[c.slug,{...c,total:0}]));
    jobs=group(data.jobs.filter(j=>j.status==="open"));
    for(const j of jobs)companies[j.company].total++;
    data.companies=Object.values(companies);
    $("#sync").textContent=(fallback?"离线快照 ":"更新于 ")+new Date(data.updated).toLocaleString("zh-CN",{month:"numeric",day:"numeric",hour:"2-digit",minute:"2-digit"});
    const gaps=data.companies.filter(c=>["failed","unverified"].includes(c.health));
    const warnings=[fallback&&"无法读取云端，已加载部署快照",!recent(data.updated,1.5)&&"数据超过 36 小时未更新",gaps.length&&gaps.length+" 家来源未确认",data.pending&&data.pending+" 条待精筛",data.discoveryErrors.length&&"部分公司发现查询失败"].filter(Boolean);
    $("#health").hidden=!warnings.length;
    $("#sync").classList.toggle("warning",!!warnings.length);
    $("#health").innerHTML="<summary>"+warnings.join(" · ")+"</summary>"+esc(gaps.map(c=>c.name).join("、"))+"　未确认的职位可在状态筛选中查看。";
    setup();
    $("#query").oninput=render;
    $("#filters").onchange=$("#sort").onchange=render;
    document.onclick=e=>{
        document.querySelectorAll("#filters details[open]").forEach(d=>{if(!d.contains(e.target))d.open=false});
        const btn=e.target.closest("button"); if(!btn)return;
        const d=btn.dataset;
        if(d.tab)setup(d.tab);
        if(btn.id==="reset")setup(tab);
        if(btn.id==="clear")setup();
        if(d.fit){fit=d.fit;render()}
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
        catch{$("#sync").textContent="同步失败";$("#count").textContent="无法读取数据，请刷新重试。"}
    }
})();
