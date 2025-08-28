# DataCamp Downloader Setup

This repository contains a setup for the [DataCamp Downloader](https://github.com/TRoboto/datacamp-downloader) tool in a separate virtual environment.

## Setup

The tool is already set up in a pyenv virtual environment called `datacamp-downloader-env`.

### Activating the Environment

To activate the virtual environment:

```bash
pyenv activate datacamp-downloader-env
```

### Deactivating the Environment

To deactivate the virtual environment:

```bash
pyenv deactivate
```

## Installation Details

- **Python Version**: 3.11.0
- **Virtual Environment**: `datacamp-downloader-env`
- **Tool Version**: 3.2
- **Key Dependencies**:
  - undetected-chromedriver==3.1.7 (compatible version)
  - selenium>=4.0.0b4
  - requests>=2.25.1
  - beautifulsoup4>=4.9.3

## Usage

### 1. Login to DataCamp

You have two options for authentication:

#### Option A: Username/Password Login
```bash
datacamp login -u [USERNAME] -p [PASSWORD]
```

#### Option B: Token Authentication (Recommended)
```bash
datacamp set-token [TOKEN]
```

**To get your DataCamp authentication token:**

**Firefox:**
1. Visit datacamp.com and log in
2. Open Developer Tools (Cmd + Opt + J on MacOS)
3. Go to Storage tab → Cookies → `https://www.datacamp.com`
4. Find `_dct` key, its Value is your token

**Chrome:**
1. Visit datacamp.com and log in
2. Open Developer Tools (Cmd + Opt + J on MacOS)
3. Go to Application tab → Storage → Cookies → `https://www.datacamp.com`
4. Find `_dct` key, its Value is your token

### 2. List Available Content

List your completed courses:
```bash
datacamp courses
```

List your completed tracks:
```bash
datacamp tracks
```

### 3. Download Content

Download specific courses by ID:
```bash
datacamp download 1 2 3
```

Download all completed courses:
```bash
datacamp download all
```

Download all completed tracks:
```bash
datacamp download all-t
```

### 4. Available Commands

- `datacamp courses` - List completed courses
- `datacamp tracks` - List completed tracks
- `datacamp download [ids]` - Download courses/tracks
- `datacamp login` - Login with username/password
- `datacamp set-token [token]` - Login with token
- `datacamp reset` - Reset session
- `datacamp --help` - Show help

## What Gets Downloaded

By default, the tool downloads:
- Videos
- Slides
- Datasets
- Exercises
- English subtitles
- Transcripts

All content is organized in folders in the current directory.

## Security Note

- Your DataCamp authentication token is unique to you
- **Do not share it publicly**
- Use `datacamp reset` to clear saved credentials when done

## Troubleshooting

If you encounter issues:

1. **Module Import Errors**: The environment is configured with compatible versions
2. **Chrome Driver Issues**: The tool uses undetected-chromedriver to handle this automatically
3. **Authentication Issues**: Try using token authentication instead of username/password

## Disclaimer

This tool is for personal use only. Sharing downloaded content violates DataCamp's Terms of Use.

## Quick Start Script

You can also use the provided `activate_env.sh` script to quickly activate the environment:

```bash
source activate_env.sh
```

This will activate the virtual environment and show you the available commands.

## 🖥️ Graphical User Interface (GUI)

For an easier experience, you can use the provided web-based GUI instead of the command line:

### Launch the Web GUI

**Recommended - Simple Web GUI (no dependency conflicts):**
```bash
./launch_simple_web_gui.sh
```

**Alternative - Flask Web GUI:**
```bash
./launch_web_gui.sh
```

Or manually:
```bash
source activate_env.sh
python simple_web_gui.py  # Simple version
# or
python datacamp_web_gui.py  # Flask version
```

### Web GUI Features

- **🌐 Browser-Based**: Works in any modern web browser
- **🔐 Easy Authentication**: Enter your DataCamp token in a secure field
- **📚 Course Management**: Load, view, and select courses with checkboxes
- **🎯 Track Management**: Load, view, and select tracks with checkboxes
- **📁 Directory Selection**: Choose where to download your content
- **⏳ Real-time Progress**: See live progress updates and logs
- **🎨 Modern Interface**: Beautiful, responsive design with status indicators
- **📱 Mobile Friendly**: Works on desktop, tablet, and mobile devices

### Web GUI Workflow

1. **Launch**: Run `./launch_web_gui.sh`
2. **Open Browser**: Go to `http://localhost:4200`
3. **Login**: Enter your DataCamp token and click "Login"
4. **Load Content**: Click "Load Courses" and/or "Load Tracks"
5. **Select**: Choose which courses/tracks to download
6. **Download**: Click "Download Selected" or "Download All"
7. **Monitor**: Watch progress in the real-time log area

The web GUI automatically handles all the command-line complexity for you and provides a much more user-friendly experience!
