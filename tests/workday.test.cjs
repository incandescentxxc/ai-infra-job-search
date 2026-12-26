const {test}=require("node:test");
const assert=require("node:assert/strict");
const vm=require("node:vm");
const fs=require("node:fs");

test("Workday JD matches the board and requisition in the public feed",async()=>{
    const board="https://example.wd1.myworkdayjobs.com/external";
    const id="example/workday/JR1";
    const job={id,status:"open",url:board+"/job/USA/Engineer_JR1"};
    let calls=0;
    const ctx={URL,boards:{example:{workday:board}},assets:{},fetch:async url=>{
        calls++;
        assert.equal(url,"https://example.wd1.myworkdayjobs.com/wday/cxs/example/external/job/USA/Engineer_JR1");
        return {ok:true,json:async()=>({jobPostingInfo:{jobReqId:"JR1",jobDescription:"GPU"}})};
    }};
    const original=vm.runInNewContext(fs.readFileSync("dashboard/worker.mjs","utf8").split("export default")[0]+"\noriginal",ctx);
    ctx.assets["/feed.json"]=["",JSON.stringify({jobs:[job]})];
    assert.equal((await original(id)).text,"GPU");
    job.url="https://other.example/external/job/USA/Engineer_JR1";
    ctx.assets["/feed.json"]=["",JSON.stringify({jobs:[job]})];
    assert.equal(await original(id),null);
    assert.equal(calls,1);
});
