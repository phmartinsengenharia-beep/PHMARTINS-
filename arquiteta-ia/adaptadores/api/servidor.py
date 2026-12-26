"""API local mínima da Arquiteta IA — só cálculo, com autenticação.
Token vem do ambiente (ARQUITETA_IA_TOKEN, próprio desta frente — não reusa
o do Agente PHM); sem token o servidor RECUSA subir. Só 127.0.0.1.
Nunca credencial no código. Uso:
  ARQUITETA_IA_TOKEN=<seu-token> python3 adaptadores/api/servidor.py [porta]
  curl -H "Authorization: Bearer <seu-token>" localhost:8766/ferramentas
"""
import hmac
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from arquiteta_ia.nucleo import chamar, listar
from arquiteta_ia import AVISO

TOKEN = os.environ.get("ARQUITETA_IA_TOKEN", "")


class Handler(BaseHTTPRequestHandler):
    def _auth(self):
        enviado = self.headers.get("Authorization", "").removeprefix("Bearer ").strip()
        return bool(TOKEN) and hmac.compare_digest(enviado, TOKEN)

    def _json(self, codigo, obj):
        corpo = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):
        if not self._auth():
            return self._json(401, {"erro": "não autorizado"})
        if self.path == "/ferramentas":
            return self._json(200, {"ferramentas": listar(), "aviso": AVISO})
        return self._json(404, {"erro": "rota desconhecida"})

    def do_POST(self):
        if not self._auth():
            return self._json(401, {"erro": "não autorizado"})
        if self.path != "/calcular":
            return self._json(404, {"erro": "rota desconhecida"})
        try:
            dados = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            return self._json(200, chamar(dados["ferramenta"], dados.get("argumentos", {})))
        except Exception as e:
            return self._json(400, {"erro": str(e)})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    if not TOKEN:
        sys.exit("RECUSADO: defina ARQUITETA_IA_TOKEN no ambiente. API sem autenticação não sobe.")
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
    print(f"Arquiteta IA API local em http://127.0.0.1:{porta} (autenticada, só cálculo)")
    HTTPServer(("127.0.0.1", porta), Handler).serve_forever()
