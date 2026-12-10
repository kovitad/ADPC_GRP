/* global GRP, L */
(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const roleInfo = {
    shelter: ["Shelters", "#d88b32"], village_point: ["Village points", "#6a66a0"],
    volunteer_centre: ["Volunteer centres", "#437f69"], warning_resource: ["Warning resources", "#805b3c"],
  };
  const blockerNames = {
    hydraulic_domain_unreviewed: "Review the actual hydraulic domain",
    main_stem_and_tributary_boundary_mapping_unreviewed: "Verify main river and tributary inflows",
    terrain_channel_structures_and_vertical_datum_unreviewed: "Check terrain, channels, structures and vertical datum",
    roughness_values_not_approved: "Approve roughness coefficients",
    event_inflow_hydrographs_not_approved: "Approve event inflow hydrographs",
    initial_and_downstream_conditions_missing: "Obtain initial and downstream water conditions",
    independent_observations_missing: "Obtain independent measured observations",
    scientific_acceptance_criteria_missing: "Agree scientific acceptance criteria",
    real_domain_compute_benchmark_missing: "Benchmark the real model domain",
  };
  const element = (tag, text, className) => {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (className) node.className = className;
    return node;
  };
  const date = (value) => new Date(value).toLocaleString("en-GB", { timeZone: "UTC", hour12: false }) + " UTC";
  const number = (value) => Number(value).toLocaleString("en-GB", { maximumFractionDigits: 1 });
  const svgNode = (tag, attrs, text) => {
    const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
    Object.entries(attrs).forEach(([key, value]) => node.setAttribute(key, String(value)));
    if (text !== undefined) node.textContent = text;
    return node;
  };
  const drawChart = (forecast) => {
    const points = forecast.points;
    const first = new Date(points[0].valid_at).getTime();
    const last = new Date(points.at(-1).valid_at).getTime();
    const ceiling = Math.max(...points.map((p) => p.p75), 1) * 1.1;
    const x = (p) => 65 + (new Date(p.valid_at).getTime() - first) / (last - first) * 880;
    const y = (q) => 245 - q / ceiling * 215;
    const svg = svgNode("svg", { viewBox: "0 0 1000 290", role: "img", "aria-label": "Saved candidate discharge: median and P25 to P75 ensemble spread" });
    [0, .5, 1].forEach((fraction) => {
      const value = fraction * ceiling;
      svg.append(svgNode("line", { x1: 65, x2: 945, y1: y(value), y2: y(value), stroke: "#dbe5dd" }));
      svg.append(svgNode("text", { x: 55, y: y(value) + 5, "text-anchor": "end", fill: "#557367", "font-size": 14 }, number(value)));
    });
    svg.append(svgNode("text", { x: 65, y: 17, fill: "#557367", "font-size": 14 }, "Discharge (m³/s)"));
    const band = points.map((p) => `${x(p)},${y(p.p75)}`).concat([...points].reverse().map((p) => `${x(p)},${y(p.p25)}`));
    svg.append(svgNode("polygon", { points: band.join(" "), fill: "#c6def0" }));
    svg.append(svgNode("polyline", { points: points.map((p) => `${x(p)},${y(p.median)}`).join(" "), fill: "none", stroke: "#235a68", "stroke-width": 3 }));
    svg.append(svgNode("text", { x: 65, y: 278, fill: "#557367", "font-size": 13 }, date(points[0].valid_at)));
    svg.append(svgNode("text", { x: 945, y: 278, "text-anchor": "end", fill: "#557367", "font-size": 13 }, date(points.at(-1).valid_at)));
    $("kok-chart").replaceChildren(svg);
  };

  const render = (snapshot) => {
    const counts = Object.fromEntries(Object.keys(roleInfo).map((role) => [role, snapshot.context.filter((p) => p.role === role).length]));
    Object.entries(roleInfo).forEach(([role, [label]]) => {
      const card = element("div", undefined, "kok-count");
      card.append(element("strong", String(counts[role])), element("span", label));
      $("kok-counts").append(card);
    });
    $("kok-saved").textContent = `Saved research data · inputs prepared ${date(snapshot.prepared_at)} · local context exported ${date(snapshot.context_exported_at)}. Not a live feed.`;
    snapshot.blockers.forEach((key) => $("kok-blockers").append(element("li", blockerNames[key] || key.replaceAll("_", " "))));
    $("kok-provenance").textContent = `City rectangle: ${snapshot.bbox.join(", ")} (west, south, east, north). Prepared grid: ${snapshot.grid_size.join(" × ")} cells at ${snapshot.cell_size_m} m. Web previews packaged ${date(snapshot.packaged_at)}.`;
    const bounds = [[snapshot.bbox[1], snapshot.bbox[0]], [snapshot.bbox[3], snapshot.bbox[2]]];
    let map = null;
    let overlay = null;
    let lines = null;
    const groups = {};
    if (typeof L !== "undefined") {
      map = L.map("kok-map", { scrollWheelZoom: false }).fitBounds(bounds);
      L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", { maxZoom: 19, attribution: "© OpenStreetMap contributors" }).addTo(map);
      map.createPane("kokRaster"); map.getPane("kokRaster").style.zIndex = 250;
      L.rectangle(bounds, { fill: false, color: "#6b775d", dashArray: "6 6", weight: 2 }).addTo(map);
      lines = L.layerGroup().addTo(map);
    } else {
      $("kok-map").textContent = "Map library could not load. Source tables and forecast values remain available below. Please reload when connected.";
    }
    Object.entries(roleInfo).forEach(([role, [label, color]]) => {
      if (map) groups[role] = L.layerGroup();
      const row = element("label");
      const check = element("input"); check.type = "checkbox"; check.checked = role === "shelter" || role === "village_point";
      const key = element("span", undefined, "kok-key"); key.style.backgroundColor = color;
      row.append(check, key, element("span", `${label} (${counts[role]})`));
      $("kok-toggles").append(row);
      if (map && check.checked) groups[role].addTo(map);
      check.addEventListener("change", () => {
        if (!map) return;
        if (check.checked) groups[role].addTo(map); else map.removeLayer(groups[role]);
      });
    });
    snapshot.context.forEach((point) => {
      const [label, color] = roleInfo[point.role];
      if (map) {
        const popup = element("div");
        popup.append(element("strong", point.name), element("p", `${label} · source record, not a safety finding`));
        L.circleMarker([point.lat, point.lon], { radius: point.role === "village_point" ? 3 : 6, color, fillColor: color, fillOpacity: .85, weight: 1 }).bindPopup(popup).addTo(groups[point.role]);
      }
      const row = element("tr");
      [point.name, label, point.lat.toFixed(5), point.lon.toFixed(5)].forEach((value) => row.append(element("td", value)));
      $("kok-context-table").append(row);
    });
    snapshot.layers.forEach((layer) => {
      const option = element("option", layer.title); option.value = layer.id; $("kok-layer").append(option);
    });
    const changeLayer = () => {
      const layer = snapshot.layers.find((item) => item.id === $("kok-layer").value);
      $("kok-layer-note").textContent = layer.note;
      $("kok-legend").replaceChildren();
      layer.legend.forEach((item) => {
        const li = element("li"); const key = element("span", undefined, "kok-key"); key.style.backgroundColor = item.color;
        li.append(key, element("span", item.label)); $("kok-legend").append(li);
      });
      if (map) {
        if (overlay) map.removeLayer(overlay);
        overlay = L.imageOverlay(`/api/v1/pilot/kok-research/layers/${layer.id}.png`, bounds, { opacity: .82, pane: "kokRaster" }).addTo(map);
        overlay.on("error", () => { $("kok-layer-note").textContent = "The protected layer could not load. Your session may have expired; reload and sign in again."; });
      }
    };
    $("kok-layer").addEventListener("change", changeLayer); changeLayer();
    $("kok-reset").addEventListener("click", () => { if (map) map.fitBounds(bounds); });
    snapshot.forecasts.forEach((forecast) => {
      const option = element("option", String(forecast.reach_id)); option.value = String(forecast.reach_id); $("kok-reach").append(option);
    });
    const changeReach = () => {
      const id = Number($("kok-reach").value);
      const forecast = snapshot.forecasts.find((item) => item.reach_id === id);
      if (!forecast) return;
      const points = forecast.points;
      const first = points[0]; const last = points.at(-1);
      const peak = points.reduce((a, b) => b.median > a.median ? b : a);
      $("kok-flow-window").textContent = `Saved run-relative window: ${date(forecast.window_start)} to ${date(forecast.window_end)} (end excluded). Reach identity and local relevance await review.`;
      $("kok-flow-summary").textContent = `${number(first.median)} → ${number(last.median)} m³/s · highest median ${number(peak.median)} m³/s at ${date(peak.valid_at)}`;
      drawChart(forecast);
      $("kok-flow-table").replaceChildren();
      points.forEach((point) => {
        const row = element("tr");
        [date(point.valid_at), number(point.median), number(point.p25), number(point.p75)].forEach((value) => row.append(element("td", value)));
        $("kok-flow-table").append(row);
      });
      if (lines) {
        lines.clearLayers();
        snapshot.model_lines.forEach((line) => {
          line.paths.forEach((path) => {
            const label = element("span", `Unreviewed model reach ${line.reach_id}`);
            L.polyline(path.map(([lon, lat]) => [lat, lon]), { color: line.reach_id === id ? "#09564a" : "#6aa39a", weight: line.reach_id === id ? 5 : 3 }).bindTooltip(label).addTo(lines);
          });
        });
      }
    };
    $("kok-reach").addEventListener("change", changeReach); changeReach();
    $("kok-content").hidden = false;
    $("kok-status").hidden = true;
    if (map) window.setTimeout(() => { map.invalidateSize(); map.fitBounds(bounds); }, 0);
  };

  GRP.request("/api/v1/pilot/kok-research").then(render).catch((error) => {
    const status = $("kok-status"); status.className = "kok-error";
    if (error.status === 401) {
      status.textContent = "Please sign in to open the protected research data. ";
      const link = element("a", "Sign in"); link.href = "/"; status.append(link);
    } else if (error.status === 403) {
      status.textContent = "This research workspace is currently limited to ADPC Hub Admins and Platform Admins.";
    } else {
      status.textContent = "The research snapshot is unavailable or incomplete. No layers or forecast results are shown. Ask an administrator to check the prepared bundle.";
    }
  });
})();
