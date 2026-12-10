/* Native-grid lookup only. Missing sparse entries mean zero ONLY for verified complete grids. */
(function (root) {
  "use strict";
  function sample(grid, cells, x, y) {
    if (!grid || grid.crs !== "EPSG:32647" || grid.all_cells_valid !== true ||
        !(cells instanceof Map) || !Number.isFinite(x) || !Number.isFinite(y)) {
      return { state: "unavailable" };
    }
    const t = grid.transform;
    if (!Array.isArray(t) || t.length !== 6 || !t.every(Number.isFinite) ||
        t[2] !== 0 || t[4] !== 0 || t[1] <= 0 || t[5] >= 0 ||
        !Number.isInteger(grid.columns) || grid.columns <= 0 ||
        !Number.isInteger(grid.rows) || grid.rows <= 0) {
      return { state: "unavailable" };
    }
    const col = Math.floor((x - t[0]) / t[1]);
    const row = Math.floor((y - t[3]) / t[5]);
    if (col < 0 || row < 0 || col >= grid.columns || row >= grid.rows) {
      return { state: "outside" };
    }
    const index = row * grid.columns + col;
    const depth = cells.has(index) ? cells.get(index) : 0;
    if (!Number.isFinite(depth) || depth < 0) return { state: "unavailable" };
    return { state: "value", depth, row, col };
  }
  const api = { sample };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.KokDepthProbe = api;
})(globalThis);
