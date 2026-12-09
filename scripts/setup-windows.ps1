$ErrorActionPreference = 'Stop'
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r backend/requirements.txt
npm install
Write-Host 'Setup complete. Start npm run backend and npm run web in separate terminals.'
