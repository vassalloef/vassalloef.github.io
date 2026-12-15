(() => {
  'use strict';
  const section = document.querySelector('.family-maps');
  if (!section || !window.L) return;
  const dataset = JSON.parse(document.getElementById('family-map-data').textContent);
  const copy = dataset.copy;

  function detailContent(sites) {
    const content = document.createElement('div');
    content.className = 'map-relatives';
    sites.forEach(site => {
      const heading = document.createElement('strong');
      heading.textContent = site.name;
      content.append(heading);
      const list = document.createElement('ul');
      site.people.forEach(person => {
        const item = document.createElement('li');
        item.textContent = person.name;
        list.append(item);
      });
      content.append(list);
    });
    return content;
  }

  function initialize(card) {
    const sites = dataset.sites.filter(site => card.dataset.countries.split(',').includes(site.country));
    const canvas = card.querySelector('.birth-map');
    const status = card.querySelector('.map-status');
    const map = L.map(canvas, {
      scrollWheelZoom: false,
      minZoom: 3,
      maxZoom: 17,
      zoomControl: false,
      worldCopyJump: false,
      maxBounds: [[-60, -90], [65, 35]],
      maxBoundsViscosity: 0.8,
    });
    map.attributionControl.setPrefix(false);
    L.control.zoom({position: 'topleft', zoomInTitle: copy.zoomIn, zoomOutTitle: copy.zoomOut}).addTo(map);
    const tiles = L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      // OSM requires a Referer. Send only the origin, keeping the unlisted path private.
      referrerPolicy: 'origin',
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a> · <a href="https://www.geonames.org/" target="_blank" rel="noopener">GeoNames</a>',
    }).addTo(map);
    let loadedTiles = 0;
    tiles.on('tileload', () => { loadedTiles += 1; status.hidden = true; });
    tiles.on('tileerror', () => { if (!loadedTiles) { status.textContent = copy.tileError; status.hidden = false; } });
    const layer = L.layerGroup().addTo(map);
    const markers = new Map();
    let activeGroups = '';
    let lastSize = '';
    const bounds = L.latLngBounds(sites.map(site => [site.lat, site.lon]));
    reset();

    function reset() { map.closePopup(); map.fitBounds(bounds, {padding: [42, 42], maxZoom: 7, animate: false}); }
    card.querySelector('.map-reset').addEventListener('click', reset);

    function render() {
      const project = site => map.latLngToContainerPoint([site.lat, site.lon]);
      const groups = FamilyMapCore.clusterSites(sites, project);
      const {x: width, y: height} = map.getSize();
      const labels = FamilyMapCore.placeLabels(groups, project, width, height);
      const visible = groups.filter(group => {
        const {x, y} = project(group);
        return x >= 0 && x <= width && y >= 0 && y <= height;
      });
      // Panning updates labels; clustering depends only on zoom, not viewport edges.
      const signature = visible.map(group => `${group.id}:${labels.get(group.id) || ''}`).join(';');
      if (signature === activeGroups && lastSize === `${width}:${height}`) return;
      activeGroups = signature;
      lastSize = `${width}:${height}`;
      const visibleIds = new Set(visible.map(group => group.id));
      markers.forEach((entry, id) => {
        if (!visibleIds.has(id)) { layer.removeLayer(entry.marker); markers.delete(id); }
      });
      visible.forEach(group => {
        const clustered = group.sites.length > 1;
        const label = clustered ? `+${group.sites.length}` : group.sites[0].name;
        const old = markers.get(group.id);
        if (old) {
          old.contents.querySelector('.map-location-label')?.remove();
          if (!clustered && labels.has(group.id)) {
            const text = document.createElement('span');
            text.className = `map-location-label label-${labels.get(group.id)}`;
            text.textContent = label;
            old.contents.append(text);
          }
          return;
        }
        const icon = document.createElement('span');
        icon.className = clustered ? 'map-cluster-count' : 'map-location-dot';
        if (clustered) icon.textContent = label;
        const contents = document.createElement('span');
        contents.append(icon);
        if (!clustered && labels.has(group.id)) {
          const text = document.createElement('span');
          text.className = `map-location-label label-${labels.get(group.id)}`;
          text.textContent = label;
          contents.append(text);
        }
        const title = clustered ? `${group.sites.length} ${copy.localities}. ${copy.expand}` : `${label}. ${copy.seeRelatives}`;
        const marker = L.marker([group.lat, group.lon], {
          icon: L.divIcon({html: contents, className: clustered ? 'map-cluster' : 'map-location', iconSize: [32, 32], iconAnchor: [16, 16]}),
          title,
          alt: title,
          keyboard: true,
          autoPanOnFocus: false,
          riseOnHover: true,
        }).addTo(layer);
        marker.bindTooltip(detailContent(group.sites), {className: 'family-map-tooltip', opacity: 1, interactive: true});
        let closeTimer;
        const cancelClose = () => clearTimeout(closeTimer);
        const scheduleClose = () => {
          cancelClose();
          closeTimer = setTimeout(() => { if (document.activeElement !== marker.getElement()) marker.closeTooltip(); }, 160);
        };
        marker.off('mouseout', marker.closeTooltip);
        marker.on('mouseout', scheduleClose);
        marker.on('mouseover', cancelClose);
        marker.on('tooltipopen', () => {
          const y = project(group).y;
          const below = y < height / 2;
          const room = below ? height - y : y;
          const tooltip = marker.getTooltip();
          tooltip.options.direction = below ? 'bottom' : 'top';
          tooltip.options.offset = [0, below ? 12 : -12];
          const box = tooltip.getElement();
          box.style.maxHeight = `${Math.min(280, Math.max(100, room - 35))}px`;
          if (!box.dataset.retained) {
            box.addEventListener('pointerenter', cancelClose);
            box.addEventListener('pointerleave', scheduleClose);
            box.dataset.retained = 'true';
          }
          tooltip.update();
        });
        const element = marker.getElement();
        element.setAttribute('aria-label', title);
        element.dataset.locations = String(group.sites.length);
        element.dataset.placeIds = group.sites.map(site => site.id).join(' ');
        markers.set(group.id, {marker, contents});
        element.addEventListener('focus', () => marker.openTooltip());
        element.addEventListener('blur', () => marker.closeTooltip());
        element.addEventListener('keydown', event => {
          if (event.key === 'Escape') { marker.closeTooltip(); map.closePopup(); }
          if (event.key === ' ') { event.preventDefault(); element.click(); }
        });
        if (clustered) {
          marker.on('click', () => {
            marker.closeTooltip();
            const next = L.latLngBounds(group.sites.map(site => [site.lat, site.lon]));
            map.fitBounds(next, {padding: [55, 55], maxZoom: Math.min(17, map.getZoom() + 3), animate: !window.matchMedia('(prefers-reduced-motion: reduce)').matches});
          });
        } else {
          marker.bindPopup(detailContent(group.sites), {className: 'family-map-popup', maxWidth: 300, maxHeight: 240});
          marker.on('popupopen', () => {
            marker.getPopup().getElement().querySelector('.leaflet-popup-close-button').setAttribute('aria-label', copy.close);
          });
          marker.on('click', () => marker.closeTooltip());
        }
      });
    }
    map.on('zoomend moveend resize', render);
    render();
    new ResizeObserver(() => map.invalidateSize({pan: false})).observe(canvas);
    canvas.dataset.ready = 'true';
    status.hidden = true;
  }

  const cards = [...section.querySelectorAll('.birth-map-card')];
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      entries.filter(entry => entry.isIntersecting).forEach(entry => {
        observer.unobserve(entry.target);
        initialize(entry.target);
      });
    }, {rootMargin: '180px'});
    cards.forEach(card => observer.observe(card));
  } else {
    cards.forEach(initialize);
  }
})();
