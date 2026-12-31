# every top-level name of all scripts of the page, twice or more = an error in the page
import re,subprocess,sys
A='/home/claude/work/v9/app/';s=open(A+'index.html').read();T=re.findall(r'<script src="([^"]+)"',s)
js=r"""
const fs=require('fs'),path='/home/claude/work/node_modules/';let ac;try{ac=require(path+'acorn')}catch(e){console.log('no acorn');process.exit()}
const seen={};for(const f of process.argv.slice(1)){let t;try{t=ac.parse(fs.readFileSync(f,'utf8'),{ecmaVersion:2024})}catch(e){console.log(f.split('/').pop(),e.message);continue}for(const n of t.body){if(n.type=='VariableDeclaration'&&n.kind!='var')for(const d of n.declarations){const w=p=>{if(!p)return;if(p.type=='Identifier')(seen[p.name]??=[]).push(f.split('/').pop());else if(p.type=='ObjectPattern')p.properties.forEach(q=>w(q.value||q.argument));else if(p.type=='ArrayPattern')p.elements.forEach(w)};w(d.id)}else if(n.type=='FunctionDeclaration'||n.type=='ClassDeclaration')(seen[n.id.name]??=[]).push(f.split('/').pop())}}
for(const k in seen)if(seen[k].length>1)console.log('TWICE',k,seen[k].join(' '));console.log(Object.keys(seen).length,'names')"""
print(subprocess.run(['node','-e',js]+[A+t for t in T if t!='three-bundle.js'],capture_output=True,text=True).stdout)
