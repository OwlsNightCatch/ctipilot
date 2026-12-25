import fs from 'fs'
import {createRequire} from 'module'
const dir='/tmp/V2/npm/node_modules/@secvisogram/csaf-validator-lib/'
const v=await import(dir+'validate.js').then(m=>m.default)
const t=await import(dir+(fs.existsSync(dir+'csaf_2_1/mandatoryTests.js')?'csaf_2_1/mandatoryTests.js':'mandatoryTests.js'))
const doc=JSON.parse(fs.readFileSync(process.argv[2]))
let bad=0,n=0
for(const [k,f] of Object.entries(t)){ if(typeof f!=='function')continue; n++; try{const r=await f(doc); if(r&&r.isValid===false){bad++;console.log('FAIL',k,JSON.stringify(r.errors).slice(0,300))}}catch(e){console.log('ERR',k,String(e).slice(0,120))}}
console.log(n,'tests',bad,'failed')
