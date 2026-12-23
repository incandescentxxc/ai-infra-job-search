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
