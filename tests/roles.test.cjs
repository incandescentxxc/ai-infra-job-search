const {test}=require("node:test");
const assert=require("node:assert/strict");
const vm=require("node:vm");
const fs=require("node:fs");
const {jobTier,cities}=vm.runInNewContext(fs.readFileSync("dashboard/roles.js","utf8")+"\n({jobTier,cities})");
test("management takes precedence over IC seniority",()=>{
    assert.equal(jobTier({title:"Senior Engineering Manager",level:"Senior"}),"Management");
    assert.equal(jobTier({title:"Member of Technical Staff",level:"Unknown"}),"职级未注明");
    for(const [level,tier] of [["Principal","Staff+"],["Intern","New Grad"],["Entry","New Grad"],["Senior","Mid / Senior"]])
        assert.equal(jobTier({level,title:"Engineer"}),tier);
});
test("normalize multiple offices and US region prefixes",()=>{
    assert.deepEqual([...cities("Seattle, WA / New York City, NY; New York; Toronto, CAN")],["Seattle","New York"]);
    assert.deepEqual([...cities("US, CA, Santa Clara; Remote; United States, Washington, Redmond")],["Santa Clara","Redmond"]);
});

test("public scope is strong by default and never includes review or closed roles",()=>{
    const show=vm.runInNewContext(fs.readFileSync("dashboard/roles.js","utf8")+"\nshowFit");
    const fits=["strong_fit","adjacent","excluded","needs_review"];
    for(const expanded of [true,false]){
        assert.deepEqual(fits.filter(fit=>show({fit,status:"open"},expanded)),fits.slice(0,expanded?2:1));
        assert.equal(show({fit:"strong_fit",status:"closed"},expanded),false);
    }
});

test("unleveled roles follow every IC filter but never management alone",()=>{
    const matches=vm.runInNewContext(fs.readFileSync("dashboard/roles.js","utf8")+"\nmatchesTier");
    for(const level of ["New Grad","Mid / Senior","Staff+"]){
        assert(matches("职级未注明",[level]));
        assert(matches("职级未注明",[level,"Management"]));
        assert(!matches("Management",[level]));
    }
    assert(!matches("职级未注明",["Management"]));
    assert(matches("职级未注明",[]));
});

test("cities sorted by distinct job counts with alphabetical ties",()=>{
    const rank=vm.runInNewContext(fs.readFileSync("dashboard/roles.js","utf8")+"\nrankCities");
    const rows=[{links:[{cities:["Austin","Seattle","San Francisco"]},{cities:["Austin"]}]},
                {links:[{cities:["Seattle","Atlanta"]}]}];
    assert.deepEqual(JSON.parse(JSON.stringify(rank(rows,["New York"]))),
        [["Seattle",2],["Atlanta",1],["Austin",1],["San Francisco",1],["New York",0]]);
});

test("companies must have a visible opening in a selected city",()=>{
    const match=vm.runInNewContext(fs.readFileSync("dashboard/roles.js","utf8")+"\nmatchingCompanies");
    const job={company:"a",status:"open",fit:"strong_fit",cities:["Seattle","New York"]};
    const rows=[job,job,{...job,company:"b",fit:"adjacent"},{...job,company:"c",status:"closed"}];
    assert.deepEqual([...match(rows,false,[])],["a"]);
    assert.deepEqual([...match(rows,true,["New York"])],["a","b"]);
    assert.deepEqual([...match(rows,true,["Boston"])],[]);
});

const {parseFilters,encodeFilters}=vm.runInNewContext(fs.readFileSync("dashboard/roles.js","utf8")+"\n({parseFilters,encodeFilters})",{URLSearchParams});
test("restore multiple filters without losing query or sharing read history",()=>{
    const state=parseFilters("tab=today&city=New+York&city=Austin&level=Staff%2B&q=training&include=1&page=2");
    assert.equal(state.city.length,2);
    assert.equal(state.level[0],"Staff+");
    assert.deepEqual(parseFilters(encodeFilters({...state,reads:["private"]})),state);
    assert.equal(encodeFilters({...state,reads:["private"]}).includes("private"),false);
});
test("explicit link takes priority over saved preferences and sanitizes invalid choices",()=>{
    assert.equal(parseFilters("","city=Austin").city[0],"Austin");
    assert.equal(parseFilters("tab=all","city=Austin").city.length,0);
    assert.equal(parseFilters("age=90&sort=unexpected").age,"");
    assert.equal(parseFilters("page=-3").page,0);
});

