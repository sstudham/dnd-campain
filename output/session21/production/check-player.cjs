const fs=require('node:fs'),assert=require('node:assert'),vm=require('node:vm')
let page=fs.readFileSync('../Show/Start.html','utf8')
function el(){return {style:{},children:[],append(t){this.children.push(t)},replaceChildren(){this.children=[]},pause(){this.paused=true},play(){this.paused=false;return Promise.resolve()},addEventListener(k,f){this[k]=f}}}
const elems=Object.fromEntries([...page.matchAll(/id="([^"]+)"/g)].map(x=>[x[1],el()]));const doc=Object.assign(el(),{createElement:el,getElementById:id=>elems[id]})
const ctx=vm.createContext({document:doc});const run=s=>vm.runInContext(s,ctx)
run(page.split('<script>')[1].split('</script>')[0])
const key=k=>doc.keydown({key:k,preventDefault(){}})
const file=f=>assert(fs.existsSync('../Show/'+f),f)
key('c')
for(const k of 'rbiwmf'){
 key(k);file(elems.film.src);let t=run('cues[clip]');assert(t.length);elems.film.currentTime=t[0][0]+.1;elems.film.ontimeupdate();assert(elems.cap.textContent);elems.film.onended();assert(elems.film.hidden);if(k==='f')assert(elems.scene.hidden);else{assert(!elems.scene.hidden);file(elems.scene.src)}
 console.log(k,elems.film.src,t.length,k==='f'?'black':elems.scene.src)
}
for(const k of run("Object.keys(still)")){key(k);file(elems.scene.src);assert(!elems.scene.hidden)}
key('9');let tokens=elems.tokens;assert.equal(tokens.children.length,13)
key('n');assert.equal(tokens.children.length,15);key('n');assert(!elems.danger.hidden);key('u');assert(elems.danger.hidden);tokens.children[0].oncontextmenu({preventDefault(){}});assert.equal(tokens.children.length,14);key('u');assert.equal(tokens.children.length,15)
console.log("PASS")
