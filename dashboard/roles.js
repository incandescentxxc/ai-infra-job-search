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

const priorityCities = ["San Francisco", "Mountain View", "Menlo Park", "Palo Alto", "New York", "Los Angeles"];

function rankCities(rows, available = []) {
    const counts = new Map(available.map(city=>[city,0]));
    for (const row of rows) {
        for (const city of new Set(row.links.flatMap(job=>job.cities))) {
            counts.set(city, (counts.get(city)||0)+1);
        }
    }
    const priority = city => {
        const index = priorityCities.indexOf(city);
        return index < 0 ? priorityCities.length : index;
    };
    return [...counts.keys()].sort((a,b)=>priority(a)-priority(b) ||
        counts.get(b)-counts.get(a) || a.localeCompare(b,"en")).map(city=>[city,counts.get(city)]);
}

function matchesTier(tier, selected) {
    return !selected.length || selected.includes(tier) ||
        (tier==="职级未注明" && selected.some(level=>level!=="Management"));
}
