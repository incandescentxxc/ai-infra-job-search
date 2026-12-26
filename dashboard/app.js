"use strict";
const $ = s => document.querySelector(s);
const esc = v => String(v ?? "").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const languageKey="ai-infra-scout.language";
let english=false, snapshotMode=false;
try{english=localStorage.getItem(languageKey)==="en"}catch{}
const translations={
    "喜欢 AI Infra Scout？": "Enjoying AI Infra Scout?",
    "在 GitHub 上给我们一颗 ⭐ 吧！": "Give us a ⭐ on GitHub!",
    "想参与开发或提供反馈？": "Want to contribute or provide feedback?",
    "推荐公司或反馈岗位错判 ↗": "Suggest a company or report a mismatch ↗",
    "我们先从美国在招职位中按部门和标题初筛，大公司再补充技术关键词搜索。读职位描述时，先看团队要交付什么、你负责哪一部分，再看技术要求。公司背景只辅助判断边界情况。管理岗看所带团队，职级不影响匹配度。": "We shortlist open US roles by department and title, adding technical keyword searches at large employers. We look first at what the team builds and what you would own, then at required skills. Company focus helps resolve borderline cases. For managers, we assess the team they lead. Seniority does not affect fit.",
    "高匹配 · Strong Fit": "Strong fit",
    "直接建设训练或推理系统，例如分布式训练、模型服务引擎、ML 编译器、GPU 算子、AI 工作负载性能建模，或训练与推理专用的加速器调度。默认只显示这类职位。": "These roles build training or inference systems directly. Examples include distributed training, serving engines, ML compilers, GPU kernels, AI workload performance modeling and accelerator scheduling for training or serving. Only these roles appear by default.",
    "相关职位 · Adjacent": "Adjacent",
    "打开开关后，还会看到技术可迁移的岗位，例如操作系统、通用 Kubernetes、GPU 网络、高性能存储、智能体平台和后训练工具。搜广推的模型工程与专用 ML 基础设施也归在这里。服务多个业务的通用推理引擎仍可算高匹配。": "Turn on the switch to include related work in operating systems, general Kubernetes development, GPU networking, high-performance storage, agent platforms and post-training tools. Search, ads and recommendation ML roles and their dedicated infrastructure belong here. A general inference engine used by those teams can still be a strong fit.",
    "哪些不会展示？": "What stays off the board?",
    "普通业务后端、产品界面、日常运维、只调用模型 API 或没有工程实现的纯研究。仅在技能栏提到 GPU 不够。我们分别判断是否直接建设核心系统、是否值得纳入扩展列表。两项判断矛盾、尚未完成精筛或未确认开放的岗位暂不展示。": "Business backends, product interfaces, routine operations, simple model API integrations and research without implementation are outside scope. Listing GPU skills alone is insufficient. We check direct fit and broader relevance separately. Conflicting results, pending reviews and unconfirmed openings stay hidden.",
    "全部职位": "All jobs",
    "今日发现": "New today",
    "公司": "Companies",
    "同步中…": "Syncing…",
    "高匹配": "Strong fit",
    "也显示相关职位": "Include adjacent",
    "筛选说明": "How we screen",
    "搜索": "Search",
    "重置": "Reset",
    "有新数据，点击更新": "New data available. Refresh",
    "正在读取职位…": "Loading jobs…",
    "排序": "Sort",
    "最近发布": "Newest posting",
    "最近发现": "Recently found",
    "公司名称": "Company name",
    "AI Infra Scout　·　时间按本地时区显示，职位状态以招聘官网为准。": "AI Infra Scout · Times are local. Check the employer’s site for current availability.",
    "上一条": "Previous job",
    "下一条": "Next job",
    "关闭": "Close",
    "相关职位": "Adjacent",
    "待确认": "Pending",
    "排除": "Excluded",
    "远程": "Remote",
    "现场": "On-site",
    "混合": "Hybrid",
    "未说明": "Unspecified",
    "管理": "Management",
    "招聘板正常": "Up to date",
    "近 30 天": "Last 30 days",
    "同步失败": "Sync failed",
    "未确认": "Unverified",
    "开放": "Open",
    "已关闭": "Closed",
    "未知": "Unknown",
    "搜索公司或来源": "Search companies or sources",
    "搜索职位、公司或地点": "Search jobs, companies or locations",
    "所有公司": "All companies",
    "职级": "Level",
    "城市": "City",
    "发布时间": "Date posted",
    "24 小时内": "Last 24 hours",
    "近 7 天": "Last 7 days",
    "选择非管理岗时，默认包含职级未注明的岗位。": "Non-management filters include jobs with no stated level.",
    "搜索城市": "Search cities",
    "移除 ": "Remove ",
    "已选公司无结果": "No jobs at this company",
    "发现 ": "Found ",
    "发布 ": "Posted ",
    "取消 24 小时发布限制": "Clear posting date",
    "来源": "Source",
    "开放职位": "Open jobs",
    "覆盖情况": "Coverage",
    "最近同步": "Last sync",
    "职位 / 公司": "Job / Company",
    "地点": "Location",
    "匹配度": "Match",
    "首次发现 / 发布于": "Found / Posted",
    "发布日期": "Posted",
    "当前条件下没有结果。可移除上方条件，或": "No results. Remove a filter or ",
    "重置筛选": "reset filters",
    "上一页": "Previous",
    "下一页": "Next",
    "去官网申请": "Apply",
    "申请地点": "Apply by location",
    "标题包含 ": "Title mentions ",
    "发布于 ": "Posted ",
    "首次发现 ": "First seen ",
    "匹配依据": "Match signals",
    "职位描述": "Job description",
    "正在读取原始职位描述…": "Loading original job description…",
    "目前无法加载职位描述，请通过上方申请入口查看原文。": "Unable to load the description. Use the application link above to see the original.",
    "重试": "Retry",
    "离线快照 ": "Snapshot ",
    "更新于 ": "Updated ",
    "无法读取云端，已加载部署快照": "Live feed unavailable. Showing saved data",
    "数据超过 36 小时未更新": "Data is over 36 hours old",
    "部分公司发现查询失败": "Some company searches failed",
    "覆盖提醒": "Coverage",
    "仅展示已确认开放的职位。": "Only confirmed openings are shown.",
    "数据加载失败，请刷新重试。": "Could not load data. Refresh to retry.",
    "无法读取数据，请刷新重试。": "Data unavailable. Refresh to retry.",
    "职级未注明": "Unspecified",
    "岗位职责": "Responsibilities",
    "加分项": "Preferred",
    "任职要求": "Requirements",
    "薪酬福利": "Compensation",
    "算力与 GPU 云": "Compute and GPU cloud",
    "模型研发与训练": "Model development and training",
    "推理与服务平台": "Inference and serving",
    "自动发现": "Auto-discovered",
    "大型模型或云平台团队": "Large model or cloud teams",
    "芯片与加速系统": "Chips and accelerators"
};
const tr=text=>english && Object.hasOwn(translations,text)?translations[text]:text;
const jobCount=n=>n+(english?(n===1?" job":" jobs"):" 个职位");

