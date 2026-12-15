// @ts-check
/// <reference path="./navigator.d.ts" />
// Makes the page's JavaScript see the same browser as the request headers: Chrome 117 on
// Windows. Injected before page scripts in every frame. UA comes from recess.constants: Python wraps this file in a block that defines it.
(function () {
  /** @returns {UADataValues} */
  function lowEntropy() {
    return {
      brands: UA.brands.map((b) => ({ ...b })),
      mobile: false,
      platform: "Windows",
    };
  }

  /**
   * @param {string[]} hints
   * @returns {Promise<UADataValues>}
   */
  function getHighEntropyValues(hints) {
    const values = lowEntropy();
    for (const hint of hints ?? []) {
      switch (hint) {
        case "architecture":
          values.architecture = "x86";
          break;
        case "bitness":
          values.bitness = "64";
          break;
        case "model":
          values.model = "";
          break;
        case "wow64":
          values.wow64 = false;
          break;
        case "platformVersion":
          values.platformVersion = UA.platformVersion;
          break;
        case "uaFullVersion":
          values.uaFullVersion = UA.uaFullVersion;
          break;
        case "fullVersionList":
          values.fullVersionList = UA.fullVersionList.map((b) => ({ ...b }));
          break;
      }
    }
    return Promise.resolve(values);
  }

  const userAgentData = {
    get brands() {
      return lowEntropy().brands;
    },
    get mobile() {
      return false;
    },
    get platform() {
      return "Windows";
    },
    getHighEntropyValues,
    toJSON() {
      return lowEntropy();
    },
  };

  /**
   * @param {string} name
   * @param {() => unknown} get
   */
  function override(name, get) {
    Object.defineProperty(Navigator.prototype, name, {
      get,
      configurable: true,
      enumerable: true,
    });
  }
  override("platform", () => "Win32");
  override("userAgentData", () => userAgentData);
})();
