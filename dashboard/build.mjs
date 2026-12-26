import {readdirSync,readFileSync,writeFileSync,mkdirSync} from "node:fs";
const read=name=>readFileSync(name,"utf8");
const assets={};
for(const [name,type] of Object.entries({"index.html":"text/html","orbit.js":"text/javascript","roles.js":"text/javascript","app.js":"text/javascript","styles.css":"text/css"}))
    assets["/"+name]=[type,read("dashboard/"+name)];
for(const file of readdirSync("dashboard/logos")){
    if(!/^[a-z0-9-]+\.(png|jpg)$/.test(file))continue;
    const type=file.endsWith(".png")?"image/png":"image/jpeg";
    assets["/logos/"+file]=[type,readFileSync("dashboard/logos/"+file,"base64")];
}
assets["/feed.json"]=["application/json",read("feed.json")];
const boards=JSON.parse(read("boards.json"));
for(const company of JSON.parse(assets["/feed.json"][1]).companies){
    if(company.connector==="workday")boards[company.slug]={workday:company.source_url};
}
mkdirSync("worker",{recursive:true});
writeFileSync("worker/index.js",read("dashboard/worker.mjs")+
    "\nconst boards="+JSON.stringify(boards)+";\nconst assets="+JSON.stringify(assets)+";\n");
