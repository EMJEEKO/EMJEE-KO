const assert=require('node:assert/strict'),vm=require('node:vm');
const src=require('node:fs').readFileSync(require.resolve('../app.js'),'utf8');
const ctx={};
vm.runInNewContext(src.slice(src.indexOf('function pinOffset'),src.indexOf('function sizePanels')),ctx);
for(const h of [568,844,936,1080]){
 for(const height of [h,h+100,h*3]){
  assert.equal(ctx.pinOffset(height,h)+height,h);
 }
 assert.deepEqual([2*h,h,h/2,0,-h,h/2,h].map(y=>ctx.layerDepth(y,h)),[0,0,.5,1,1,.5,0]);
}
assert(!src.includes('wheelGlide'));
console.log('PASS pin offsets, long chapters, depth limits and backscroll');
