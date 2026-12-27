async function workdayDescription(id,slug,key) {
    const board=boards[slug]?.workday;
    if(!board)return null;
    const base=new URL(board);
    if(base.protocol!=="https:" || !/^[a-z0-9-]+\.wd\d+\.myworkdayjobs\.com$/.test(base.host)
        || !/^\/[\w-]+$/.test(base.pathname))return null;
    const find=feed=>feed.jobs.find(j=>j.id===id && j.status==="open");
    let job=find(JSON.parse(assets["/feed.json"][1]));
    if(!job){
        const data=await fetch("https://raw.githubusercontent.com/incandescentxxc/ai-infra-job-search/dashboard-data/feed.json",
            {cf:{cacheTtl:120,cacheEverything:true}});
        if(data.ok)job=find(await data.json());
    }
    if(!job)return null;
    const url=new URL(job.url), path=url.pathname.slice(base.pathname.length);
    if(url.origin!==base.origin || !url.pathname.toLowerCase().startsWith(base.pathname.toLowerCase()+"/")
        || !/^\/job\/(?:[\w.-]+\/)?[\w.-]+$/.test(path))return null;
    const endpoint=base.origin+"/wday/cxs/"+base.hostname.split(".")[0]+base.pathname+path;
    const res=await fetch(endpoint,{redirect:"error",headers:{Accept:"application/json"},cf:{cacheTtl:600,cacheEverything:true}});
    if(!res.ok)return null;
    const info=(await res.json()).jobPostingInfo;
    return info?.jobReqId===key?{text:info.jobDescription}:null;
}

// Only call known public boards. Never construct a host from user input.
async function directDescription(slug,key){
    const options={redirect:"error",cf:{cacheTtl:600,cacheEverything:true}};
    if(slug==="mythic-ai" || slug==="velaura-ai"){
        const tenant=slug==="mythic-ai"?"mythic-ai.com":"velaura";
        const res=await fetch("https://api.lever.co/v0/postings/"+tenant+"/"+key+"?mode=json",options);
        if(!res.ok)return null;
        const job=await res.json();
        return {text:[job.description,...job.lists.map(s=>s.content),job.additional].join("\n")};
    }
    let url;
    if(slug==="netflix" && /^\d+$/.test(key))url="https://explore.jobs.netflix.net/careers/job/"+key+"?domain=netflix.com";
    else if(slug==="nuance-labs" && /^[0-9]+-[a-z0-9-]+$/.test(key))url="https://careers.kula.ai/nuance-labs/"+key;
    else if(slug==="openrelay")url="https://openrelay.inc/careers/"+key;
    else if(slug==="sima-ai")url="https://jobs.jobvite.com/simaai/job/"+key+"?nl=1";
    else if(["dreamscale-labs","isoquant","pipeshift","cactus-compute","routerplus","rightnow","unsloth-ai"].includes(slug))
        url="https://www.ycombinator.com/companies/"+slug+"/jobs/"+key;
    else return null;
    const res=await fetch(url,options);
    if(!res.ok)return null;
    const html=await res.text();
    if(slug==="openrelay")return {text:html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/)?.[1]};
    for(const match of html.matchAll(/<script[^>]+type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/g)){
        const data=JSON.parse(match[1]);
        const job=(data["@graph"]||[data]).find(j=>j["@type"]==="JobPosting");
        if(job)return {text:job.description};
    }
    return null;
}

// The build appends assets and the verified board identifiers to this module.
async function original(id) {
    const [slug,source,key,...rest]=id.split("/");
    if(rest.length || !key || !/^[\w-]+$/.test(key) || !/^[\w-]+$/.test(slug)) return null;
    if(source==="workday")return workdayDescription(id,slug,key);
    if(source==="eightfold" && slug==="netflix")return directDescription(slug,key);
    if(source==="direct")return directDescription(slug,key);
    let board=boards[slug]?.[source];
    if(!Object.hasOwn(boards,slug) || (!board && (source==="ashby" || source==="greenhouse"))){
        const res=await fetch("https://raw.githubusercontent.com/incandescentxxc/ai-infra-job-search/dashboard-data/feed.json",
            {cf:{cacheTtl:120,cacheEverything:true}});
        if(!res.ok)return null;
        const feed=await res.json();
        const company=feed.companies.find(c=>c.slug===slug && c.source===source);
        if(!company || !feed.jobs.some(j=>j.id===id && j.status==="open"))return null;
        board=company.board;
        if(!board || !/^[\w-]+$/.test(board))return null;
    }
    let url;
    if(source==="freehire") url="https://freehire.me/api/v1/jobs/"+key;
    else if(source==="greenhouse" && board && /^\d+$/.test(key))
        url="https://boards-api.greenhouse.io/v1/boards/"+encodeURIComponent(board)+"/jobs/"+key;
    else if(source==="ashby" && board)
        url="https://api.ashbyhq.com/posting-api/job-board/"+encodeURIComponent(board);
    else return null;
    const res=await fetch(url,{redirect:"error",cf:{cacheTtl:600,cacheEverything:true}});
    if(!res.ok) return null;
    const raw=await res.json();
    if(source==="ashby"){
        const job=raw.jobs.find(j=>j.id===key);
        return job?.descriptionHtml?.trim()?{text:job.descriptionHtml}:{plain:true,text:job?.descriptionPlain};
    }
    if(source==="greenhouse")return {encoded:true,text:raw.content};
    return {text:(raw.data||raw).description};
}

export default {
    async fetch(request){
        const url=new URL(request.url);
        if(url.pathname==="/description"){
            try {
                const value=await original(url.searchParams.get("id")||"");
                if(value?.text)return Response.json(value,{headers:{"Cache-Control":"private, max-age=600"}});
            } catch {}
            return Response.json({error:"unavailable"},{status:502});
        }
        const path=url.pathname==="/"?"/index.html":url.pathname;
        if(!Object.hasOwn(assets,path))return new Response("Not found",{status:404});
        const [type,body]=assets[path];
        if(type.startsWith("image/")){
            return new Response(Uint8Array.from(atob(body),ch=>ch.charCodeAt(0)),{headers:{
                "Content-Type":type,"Cache-Control":"private, max-age=86400"
            }});
        }
        return new Response(body,{headers:{"Content-Type":type+"; charset=utf-8","Cache-Control":"no-cache"}});
    }
};
