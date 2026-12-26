"use strict";
const tiers = ["New Grad", "Mid / Senior", "Staff+", "Management"];

function jobTier(job) {
    const {title, level, track} = job;
    if (track === "Management" || ["Director", "VP"].includes(level) ||
        /\b(manager|mgr|director|vp|head of|vice president)\b/i.test(title)) return tiers[3];
    if (["Intern","Entry"].includes(level) || /\b(new[- ]grad(?:uate)?|entry[- ]level|internship)\b/i.test(title)) return tiers[0];
    if (["Staff","Senior Staff","Principal"].includes(level) ||
        /\b(distinguished|fellow|principal)\b/i.test(title)) return tiers[2];
    if (["Mid","Senior"].includes(level) || /\b(engineer|scientist) (?:[234]|iii|iv)\b/i.test(title)) return tiers[1];
    return "职级未注明";
}

// Boards also list foreign offices. Accept bare names only for known US locations.
const bareCities = new Set(["Austin","Bellevue","Boulder","Cupertino","Elk Grove","Las Vegas",
    "Mountain View","New York","Palo Alto","San Diego","San Francisco","San Francisco Bay Area",
    "San Jose","San Mateo","Santa Clara","Seattle","Sunnyvale","Redmond","Atlanta","Boston",
    "Chicago","Los Angeles","Menlo Park","Portland","Denver","Dallas","Miami","Cambridge"]);
