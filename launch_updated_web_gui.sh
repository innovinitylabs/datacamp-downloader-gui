#!/bin/bash

echo "🚀 Launching DataCamp Downloader Updated Web GUI..."
echo "🔧 Activating updated virtual environment..."

# Set up pyenv environment
export PYENV_ROOT="$HOME/.pyenv"
export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init -)"
eval "$(pyenv virtualenv-init -)"

# Activate the updated virtual environment
pyenv activate datacamp-downloader-updated-env

echo "🌐 Starting updated web server..."
echo "🌐 Starting DataCamp Downloader Updated Web GUI..."
echo "📱 Open your browser and go to: http://localhost:4200"
echo "🔧 Using updated datacamp-downloader with modern Chrome compatibility!"
echo "🛑 Press Ctrl+C to stop the server"

# Start the web GUI
python simple_web_gui.py
