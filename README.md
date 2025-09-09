Simple Flask Web App for AI Demonstration (with Ollama)

Clone the repository

git clone https://github.com/niranjankolpe/simple\_flask\_web\_app\_for\_ai\_demonstration.git
cd simple\_flask\_web\_app\_for\_ai\_demonstration

Create and activate a Python virtual environment

python -m venv venv

On Linux/Mac:

source venv/bin/activate

On Windows (PowerShell):

venv\\Scripts\\Activate.ps1

On Windows (cmd.exe):

venv\\Scripts\\activate.bat

Set the OS Environment Variables: AI\_MODEL\_NAME, URL

Install dependencies

pip install -r requirements.txt

----- Install Ollama -----

Download \& install from: https://ollama.ai/download

After installing, verify:

ollama --version

Pull a small, CPU-friendly model (change if you prefer another)

ollama pull gpt-oss:20b

----- Start services -----

Terminal 1: start Ollama server (keep this running)

ollama serve

Terminal 2 (new terminal, re-activate venv if needed): run Flask app

On Linux/Mac:

source venv/bin/activate

On Windows (cmd.exe):

venv\\Scripts\\activate.bat

python main.py

Now open the displayed url in your browser:

