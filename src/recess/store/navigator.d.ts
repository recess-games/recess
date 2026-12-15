// Types for navigator.js, for the editor only: never injected or shipped.
// navigator.js pulls this in with a /// <reference> comment on its first lines.

/** One entry of userAgentData.brands or fullVersionList. */
interface Brand {
  brand: string;
  version: string;
}

/**
 * Injected by Python around navigator.js, from recess.constants, as a block-scoped const:
 * the page's own scripts never see it.
 */
declare const UA: {
  /** Major versions only, e.g. "117" and "8" (what userAgentData.brands shows). */
  brands: Brand[];
  /** Full versions, e.g. "117.0.5938.62" (the fullVersionList high-entropy hint). */
  fullVersionList: Brand[];
  /** e.g. "117.0.5938.62" (the uaFullVersion high-entropy hint). */
  uaFullVersion: string;
  /** e.g. "10.0.0" for Windows 10 (the platformVersion high-entropy hint). */
  platformVersion: string;
};

/** What lowEntropy() and getHighEntropyValues() return. */
interface UADataValues {
  // Low-entropy: always present.
  brands: Brand[];
  mobile: boolean;
  platform: string;
  // High-entropy: only the hints that were asked for.
  architecture?: string;
  bitness?: string;
  model?: string;
  platformVersion?: string;
  uaFullVersion?: string;
  fullVersionList?: Brand[];
  wow64?: boolean;
}