const {withinDays,discover,groupJobs,locationSummary}=vm.runInNewContext(fs.readFileSync("dashboard/roles.js","utf8")+"\n({withinDays,discover,groupJobs,locationSummary})");
test("three discoveries include one recent publication, an import and an unknown date",()=>{
    const now=Date.parse("2026-12-24T06:00:00Z");
    const firstSeen="2026-12-24T05:00:00Z";
    const {today,published}=discover([firstSeen,"2026-10-15",null].map(date=>({firstSeen,published:date})),now);
    assert.equal(today.length,3);
    assert.equal(published,1);
    assert.equal(withinDays("2026-12-23T06:00:00Z",1,now),false);
    assert.equal(withinDays("2026-12-25",1,now),false);
});
test("new offices preserve old discovery, locations and application links",()=>{
    const [role]=groupJobs(["Seattle","Austin"].map((city,i)=>({company:"co",signature:"v1",firstSeen:i?"2026-01-01":"2026-01-03",cities:[city],url:city})));
    assert.equal(role.firstSeen,"2026-01-01");
    assert.equal(role.links.length,2);
    assert.equal(locationSummary(role,["Austin"]),"Austin +1");
});

test("the company icon inventory is local and contains raster images",()=>{
    const directory="dashboard/logos/";
    const domains=JSON.parse(fs.readFileSync(directory+"domains.json","utf8"));
    for(const slug of Object.keys(domains)){
        const jpg=["meta","modal"].includes(slug);
        const file=fs.readFileSync(directory+slug+(jpg?".jpg":".png"));
        assert.equal(file.readUInt16BE(0),jpg?0xffd8:0x8950,slug);
    }
});

const {sectionType,isLabel}=vm.runInNewContext(fs.readFileSync("dashboard/roles.js","utf8")+"\n({sectionType,isLabel})");
test("reader shortcuts follow actual headings across job boards",()=>{
    for(const heading of ["What You’ll Do","Key job responsibilities","Responsibilities:"])
        assert.equal(sectionType(heading),"岗位职责");
    assert.equal(sectionType("Minimum qualifications:"),"任职要求");
    assert.equal(sectionType("Nice to Have"),"加分项");
    assert.equal(sectionType("Compensation & Benefits"),"薪酬福利");
    assert.ok(isLabel("About the team"));
});
test("reader does not invent sections from prose",()=>{
    for(const line of ["Your responsibilities include building shared infrastructure.","You will work with our team.","About the team, we have more to share."]){
        assert.equal(sectionType(line),"");
        assert.equal(isLabel(line),false);
    }
});

test("shared roles keep every application and scope city filters to the right employer",()=>{
    const match=vm.runInNewContext(fs.readFileSync("dashboard/roles.js","utf8")+"\nmatchingCompanies");
    const rows=["google","deepmind"].map((company,i)=>({company,role_id:"same",
        status:"open",fit:"strong_fit",cities:[i?"Seattle":"Boston"],url:company}));
    const grouped=groupJobs(rows);
    assert.equal(grouped.length,1);
    assert.deepEqual([...grouped[0].links.map(j=>j.url)],["google","deepmind"]);
    assert.deepEqual([...match(grouped,false,[])],["google","deepmind"]);
    assert.deepEqual([...match(grouped,false,["Seattle"])],["deepmind"]);
});

test("official posting leads a merged card without losing the other application",()=>{
    const rows=[false,true].map(primary_source=>({primary_source,company:"example",role_id:"one",
        cities:["Seattle"],status:"open",fit:"strong_fit",url:primary_source?"official":"repost"}));
    const [role]=groupJobs(rows);
    assert.equal(role.url,"official");
    assert.deepEqual([...role.links.map(j=>j.url)],["official","repost"]);
});
