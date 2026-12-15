// @ts-check
/// <reference path="./bridge.d.ts" />
(function() {
	if (window.v1Query) return;

	let nextId = 1;
	/** Open queries by id. @type {Map<number, QueryConfig>} */
	const pending = new Map();
	/** The Python object; null until the channel is ready. @type {PythonBridge | null} */
	let bridge = null;
	/** Calls made before the channel was ready. @type {Array<[BridgeKind, number, string, boolean]>} */
	const queue = [];

	/**
	 * Send one call to Python, or queue it until the channel is ready.
	 * @param {BridgeKind} kind
	 * @param {number} id
	 * @param {string} request
	 * @param {boolean} persistent
	 */
	function send(kind, id, request, persistent) {
		if (bridge == null) {
			queue.push([kind, id, request, persistent]);
			return;
		}

		bridge.query(kind, id, request, persistent);
	}

	/**
	 * A reply from Python for query `id`.
	 * @param {number} id
	 * @param {boolean} ok
	 * @param {number} code
	 * @param {string} payload
	 */
	function onReply(id, ok, code, payload) {
		const query = pending.get(id);
		if (!query) return;

		if (ok) {
			if (!query.persistent) pending.delete(id);
			try { query.onSuccess?.(payload); } catch (e) { console.error("v1 onSuccess threw", e); }
		} else {
			pending.delete(id);
			try { query.onFailure?.(code, payload); } catch (e) { console.error("v1 onFailure threw", e); }
		}
	}

	window.v1Query = makeQuery("v1Query");
	window.v1QueryCancel = makeCancel("v1Query");
	window.registerV1WebRequestHandler = makeQuery("registerV1WebRequestHandler");
	window.unregisterV1WebRequestHandler = makeCancel("registerV1WebRequestHandler");

	if (typeof qt !== "undefined") {
		new QWebChannel(qt.webChannelTransport, function (channel) {
			bridge = channel.objects.bridge;
			bridge.reply.connect(onReply);

			for (const [kind, id, request, persistent] of queue) {
				bridge.query(kind, id, request, persistent);
			}
			queue.length = 0;
		});
	} else {
		console.error("Could not create channel because `qt` is undefined.");
	}

	/**
	 * Build v1Query or registerV1WebRequestHandler.
	 * @param {"v1Query" | "registerV1WebRequestHandler"} kind
	 */
	function makeQuery(kind) {
		/**
		 * @param {QueryConfig} cfg
		 * @returns {number} the query id
		 */
		return function (cfg) {
			cfg = cfg ?? {};
			const id = nextId++;
			pending.set(id, cfg);
			send(kind, id, cfg.request ?? "", cfg.persistent ?? false);
			return id;
		}
	}

	/**
	 * Build v1QueryCancel or unregisterV1WebRequestHandler.
	 * @param {"v1Query" | "registerV1WebRequestHandler"} kind
	 */
	function makeCancel(kind) {
		/** @param {number} id */
		return function (id) {
			pending.delete(id);
			send(`${kind}Cancel`, id, "", false);
		}
	}
})();
