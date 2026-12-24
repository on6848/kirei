"""MCP（stdio、JSON-RPC 2.0）の最小の実装。標準ライブラリだけで動く。
tools は {名前: (関数, 説明, 入力スキーマ)}。関数の戻り値は JSON にして text で返す。"""
import json, sys

VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
S = lambda props, req=(): {"type": "object", "properties": props, "required": list(req), "additionalProperties": False}
STR = {"type": "string"}


def handle(req, tools, name):
    m, i = req.get("method"), req.get("id")
    if i is None:  # 通知には返さない
        return None
    if m == "initialize":
        v = (req.get("params") or {}).get("protocolVersion")
        r = {"protocolVersion": v if v in VERSIONS else VERSIONS[0], "capabilities": {"tools": {}},
             "serverInfo": {"name": name, "version": "1"}}
    elif m == "ping":
        r = {}
    elif m == "tools/list":
        r = {"tools": [{"name": n, "description": d, "inputSchema": s} for n, (_, d, s) in tools.items()]}
    elif m == "tools/call":
        p = req.get("params") or {}
        if p.get("name") not in tools:
            return {"jsonrpc": "2.0", "id": i, "error": {"code": -32602, "message": f"道具 {p.get('name')} は無い"}}
        try:
            out = tools[p["name"]][0](**(p.get("arguments") or {}))
            r = {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}]}
        except Exception as e:  # 入力の誤りも描画の失敗（Chromium の異常終了・時間切れ）も道具の失敗として返す（接続は切らない）
            r = {"content": [{"type": "text", "text": f"失敗：{type(e).__name__}: {e}"}], "isError": True}
    else:
        return {"jsonrpc": "2.0", "id": i, "error": {"code": -32601, "message": f"{m} は無い"}}
    return {"jsonrpc": "2.0", "id": i, "result": r}


def main(tools, name):
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            req = json.loads(line)
        except ValueError:
            out = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "JSON でない"}}
        else:
            out = handle(req, tools, name)
        if out is not None:
            sys.stdout.write(json.dumps(out, ensure_ascii=False) + "\n")
            sys.stdout.flush()
