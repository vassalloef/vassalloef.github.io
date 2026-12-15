const {test} = require('node:test');
const assert = require('node:assert/strict');
const {clusterSites, placeLabels} = require('../assets/family-map-core.js');

const sites = [
  {id: 'a', name: 'Cairo Montenotte', lat: 44.4, lon: 8.28},
  {id: 'b', name: 'Rocchetta Cairo', lat: 44.43, lon: 8.30},
  {id: 'c', name: 'Burela', lat: 43.66, lon: -7.36},
];
const projection = scale => site => ({x: site.lon * scale + 500, y: site.lat * scale - 100});

test('nearby localities combine when zoomed out and separate when zoomed in', () => {
  const overview = clusterSites(sites, projection(30));
  assert.deepEqual(overview.map(g => g.sites.map(s => s.id)), [['a', 'b'], ['c']]);
  assert.equal(overview[0].sites.length, 2); // Count places, not their family members.
  const detailed = clusterSites(sites, projection(3000));
  assert.deepEqual(detailed.map(g => g.sites.map(s => s.id)), [['a'], ['b'], ['c']]);
});

test('panning and input order do not change group membership', () => {
  const ids = (list, project) => clusterSites(list, project).map(g => g.id);
  assert.deepEqual(ids(sites, projection(30)), ids([...sites].reverse(), site => {
    const p = projection(30)(site);
    return {x: p.x - 2000, y: p.y + 750};
  }));
});

test('all places survive dense transitive clusters and empty input is safe', () => {
  const chain = ['a', 'b', 'c'].map((id, i) => ({id, name: id, lat: 0, lon: i * 30}));
  const groups = clusterSites(chain, site => ({x: site.lon, y: 0}));
  assert.equal(groups.length, 1);
  assert.deepEqual(groups[0].sites.map(s => s.id), ['a', 'b', 'c']);
  assert.deepEqual(clusterSites([], projection(10)), []);
});

test('labels stay inside the map and do not cover other markers', () => {
  const groups = [
    {id: 'left', x: 9, y: 50, sites: [{name: 'Left'}]},
    {id: 'right', x: 290, y: 100, sites: [{name: 'Right'}]},
    {id: 'outside', x: -100, y: -100, sites: [{name: 'Outside'}]},
    {id: 'cluster', x: 120, y: 100, sites: [{name: 'A'}, {name: 'B'}]},
  ];
  const labels = placeLabels(groups, group => group, 300, 200);
  assert.equal(labels.get('left'), 'right');
  assert.equal(labels.get('right'), 'left');
  assert.equal(labels.has('outside'), false);
  assert.equal(labels.has('cluster'), false);
});
