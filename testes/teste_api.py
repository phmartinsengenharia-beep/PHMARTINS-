"""Teste do adaptador API: sem token recusa; com token fictício calcula. Roda local, sem dado real."""
import json, os, subprocess, sys, time, urllib.request, urllib.error
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def pedir(url, token=None, corpo=None):
    req = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo else None,
        headers={"Content-Type": "application/json", **({"Authorization": f"Bearer {token}"} if token else {})})
    try:
        with urllib.request.urlopen(req, timeout=5) as r: return r.status, json.load(r)
    except urllib.error.HTTPError as e: return e.code, json.load(e)

# 1) sem token no ambiente: servidor recusa subir
env = {k: v for k, v in os.environ.items() if k != "AGENTE_PHM_TOKEN"}
p = subprocess.run([sys.executable, "adaptadores/api/servidor.py"], cwd=RAIZ, env=env,
                   capture_output=True, text=True, timeout=10)
assert p.returncode != 0 and "RECUSADO" in (p.stderr + p.stdout), p
print("OK  sem AGENTE_PHM_TOKEN: servidor recusa subir")

# 2) com token fictício: sem header 401, token errado 401, token certo calcula
env["AGENTE_PHM_TOKEN"] = "token-ficticio-de-teste"
srv = subprocess.Popen([sys.executable, "adaptadores/api/servidor.py", "18765"], cwd=RAIZ, env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try: pedir("http://127.0.0.1:18765/ferramentas"); break
        except Exception: time.sleep(0.1)
    assert pedir("http://127.0.0.1:18765/ferramentas")[0] == 401; print("OK  sem header: 401")
    assert pedir("http://127.0.0.1:18765/ferramentas", "errado")[0] == 401; print("OK  token errado: 401")
    cod, r = pedir("http://127.0.0.1:18765/calcular", "token-ficticio-de-teste",
                   {"ferramenta": "pilar_aco", "argumentos": {"A_cm2":49.7,"r_cm":4.0,"KL_m":4.0,"fy_MPa":345,"N_Sd_kN":600}})
    assert cod == 200 and r["resultado"]["Nc_Rd_kN"] == 750.0 and "preliminar" in r["aviso"], r
    print("OK  token certo: calcula Nc_Rd=750.0 kN com aviso")
finally:
    srv.terminate()
print("TESTE API OK")
