/** Pure pan/zoom math. `zoom` is screen pixels per grid square. */
export interface Viewport {
  zoom: number;
  /** Screen position (CSS px) of the map's top-left corner. */
  x: number;
  y: number;
}

export const MIN_ZOOM = 2;
export const MAX_ZOOM = 160;

export function clampZoom(z: number): number {
  return Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, z));
}

/** Fit the whole map in the screen with a margin, centered. */
export function fitViewport(mapW: number, mapH: number, screenW: number, screenH: number, margin = 24): Viewport {
  const zoom = clampZoom(Math.min((screenW - margin * 2) / mapW, (screenH - margin * 2) / mapH));
  return { zoom, x: (screenW - mapW * zoom) / 2, y: (screenH - mapH * zoom) / 2 };
}

/** Zoom by `factor`, keeping the map point under (sx, sy) fixed on screen. */
export function zoomAt(v: Viewport, factor: number, sx: number, sy: number): Viewport {
  const zoom = clampZoom(v.zoom * factor);
  const k = zoom / v.zoom;
  return { zoom, x: sx - (sx - v.x) * k, y: sy - (sy - v.y) * k };
}

export function screenToCell(v: Viewport, sx: number, sy: number): { x: number; y: number } {
  return { x: Math.floor((sx - v.x) / v.zoom), y: Math.floor((sy - v.y) / v.zoom) };
}