// Capture only the original UI, never employer content or user input.
const staticCopy=[];
const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
while(walker.nextNode()){
    const node=walker.currentNode, original=node.data, key=original.trim();
    if(Object.hasOwn(translations,key))staticCopy.push(()=>node.data=original.replace(key,tr(key)));
}
for(const element of document.querySelectorAll("[aria-label],[title],[placeholder]")){
    for(const attr of ["aria-label","title","placeholder"]){
        const key=element.getAttribute(attr);
        if(key)staticCopy.push(()=>element.setAttribute(attr,tr(key)));
    }
}
function translatePage(){
    document.documentElement.lang=english?"en-US":"zh-CN";
    document.title="AI Infra Scout · "+(english?"US AI Infrastructure Jobs":"美国 AI 基础设施职位");
    staticCopy.forEach(apply=>apply());
    $("#language").textContent=english?"中文":"English";
    $("#language").lang=english?"zh-CN":"en";
}
translatePage();
$("#language").onclick=()=>{
    english=!english;
    try{localStorage.setItem(languageKey,english?"en":"zh")}catch{}
    translatePage();
    if(state){
        showStatus(snapshotMode);
        setup();
    }else if(!$("#alert").hidden){
        showFailure();
    }
};
function showFailure(){
    $("#sync").textContent=tr("同步失败");
    $("#alert").hidden=false;
    $("#alert").textContent=tr("数据加载失败，请刷新重试。");
    $("#count").textContent=tr("无法读取数据，请刷新重试。");
}
const labels = {all:"全部职位",strong_fit:"高匹配",adjacent:"相关职位",needs_review:"待确认",excluded:"排除",
    remote:"远程",onsite:"现场",hybrid:"混合",unknown:"未说明",Unknown:"未说明",Management:"管理",IC:"IC",
    ok:"招聘板正常",limited:"近 30 天",failed:"同步失败",unverified:"未确认",open:"开放",closed:"已关闭"};