function cities(location) {
    const found = new Set();
    for (let part of location.split(/[;|/]/)) {
        part = part.trim().replace(/\s*(?:Office\b.*|\(.*)$/i,"").trim();
        if (!part || /^(?:remote|hybrid|no city|europe|united states$|us$|usa\b)/i.test(part) ||
            /\b(?:CRI|GBR|CAN|Canada|UK|Ontario|London|Toronto|Montreal|Berlin|Freiburg|Amsterdam|Paris|Vancouver)\b/i.test(part)) continue;
        const fields = part.split(/\s*,\s*/);
        let city = /^(US|United States)$/i.test(fields[0]) ? fields.at(-1) : fields[0];
        city = city.replace(/^US-[^-]+-|^.+ - /,"").replace(/^New York City$/i,"New York");
        if (/^(Hayes Valley|Old Sixth Ward|Highland Park)$/i.test(city)) city = fields[1];
        if (city === "Washington" && fields[1] === "DC") city = "Washington, DC";
        if (!city || /^(remote|multiple locations|washington|virginia|california|texas|usa|us|united states|[A-Z]{2,3})$/i.test(city)) continue;
        city = city.replace(/ HQ$/, "").replace(/^Greater Seattle Area$/, "Seattle")
            .replace(/^(Manhattan|Grand Central)$/, "New York");
        if (bareCities.has(city) || /, (?:[A-Z]{2}\b|United States|USA|California|Texas|Nevada|Virginia|Arizona|Colorado|Georgia|Michigan|Washington|New York|Pennsylvania|Illinois|Massachusetts|Oregon|North Carolina|Florida|Ohio|Maryland|New Jersey|Tennessee|District of Columbia)/.test(part)
            || /^(US,|United States,|US-|California - )/.test(part) || / County$/.test(part)
            || ["Houston", "Washington, DC"].includes(city)) found.add(city);
    }
    return [...found];
}

function showFit(job, includeAdjacent) {
    return job.status==="open" && (job.fit==="strong_fit" || (includeAdjacent && job.fit==="adjacent"));
}

function rankCities(rows, available = []) {
    const counts = new Map(available.map(city=>[city,0]));
    for (const row of rows) {
        for (const city of new Set(row.links.flatMap(job=>job.cities))) {
            counts.set(city, (counts.get(city)||0)+1);
        }
    }
    return [...counts].sort(([a,n],[b,m])=>m-n || a.localeCompare(b,"en"));
}

function roleCompanies(role, places=[]) {
    return new Set((role.links || [role])
        .filter(link=>!places.length || link.cities.some(city=>places.includes(city)))
        .map(link=>link.company));
}

function matchingCompanies(rows, includeAdjacent, places) {
    const slugs = new Set();
    for(const job of rows){
        if(showFit(job,includeAdjacent))
            for(const slug of roleCompanies(job,places))slugs.add(slug);
    }
    return slugs;
}

function matchesTier(tier, selected) {
    return !selected.length || selected.includes(tier) ||
        (tier==="职级未注明" && selected.some(level=>level!=="Management"));
}

function parseFilters(hash,prefs=""){
    const params=new URLSearchParams(hash||prefs);
    const choice=(name,values)=>values.includes(params.get(name))?params.get(name):values[0];
    return {
        tab:choice("tab",["all","today","companies"]),
        q:params.get("q")||"",directory:params.get("directory")||"",
        company:params.get("company")||"",
        city:[...new Set(params.getAll("city").filter(Boolean))],
        level:tiers.filter(t=>params.getAll("level").includes(t)),
        age:choice("age",["","1","7","30"]),
        sort:choice("sort",["published","firstSeen","company"]),
        include:params.get("include")==="1",
        page:Math.max(0,Math.floor(Number(params.get("page"))||0))
    };
}
function encodeFilters(state){
    const params=new URLSearchParams();
    for(const key of ["tab","q","directory","company","city","level","age","sort","include","page"]){
        const val=state[key];
        if(Array.isArray(val))for(const item of val)params.append(key,item);
        else if(val&&!(key==="sort"&&val==="published"))params.set(key,val===true?"1":val);
    }
    return params.toString();
}

function withinDays(t,n,now=Date.now()){
    const elapsed=now-Date.parse(t);
    return elapsed>=0&&elapsed<n*86400000;
}
function discover(rows,now=Date.now()){
    const today=rows.filter(j=>withinDays(j.firstSeen,1,now));
    return {today,published:today.filter(j=>withinDays(j.published,1,now)).length};
}
function locationSummary(row,places){
    const city=row.cities.find(v=>places.includes(v))||row.cities[0];
    if(!city)return row.location;
    return city+(row.cities.length>1?" +"+(row.cities.length-1):"");
}
function groupJobs(rows){
    const byKey=new Map();
    const ordered=[...rows.filter(j=>j.primary_source!==false),...rows.filter(j=>j.primary_source===false)];
    for(const j of ordered){
        const key=[j.role_id || [j.company,j.signature||j.id].join("/"),j.status,j.fit].join("/");
        if(!byKey.has(key))byKey.set(key,{...j,links:[],cities:[]});
        const role=byKey.get(key);
        role.links.push(j);
        role.cities=[...new Set([...role.cities,...j.cities])];
        for(const field of ["firstSeen","published"]){
            if(Date.parse(j[field])<(Date.parse(role[field])||Infinity))role[field]=j[field];
        }
    }
    return [...byKey.values()];
}

function sectionType(text){
    const title=text.trim().replace(/[:：]$/,"").trim();
    if(title.length>90)return "";
    if(/^(?:(?:your|key|job|core|primary|key job|role) )?responsibilities$|^what you(?:['’]ll| will) (?:do|build|work on|be doing)$|^the impact you.will have$|^your impact$/i.test(title))return "岗位职责";
    if(/^(?:(?:minimum|required|basic|preferred|desired|essential) )?(?:qualifications|requirements|skills|experience)$|^(?:you|what you(?:['’]ll)? bring|what we.re looking for|who you are|what you need|you might thrive in this role if)$/i.test(title))return /preferred|desired/i.test(title)?"加分项":"任职要求";
    if(/^(?:nice to have|bonus points|bonus qualifications|preferred experience)/i.test(title))return "加分项";
    if(/^(?:compensation|benefits|pay range|salary|perks|total rewards)(?: (?:&|and) (?:benefits|perks|compensation))?$/i.test(title))return "薪酬福利";
    return "";
}
function isLabel(text){
    return text.length<75&&(/^(?:about (?:us|the |our )|role overview|the role$|how to apply|why join|equal (?:employment )?opportunity)/i.test(text)&&!/[.!?]$/.test(text)||/^[A-Z][A-Z /&’'-]{3,}$/.test(text));
}
