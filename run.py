import streamlit.web.cli as stcli
import os, sys
import time
import webbrowser
from threading import Timer

def resolve_path(path):
    if getattr(sys, "frozen", False):
        basedir = sys._MEIPASS
    else:
        basedir = os.path.dirname(__file__)
    return os.path.join(basedir, path)

def obrir_navegador():
    """Força l'obertura del navegador al cap de 2 segons"""
    print(">>> Intentant obrir navegador a http://localhost:8501 ...", flush=True)
    webbrowser.open_new("http://localhost:8501")

if __name__ == "__main__":
    try:
        # 1. Això fa que els textos surtin a l'instant a la pantalla negra (sense esperar)
        sys.stdout.reconfigure(encoding='utf-8')
        
        print("------------------------------------------------", flush=True)
        print(" INICIANT FINANCES HACKER...", flush=True)
        print("------------------------------------------------", flush=True)

        # 2. Configuració CRÍTICA: Headless = false perquè obri la web!
        os.environ["STREAMLIT_SERVER_PORT"] = "8501"
        os.environ["STREAMLIT_SERVER_HEADLESS"] = "false" 
        
        app_path = resolve_path("app.py")
        print(f"Llegint arxiu de l'app a: {app_path}", flush=True)

        # 3. Programem que s'obri el navegador en 3 segons (mentre Streamlit arrenca)
        Timer(3, obrir_navegador).start()

        # 4. Preparem la comanda d'arrencada
# 4. Preparem la comanda d'arrencada amb configuració ANTI-BLOQUEIG
        sys.argv = [
            "streamlit",
            "run",
            app_path,
            "--global.developmentMode=false",
            "--server.fileWatcherType=none",  # <--- CLAU: Això evita el bloqueig
            "--server.headless=true",         # Deixem que el teu Timer obri el navegador, no Streamlit
            "--server.runOnSave=false",       # Evita intents de recàrrega
            "--server.port=8501",
            "--server.address=127.0.0.1",     # Més segur i ràpid que localhost
            "--browser.gatherUsageStats=false" # Evita connexions innecessàries
        ]
        print("Arrencant el servidor...", flush=True)
        sys.exit(stcli.main())

    except Exception as e:
        print("\n!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!", flush=True)
        print("ERROR FATAL:", flush=True)
        print(e, flush=True)
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!", flush=True)
        import traceback
        traceback.print_exc()
        input("\nPrem ENTER per tancar...")