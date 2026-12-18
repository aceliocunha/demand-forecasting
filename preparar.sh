#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
java -version
python3 -m venv "$HOME/.venvs/demanda"
source "$HOME/.venvs/demanda/bin/activate"
python -m pip install -r requirements.txt
python -m ipykernel install --user --name demanda --display-name "Demanda (PySpark)"
