import subprocess
def run_llm(m,p):
    return subprocess.run(["ollama","run",m],input=p,text=True,capture_output=True).stdout
