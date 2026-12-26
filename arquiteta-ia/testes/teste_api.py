"""Teste do adaptador API: sem token recusa; com token fictício calcula.
Roda local, sem dado real. Uso: python3 testes/teste_api.py"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pedir(url, token=None, corpo=None):
    req = urllib.request.Request(
        url, data=json.dumps(corpo).encode() if corpo else None,
        headers={"Content-Type": "application/json",
                 **({"Authorization": f"Bearer {token}"} if token else {})})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, json.load(e)


env = {k: v for k, v in os.environ.items() if k != "ARQUITETA_IA_TOKEN"}
p = subprocess.run([sys.executable, "adaptadores/api/servidor.py"], cwd=RAIZ, env=env,
                   capture_output=True, text=True, timeout=10)
assert p.returncode != 0 and "RECUSADO" in (p.stderr + p.stdout), p
print("OK  sem ARQUITETA_IA_TOKEN: servidor recusa subir")

env["ARQUITETA_IA_TOKEN"] = "token-ficticio-de-teste"
srv = subprocess.Popen([sys.executable, "adaptadores/api/servidor.py", "18766"], cwd=RAIZ,
                       env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try:
            pedir("http://127.0.0.1:18766/ferramentas")
            break
        except Exception:
            time.sleep(0.1)
    assert pedir("http://127.0.0.1:18766/ferramentas")[0] == 401
    print("OK  sem header: 401")
    assert pedir("http://127.0.0.1:18766/ferramentas", "errado")[0] == 401
    print("OK  token errado: 401")
    cod, r = pedir("http://127.0.0.1:18766/calcular", "token-ficticio-de-teste",
                   {"ferramenta": "conferir_indices",
                    "argumentos": {"area_terreno_m2": 300, "area_projecao_m2": 150,
                                   "area_construida_total_m2": 240}})
    assert cod == 200 and r["resultado"]["taxa_ocupacao_percentual"] == 50.0 \
        and "responsabilidade técnica" in r["aviso"], r
    print("OK  token certo: calcula taxa 50% com aviso")
finally:
    srv.terminate()
print("TESTE API OK")