const label = x => tr(labels[x] || x);
const date = t => Number.isFinite(Date.parse(t)) ? new Date(t).toLocaleDateString(document.documentElement.lang) : tr("未知");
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
    $("#summary").textContent=english?`US AI infrastructure jobs · ${data.companies.length} companies`:"美国 AI 基础设施职位　·　追踪 "+data.companies.length+" 家公司";
    $("#query").value=companyView()?state.directory:state.q;
    $("#query").placeholder=companyView()?tr("搜索公司或来源"):tr("搜索职位、公司或地点");
    $("#sort").hidden=companyView();
    $("#filters").hidden=companyView();
    $("#filters").innerHTML=options("company",[["",tr("所有公司")]])+
        multiple("level",tr("职级"),tiers)+
        multiple("city",tr("城市"),Array.from(new Set([...rankCities(jobs).map(([city])=>city),...state.city])))+
        options("age",[["",tr("发布时间")],["1",tr("24 小时内")],["7",tr("近 7 天")],["30",tr("近 30 天")]]);
    $("#age").value=state.age;
    for(const el of document.querySelectorAll("#filters input"))el.checked=state[el.name].includes(el.value);
    $('input[name="level"]').closest(".pop").insertAdjacentHTML("beforeend",
        '<div class="tier-hint">'+tr("选择非管理岗时，默认包含职级未注明的岗位。")+'</div>');
    const pop=$('input[name="city"]')?.closest(".pop");
    if(pop){
        pop.insertAdjacentHTML("afterbegin",'<input class="city-search" type="search" placeholder="'+tr("搜索城市")+'" aria-label="'+tr("搜索城市")+'">');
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
        button.setAttribute("aria-label",tr("移除 ")+value);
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
        [...j.links.flatMap(l=>[companies[l.company].name,l.location,l.title,...l.departments]),...j.cities].join(" ").toLowerCase().includes(q));
    const {today}=discover(eligible);
    $("#todayCount").textContent=today.filter(j=>showFit(j,include)&&matchesPlace(j)&&
        (!state.company||roleCompanies(j,places).has(state.company))).length;
    const totals=new Map();
    for(const j of jobs) if(showFit(j,include))
        for(const slug of roleCompanies(j))totals.set(slug,(totals.get(slug)||0)+1);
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
    select.replaceChildren(new Option(tr("所有公司"),""),...choices.map(c=>new Option(c.name,c.slug)));
    if(previous&&!allowed.has(previous)){
        const unavailable=new Option(tr("已选公司无结果"),previous);
        unavailable.disabled=true;
        select.add(unavailable);
    }
    select.value=previous;
    const candidates=select.value ? base.flatMap(j=>{
        const offices=j.links.filter(l=>l.company===select.value);
        if(!offices.length)return [];
        return [{...offices[0],links:offices,firstSeen:j.firstSeen,published:j.published,
            cities:[...new Set(offices.flatMap(l=>l.cities))]}];
    }) : base;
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
    const when=tab==="today"?tr("发现 ")+date(j.firstSeen)+" <br>"+tr("发布 ")+date(j.published):date(j.published);
    return org(companies[j.company],j.title,companies[j.company].name)+
        '<span class="place">'+esc(locationSummary(j,state.city))+'</span>'+
        '<span class="level">'+esc(tr(j.tier))+'</span>'+(state.include?pill(j.fit):"")+
        '<span class="date">'+when+'</span>';
}
function companyRow(c){
    return org(c,c.name,tr(c.category))+'<span>'+esc(c.source||"—")+'</span><span>'+jobCount(c.total)+'</span>'+pill(c.health)+'<span class="date">'+date(c.fetched)+'</span>';
}
const pageSize=25;
function draw(){
    const size=pageSize;
    page=Math.min(page,Math.max(0,Math.ceil(visible.length/size)-1));
    const start=page*size;
    const daily=tab==="today";
    $("#count").textContent=english
        ? daily ? visible.length+" found in 24h" : companyView() ? visible.length+(visible.length===1?" company":" companies") : jobCount(visible.length)
        : daily?"24 小时内发现 "+visible.length+" 个":visible.length+(companyView()?" 家公司":" 个职位");
    const shortcut=$("#publishedToday");
    shortcut.hidden=!daily;
    if(daily)shortcut.textContent=state.age==="1"?tr("取消 24 小时发布限制"):english?discover(visible).published+" posted in 24h":"其中 "+discover(visible).published+" 个刚发布";
    $("#rows").classList.toggle("single",!companyView()&&!state.include);
    $("#rows").classList.toggle("daily",daily);
    const heads=companyView()?[tr("公司"),tr("来源"),tr("开放职位"),tr("覆盖情况"),tr("最近同步")]:
        [tr("职位 / 公司"),tr("地点"),tr("职级"),...(state.include?[tr("匹配度")]:[]),daily?tr("首次发现 / 发布于"):tr("发布日期")];
    $("#rows").innerHTML=visible.length?'<div class="row head">'+heads.map(h=>'<span>'+h+'</span>').join("")+'</div>'+
        visible.slice(start,start+size).map((v,i)=>'<button class="row '+(!companyView()&&seen.has(v.signature)?"read":"")+'" data-index="'+(start+i)+'" '+(companyView()&&!v.total?"disabled":"")+' >'+(companyView()?companyRow(v):jobRow(v))+'<span class="arrow">›</span></button>').join(""):
        '<div class="empty">'+tr("当前条件下没有结果。可移除上方条件，或")+'<button id="clear">'+tr("重置筛选")+'</button></div>';
    $("#pages").innerHTML=visible.length<=size?"":'<button data-page="-1" '+(page?"":"disabled")+'>'+tr("上一页")+'</button>'+(page+1)+' / '+Math.ceil(visible.length/size)+'<button data-page="1" '+(start+size>=visible.length?"disabled":"")+'>'+tr("下一页")+'</button>';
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
        button.textContent=tr(group);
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
    const multi=roleCompanies(job).size>1;
    const links=job.links.map(l=>link(l.url,job.links.length===1?tr("去官网申请"):
        (multi?companies[l.company].name+" · ":"")+l.location));
    $("#apply").innerHTML=links.length===1?links[0]:
        '<details><summary>'+tr("申请地点")+' ('+links.length+')</summary><div>'+links.join("")+'</div></details>';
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
    const why=j.reason || (j.signals?.length?tr("标题包含 ")+j.signals.join(english?", ":"、"):"");
    const locations=[...new Set(j.links.flatMap(l=>l.cities))].join(" · ")||j.location;
    const company=companies[j.company];
    const pin='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.6"/></svg>';
    const level='<svg aria-hidden="true" viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="14" rx="3"/><path d="M8 7V4h8v3M3 12q9 4 18 0M12 13v3"/></svg>';
    $("article").innerHTML='<div class="jobIntro">'+
        '<div class="employer">'+companyMark(company)+esc(company.name)+'</div>'+
        '<h2 id="job-title">'+esc(j.title)+'</h2>'+
        '<div class="meta"><span>'+pin+esc(locations)+'</span><span>'+level+esc(tr(j.tier))+'</span></div>'+
        '<div class="times"><span>'+tr("发布于 ")+date(j.published)+'</span><span>'+tr("首次发现 ")+date(j.firstSeen)+'</span></div></div>'+
        (why?'<details class="why"><summary>'+tr("匹配依据")+'</summary><p>'+esc(why)+'</p></details>':"")+
        '<div class="jdHead"><h3>'+tr("职位描述")+'</h3><div id="sections"></div></div>'+
        '<div class="jd" lang="en" aria-live="polite">'+tr("正在读取原始职位描述…")+'</div>';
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
        body.innerHTML=tr("目前无法加载职位描述，请通过上方申请入口查看原文。")+' <button>'+tr("重试")+'</button>';
        body.querySelector("button").onclick=()=>detail(j);
    }
}
function start(feed,fallback){
    snapshotMode=fallback;
    data=feed;
    data.jobs=data.jobs.filter(j=>showFit(j,true));
    companies=Object.fromEntries(data.companies.map(c=>[c.slug,{...c,total:0}]));
    for(const j of data.jobs){
        j.tier=jobTier(j);
        j.cities=cities(j.location);
    }
    jobs=groupJobs(data.jobs.filter(j=>j.status==="open"));

    data.companies=Object.values(companies);
    showStatus(fallback);
    bindFilters();
    bindActions();
}
function showStatus(fallback){
    $("#sync").textContent=(fallback?tr("离线快照 "):tr("更新于 "))+new Date(data.updated).toLocaleString(document.documentElement.lang,{month:"numeric",day:"numeric",hour:"2-digit",minute:"2-digit"});
    const gaps=data.companies.filter(c=>["failed","unverified"].includes(c.health));
    const warnings=[fallback&&tr("无法读取云端，已加载部署快照"),!recent(data.updated,1.5)&&tr("数据超过 36 小时未更新"),gaps.length&&(english?gaps.length+" unverified sources":gaps.length+" 家来源未确认"),data.pending&&(english?data.pending+" pending":data.pending+" 条待精筛"),data.discoveryErrors.length&&tr("部分公司发现查询失败")].filter(Boolean);
    $("#alert").hidden=recent(data.updated,1.5);
    $("#alert").textContent=$("#alert").hidden?"":tr("数据超过 36 小时未更新");
    $("#health").hidden=!warnings.length;
    $("#sync").classList.toggle("warning",!!warnings.length);
    $("#health").innerHTML="<summary>"+tr("覆盖提醒")+"</summary><div>"+warnings.join(" · ")+"　"+esc(gaps.map(c=>c.name).join(english?", ":"、"))+"　"+tr("仅展示已确认开放的职位。")+"</div>";
}
function bindActions(){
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
    const interval=30*60*1000;
    const versionURL=new URL("version.json",url).href;
    let lastCheck=Date.now();
    async function checkVersion(){
        if(document.hidden||Date.now()-lastCheck<interval)return;
        lastCheck=Date.now();
        showStatus(snapshotMode);
        try{
            const latest=await read(versionURL);
            if(Date.parse(latest.updated)>Date.parse(data.updated))$("#refresh").hidden=false;
        }catch{
            // Retry on the next scheduled check. The displayed feed's age drives warnings.
        }
    }
    document.onvisibilitychange=checkVersion;
    setInterval(checkVersion,interval);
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
        catch{showFailure()}
    }
})();
