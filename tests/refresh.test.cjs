const {test}=require("node:test");
const assert=require("node:assert/strict");
const vm=require("node:vm");
const src=require("node:fs").readFileSync("dashboard/app.js","utf8");
const interval=1800000;
function board(snapshotMode=false){
    let now=Date.now(),timer;
    const updated=new Date(now).toISOString(),requests=[],elements={};
    const $=key=>elements[key]??={hidden:true,classList:{toggle(){}}};
    const document={documentElement:{lang:"zh-CN"}};
    const context={URL,document,$,english:false,tr:x=>x,esc:x=>x,bindReader(){},snapshotMode,
        data:{updated,companies:[],discoveryErrors:[]},
        Date:class extends Date{static now(){return now}},
        recent:(s,d)=>now-Date.parse(s)<=d*86400000,
        read:async path=>{requests.push(path);if(requests.length===1)throw Error("offline");
            return {updated:new Date(now).toISOString()}},
        setInterval(fn,ms){assert.equal(ms,interval);timer=fn}};
    vm.runInNewContext(src.match(/const url = .+;/)[0]+"\n"+
        src.slice(src.indexOf("function showStatus"),src.indexOf("async function read"))+
        ";showStatus(snapshotMode);bindActions()",context);
    return {$,requests,document,advance:ms=>now+=ms,tick:()=>timer()};
}
test("foreground checks are throttled, silent on failure and recover without fetching jobs",async()=>{
    const {document,advance,requests,$,tick}=board();
    advance(interval-1);await document.onvisibilitychange();
    assert.equal(requests.length,0);
    advance(1);await document.onvisibilitychange();
    assert.match(requests[0],/\/version\.json$/);
    assert.equal($("#alert").hidden,true);
    assert.equal($("#refresh").hidden,true);
    await tick();assert.equal(requests.length,1);
    document.hidden=true;advance(interval);await tick();assert.equal(requests.length,1);
    document.hidden=false;await document.onvisibilitychange();
    assert.deepEqual(requests,[requests[0],requests[0]]);
    assert.equal($("#refresh").hidden,false);
    assert.equal($("#alert").hidden,true);
});
test("fresh snapshots stay labeled and stale warnings survive network failures",async()=>{
    const {advance,$,tick}=board(true);
    assert.equal($("#alert").hidden,true);
    assert.match($("#sync").textContent,/快照/);
    advance(36*3600000+1);await tick();
    assert.equal($("#alert").hidden,false);
    assert.match($("#alert").textContent,/36/);
});
