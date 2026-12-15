/* Geographic grouping is independent of the map UI so it can be checked offline. */
const FamilyMapCore = (() => {
  'use strict';

  function clusterSites(sites, project, radius = 48) {
    const ordered = [...sites].sort((a, b) => a.id.localeCompare(b.id));
    const pixels = ordered.map(site => project(site));
    const roots = ordered.map((_, i) => i);
    const find = i => roots[i] === i ? i : (roots[i] = find(roots[i]));
    for (let i = 0; i < ordered.length; i += 1) {
      for (let j = i + 1; j < ordered.length; j += 1) {
        if (Math.hypot(pixels[i].x - pixels[j].x, pixels[i].y - pixels[j].y) < radius) {
          roots[find(j)] = find(i);
        }
      }
    }
    const groups = new Map();
    ordered.forEach((site, i) => {
      const root = find(i);
      if (!groups.has(root)) groups.set(root, []);
      groups.get(root).push(site);
    });
    return [...groups.values()].map(members => ({
      id: members.map(site => site.id).join('|'),
      sites: members,
      lat: members.reduce((sum, site) => sum + site.lat, 0) / members.length,
      lon: members.reduce((sum, site) => sum + site.lon, 0) / members.length,
    }));
  }

  function placeLabels(groups, project, width, height) {
    const overlaps = (a, b) => a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1];
    const occupied = groups.map(group => {
      const {x, y} = project(group);
      const r = group.sites.length > 1 ? 21 : 8;
      return [x - r, y - r, x + r, y + r];
    });
    const labels = new Map();
    groups.filter(group => group.sites.length === 1).forEach(group => {
      const {x, y} = project(group);
      const textWidth = Math.min(230, group.sites[0].name.length * 7.5 + 14);
      const options = [
        ['right', [x + 10, y - 12, x + 10 + textWidth, y + 12]],
        ['left', [x - 10 - textWidth, y - 12, x - 10, y + 12]],
      ];
      for (const [side, box] of options) {
        if (box[0] >= 5 && box[2] <= width - 5 && box[1] >= 5 && box[3] <= height - 5 && !occupied.some(other => overlaps(box, other))) {
          occupied.push(box);
          labels.set(group.id, side);
          break;
        }
      }
    });
    return labels;
  }

  return {clusterSites, placeLabels};
})();
if (typeof module === 'object' && module.exports) module.exports = FamilyMapCore;
