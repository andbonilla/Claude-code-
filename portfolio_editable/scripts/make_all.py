# Builds the four portfolio PDFs (EN/ES x E-commerce first / Advertising first) into build/pdf/
# Usage: python3 scripts/make_all.py      (Windows: python scripts/make_all.py)
import os, sys, subprocess, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, 'build'); OUTD = os.path.join(B, 'pdf'); os.makedirs(OUTD, exist_ok=True)
V = [('en', 'ecom', 'Andrea_Bonilla_Portfolio_2026_EN_Ecommerce-first.pdf'),
     ('en', 'adv', 'Andrea_Bonilla_Portfolio_2026_EN_Advertising-first.pdf'),
     ('es', 'ecom', 'Andrea_Bonilla_Portafolio_2026_ES_Ecommerce-primero.pdf'),
     ('es', 'adv', 'Andrea_Bonilla_Portafolio_2026_ES_Publicidad-primero.pdf')]
for lang, order, name in V:
    subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build.py'), B, lang, order], check=True)
    subprocess.run(['node', os.path.join(ROOT, 'scripts', 'render.js'), B, 'pdf'], check=True)
    shutil.move(os.path.join(B, 'Andrea_Bonilla_Portfolio_2026.pdf'), os.path.join(OUTD, name))
    print('->', name)
subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build.py'), B, 'en', 'ecom'], check=True)
