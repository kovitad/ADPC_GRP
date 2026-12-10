// Run with node; dependency-free native-grid lookup checks.
const assert = require('node:assert/strict');
const { sample } = require('../../scripts/templates/kok-depth-probe.js');
const grid = {crs:'EPSG:32647',all_cells_valid:true,columns:3,rows:2,
  transform:[100,30,0,200,0,-30]};
const cells = new Map([[0,1.234567],[4,.04]]);
assert.deepEqual(sample(grid,cells,115,185),{state:'value',depth:1.234567,row:0,col:0});
assert.deepEqual(sample(grid,cells,145,155),{state:'value',depth:.04,row:1,col:1});
assert.deepEqual(sample(grid,cells,175,185),{state:'value',depth:0,row:0,col:2});
assert.equal(sample(grid,cells,100,200).state,'value');
for (const xy of [[99,185],[190,185],[115,201],[115,140]]) {
  assert.equal(sample(grid,cells,...xy).state,'outside');
}
for (const changed of [{all_cells_valid:false},{crs:'EPSG:3857'},
  {transform:[100,30,1,200,0,-30]},{rows:0},{columns:1.5}]) {
  assert.equal(sample({...grid,...changed},cells,115,185).state,'unavailable');
}
assert.equal(sample(grid,null,115,185).state,'unavailable');
assert.equal(sample(grid,cells,NaN,185).state,'unavailable');
assert.equal(sample(grid,new Map([[0,-1]]),115,185).state,'unavailable');
assert.equal(sample(grid,new Map([[0,NaN]]),115,185).state,'unavailable');
console.log('Native-depth lookup checks passed (wet, zero, subthreshold, outside, unavailable).');
