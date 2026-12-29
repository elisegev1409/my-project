// how much memory the page really takes (graphics memory shows up as normal memory here because the 3D runs in software)
import {execSync} from 'child_process';
export const mem=()=>{const o={};for(const l of execSync('ps -eo rss,args').toString().split('\n')){const m=l.match(/^\s*(\d+)\s.*--type=(\S+)/);if(m&&/chrome/.test(l)){const k=m[2]=='renderer'?'page':m[2]=='gpu-process'?'graphics':'other';o[k]=(o[k]||0)+m[1]/1024}}return Object.entries(o).map(([k,v])=>k+' '+v.toFixed(0)+'MB').join('  ')};
