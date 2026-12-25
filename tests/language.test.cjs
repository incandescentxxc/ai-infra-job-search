const {test}=require("node:test");
const assert=require("node:assert/strict");
const vm=require("node:vm");
const fs=require("node:fs");
const source=fs.readFileSync("dashboard/app.js","utf8");
const html=fs.readFileSync("dashboard/index.html","utf8");
const dictionary=vm.runInNewContext(source.slice(source.indexOf("const translations="),source.indexOf("// Capture only"))+"\ntranslations");
test("all static Chinese UI strings have English copy",()=>{
    for(const text of html.replace(/<title>.*?<\/title>/,"").split(/<[^>]*>/).concat(
        Array.from(html.matchAll(/(?:title|aria-label|placeholder)="([^"]+)"/g),m=>m[1]))){
        if(/\p{Script=Han}/u.test(text))assert.ok(dictionary[text.trim()],text);
    }
});
test("dynamic UI keys resolve and unknown values pass through",()=>{
    const tr=vm.runInNewContext(source.slice(source.indexOf("const translations="),source.indexOf("// Capture only"))+"\nconst english=true;tr");
    for(const [,key] of source.matchAll(/\btr\("([^"]+)"\)/g))assert.doesNotMatch(tr(key),/\p{Script=Han}/u);
    assert.equal(tr("Mountain View"),"Mountain View");
    assert.equal(tr("职级未注明"),"Unspecified");
});

test("the community footer links to GitHub without a payment option",()=>{
    const footer=html.match(/<footer>([\s\S]*?)<\/footer>/)[1];
    assert.match(footer, /class="star" href="https:\/\/github\.com\/incandescentxxc\/ai-infra-job-search"/);
    assert.match(footer, /class="contribute"/);
    assert.doesNotMatch(footer+source,/ko-fi\.com|sponsorURL|feed\.koFi/i);
    const copy=footer.match(/class="star"[^>]*>([\s\S]*?)<\/a>/)[1];
    const english=copy.split(/<[^>]*>/).map(s=>s.trim()).filter(Boolean).map(s=>dictionary[s]).join(" ");
    assert.equal(english,"Enjoying AI Infra Scout? Give us a ⭐ on GitHub!");
});
