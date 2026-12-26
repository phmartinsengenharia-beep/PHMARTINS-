import subprocess, sys, os
r=subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__),"..","testes","test_oraculo.py")])
sys.exit(r.returncode)
