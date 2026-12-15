// Types for bridge.js, for the editor only: never injected or shipped.
// bridge.js pulls this in with a /// <reference> comment on its first lines.

/** What the page passes to v1Query and registerV1WebRequestHandler (CEF message-router shape). */
interface QueryConfig {
  /** JSPB text of a DesktopRequest (v1Query) or empty (registerV1WebRequestHandler). */
  request?: string;
  /** Keep the query open after the first onSuccess (handlers always are). */
  persistent?: boolean;
  onSuccess?: (payload: string) => void;
  onFailure?: (code: number, message: string) => void;
}

/** What the Python Bridge object looks like from JS, through QWebChannel. */
interface PythonBridge {
  /** The @Slot(str, int, str, bool) on the Python side. */
  query(kind: BridgeKind, id: number, request: string, persistent: boolean): void;
  /** The Signal(int, bool, int, str) on the Python side. */
  reply: QtSignal<[id: number, ok: boolean, code: number, payload: string]>;
}

/** The kinds the shim sends; the Python side switches on these. */
type BridgeKind =
  | "v1Query"
  | "v1QueryCancel"
  | "registerV1WebRequestHandler"
  | "registerV1WebRequestHandlerCancel";

interface QtSignal<Args extends unknown[]> {
  connect(callback: (...args: Args) => void): void;
  disconnect(callback: (...args: Args) => void): void;
}

/** The parts of qwebchannel.js the shim uses (prepended to it at injection time). */
declare class QWebChannel {
  constructor(
    transport: unknown,
    initCallback: (channel: { objects: { bridge: PythonBridge } }) => void,
  );
}

/** Set by QtWebEngine when the page has a web channel. */
declare const qt: { webChannelTransport: unknown };

/** The API the store page calls. Optional: it's undefined until the shim has run. */
interface Window {
  v1Query?: (cfg: QueryConfig) => number;
  v1QueryCancel?: (id: number) => void;
  registerV1WebRequestHandler?: (cfg: QueryConfig) => number;
  unregisterV1WebRequestHandler?: (id: number) => void;
}
