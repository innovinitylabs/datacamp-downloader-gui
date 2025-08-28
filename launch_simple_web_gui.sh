#!/bin/bash

# Launch script for DataCamp Downloader Simple Web GUI
echo "🚀 Launching DataCamp Downloader Simple Web GUI..."

# Change to the project directory
cd "/Users/valipokkann/Developer/Learning/DataCamp Downloaded"

# Set up pyenv environment
export PYENV_ROOT="$HOME/.pyenv"
export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init -)"
eval "$(pyenv virtualenv-init -)"

# Activate the virtual environment
echo "🔧 Activating virtual environment..."
pyenv activate datacamp-downloader-env

# Run the simple web GUI
echo "🌐 Starting web server..."
python simple_web_gui.py
