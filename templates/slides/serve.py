"""python3 serve.py — テンプレート見本を http://localhost:8768 で表示する。
スマホからは http://<このパソコンのアドレス>:8768/ で開く。"""
import functools, http.server, os

if __name__ == '__main__':
    d = os.path.dirname(os.path.abspath(__file__))
    http.server.ThreadingHTTPServer(('0.0.0.0', 8768), functools.partial(http.server.SimpleHTTPRequestHandler, directory=d)).serve_forever()
