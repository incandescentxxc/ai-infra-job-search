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

test("sponsorship stays hidden without a valid Ko-fi handle",()=>{
    const getURL=vm.runInNewContext(source.slice(source.indexOf("function sponsorURL"),source.indexOf("function start("))+"\nsponsorURL");
    assert.match(html,/<a id="sponsor" hidden/);
    for(const value of [undefined,null,{},[],true,"","//outside","user?ref=1","https://example.org"])
        assert.equal(getURL(value),null);
    assert.equal(getURL("test_account1"),"https://ko-fi.com/test_account1");
});
