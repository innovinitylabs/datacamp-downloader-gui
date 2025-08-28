#!/usr/bin/env python3
"""
Simple DataCamp Downloader Web GUI
Using Python's built-in http.server to avoid dependency conflicts
"""

import http.server
import socketserver
import json
import subprocess
import threading
import os
import time
import urllib.parse
from pathlib import Path

# Global variables
courses = []
tracks = []
download_log = []
is_downloading = False
current_status = "Ready"

def log_message(message):
    """Add message to log"""
    global download_log
    timestamp = time.strftime("%H:%M:%S")
    download_log.append(f"[{timestamp}] {message}")
    if len(download_log) > 100:
        download_log = download_log[-100:]

def run_command(command, callback=None):
    """Run a command and handle the result"""
    global is_downloading, current_status
    
    def run():
        global is_downloading, current_status
        try:
            is_downloading = True
            current_status = "Running command..."
            log_message(f"Running: {' '.join(command)}")
            log_message(f"🔧 Environment PATH: {os.environ.get('PATH', 'Not set')[:100]}...")
            
            # Set up environment to use the virtual environment
            env = os.environ.copy()
            if 'VIRTUAL_ENV' in env:
                # Add virtual environment's bin directory to PATH
                venv_bin = os.path.join(env['VIRTUAL_ENV'], 'bin')
                log_message(f"🔧 Virtual env bin path: {venv_bin}")
                if 'PATH' in env:
                    env['PATH'] = venv_bin + os.pathsep + env['PATH']
                else:
                    env['PATH'] = venv_bin
                log_message(f"🔧 Updated PATH: {env['PATH'][:100]}...")
            else:
                log_message("⚠️ No VIRTUAL_ENV found in environment")
            
            log_message(f"🔧 Final command: {' '.join(command)}")
            result = subprocess.run(command, capture_output=True, text=True, timeout=300, env=env)
            
            if callback:
                callback(result)
            else:
                if result.returncode == 0:
                    log_message("✅ Command completed successfully")
                    current_status = "Command completed"
                else:
                    log_message(f"❌ Command failed: {result.stderr}")
                    current_status = "Command failed"
                    
        except subprocess.TimeoutExpired:
            log_message("❌ Command timed out")
            current_status = "Command timed out"
        except Exception as e:
            log_message(f"❌ Error: {str(e)}")
            current_status = "Error occurred"
        finally:
            is_downloading = False
    
    thread = threading.Thread(target=run)
    thread.daemon = True
    thread.start()

def parse_courses_output(output):
    """Parse the courses command output"""
    parsed_courses = []
    lines = output.strip().split('\n')
    for line in lines:
        if '|' in line and not line.startswith('+') and not line.startswith('| ID'):
            parts = [p.strip() for p in line.split('|')]
            if len(parts) >= 3:
                course_id = parts[1]
                title = parts[2]
                parsed_courses.append({'id': course_id, 'title': title})
    return parsed_courses

def parse_tracks_output(output):
    """Parse the tracks command output"""
    parsed_tracks = []
    lines = output.strip().split('\n')
    for line in lines:
        if '|' in line and not line.startswith('+') and not line.startswith('| ID'):
            parts = [p.strip() for p in line.split('|')]
            if len(parts) >= 3:
                track_id = parts[1]
                title = parts[2]
                parsed_tracks.append({'id': track_id, 'title': title})
    return parsed_tracks

def get_datacamp_command():
    """Get the path to the datacamp command"""
    # Try virtual environment first
    if 'VIRTUAL_ENV' in os.environ:
        venv_datacamp = os.path.join(os.environ['VIRTUAL_ENV'], 'bin', 'datacamp')
        if os.path.exists(venv_datacamp):
            return venv_datacamp
    
    # Fallback to PATH
    return 'datacamp'

class DataCampHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(self.get_html().encode())
        elif self.path == '/api/status':
            self.send_json_response({
                'is_downloading': is_downloading,
                'status': current_status,
                'courses_count': len(courses),
                'tracks_count': len(tracks)
            })
        elif self.path == '/api/courses':
            self.send_json_response(courses)
        elif self.path == '/api/tracks':
            self.send_json_response(tracks)
        elif self.path == '/api/log':
            self.send_json_response(download_log)
        else:
            super().do_GET()
    
    def do_POST(self):
        if self.path == '/api/login':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            token = data.get('token', '').strip()
            
            if not token:
                self.send_json_response({'success': False, 'message': 'Token is required'})
                return
            
            log_message("🔐 Logging in...")
            
            def handle_login_result(result):
                if result.returncode == 0:
                    log_message("✅ Login successful!")
                else:
                    log_message(f"❌ Login failed: {result.stderr}")
            
            run_command([get_datacamp_command(), 'set-token', token], handle_login_result)
            self.send_json_response({'success': True, 'message': 'Login initiated'})
            
        elif self.path == '/api/load_courses':
            global courses
            log_message("📚 Loading courses...")
            log_message(f"🔧 Using datacamp command: {get_datacamp_command()}")
            
            def handle_courses_result(result):
                global courses
                log_message(f"📋 Command completed with return code: {result.returncode}")
                if result.returncode == 0:
                    log_message(f"📄 Raw output: {result.stdout[:200]}...")
                    courses = parse_courses_output(result.stdout)
                    log_message(f"✅ Loaded {len(courses)} courses")
                    for course in courses[:3]:  # Show first 3 courses
                        log_message(f"   - {course['id']}: {course['title']}")
                else:
                    log_message(f"❌ Failed to load courses: {result.stderr}")
                    log_message(f"📄 Full error output: {result.stderr}")
            
            run_command([get_datacamp_command(), 'courses'], handle_courses_result)
            self.send_json_response({'success': True, 'message': 'Loading courses...'})
            
        elif self.path == '/api/load_tracks':
            global tracks
            log_message("🎯 Loading tracks...")
            log_message(f"🔧 Using datacamp command: {get_datacamp_command()}")
            
            def handle_tracks_result(result):
                global tracks
                log_message(f"📋 Command completed with return code: {result.returncode}")
                if result.returncode == 0:
                    log_message(f"📄 Raw output: {result.stdout[:200]}...")
                    tracks = parse_tracks_output(result.stdout)
                    log_message(f"✅ Loaded {len(tracks)} tracks")
                    for track in tracks[:3]:  # Show first 3 tracks
                        log_message(f"   - {track['id']}: {track['title']}")
                else:
                    log_message(f"❌ Failed to load tracks: {result.stderr}")
                    log_message(f"📄 Full error output: {result.stderr}")
            
            run_command([get_datacamp_command(), 'tracks'], handle_tracks_result)
            self.send_json_response({'success': True, 'message': 'Loading tracks...'})
            
        elif self.path == '/api/download':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            selected_courses = data.get('courses', [])
            selected_tracks = data.get('tracks', [])
            download_dir = data.get('directory', os.getcwd())
            
            if not selected_courses and not selected_tracks:
                self.send_json_response({'success': False, 'message': 'Please select at least one course or track'})
                return
            
            if not os.path.exists(download_dir):
                os.makedirs(download_dir)
            
            log_message(f"📁 Downloading to: {download_dir}")
            
            cmd = [get_datacamp_command(), 'download']
            cmd.extend(selected_courses)
            cmd.extend(selected_tracks)
            
            def handle_download_result(result):
                if result.returncode == 0:
                    log_message("✅ Download completed successfully!")
                else:
                    log_message(f"❌ Download failed: {result.stderr}")
            
            run_command(cmd, handle_download_result)
            self.send_json_response({'success': True, 'message': 'Download initiated'})
            
        elif self.path == '/api/download_all_courses':
            log_message("📚 Downloading all courses...")
            
            def handle_download_result(result):
                if result.returncode == 0:
                    log_message("✅ Download completed successfully!")
                else:
                    log_message(f"❌ Download failed: {result.stderr}")
            
            run_command([get_datacamp_command(), 'download', 'all'], handle_download_result)
            self.send_json_response({'success': True, 'message': 'Downloading all courses...'})
            
        elif self.path == '/api/download_all_tracks':
            log_message("🎯 Downloading all tracks...")
            
            def handle_download_result(result):
                if result.returncode == 0:
                    log_message("✅ Download completed successfully!")
                else:
                    log_message(f"❌ Download failed: {result.stderr}")
            
            run_command([get_datacamp_command(), 'download', 'all-t'], handle_download_result)
            self.send_json_response({'success': True, 'message': 'Downloading all tracks...'})
        else:
            self.send_error(404)
    
    def send_json_response(self, data):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def get_html(self):
        return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DataCamp Downloader</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header p {{
            opacity: 0.9;
            font-size: 1.1em;
        }}
        
        .content {{
            padding: 30px;
        }}
        
        .section {{
            margin-bottom: 30px;
            padding: 20px;
            border: 1px solid #e1e8ed;
            border-radius: 10px;
            background: #f8f9fa;
        }}
        
        .section h2 {{
            color: #2c3e50;
            margin-bottom: 15px;
            font-size: 1.3em;
        }}
        
        .form-group {{
            margin-bottom: 15px;
        }}
        
        .form-group label {{
            display: block;
            margin-bottom: 5px;
            font-weight: 600;
            color: #34495e;
        }}
        
        .form-group input, .form-group select {{
            width: 100%;
            padding: 12px;
            border: 2px solid #e1e8ed;
            border-radius: 8px;
            font-size: 14px;
            transition: border-color 0.3s;
        }}
        
        .form-group input:focus, .form-group select:focus {{
            outline: none;
            border-color: #3498db;
        }}
        
        .btn {{
            background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            cursor: pointer;
            font-size: 14px;
            font-weight: 600;
            transition: transform 0.2s, box-shadow 0.2s;
            margin-right: 10px;
            margin-bottom: 10px;
        }}
        
        .btn:hover {{
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(52, 152, 219, 0.3);
        }}
        
        .btn:disabled {{
            background: #bdc3c7;
            cursor: not-allowed;
            transform: none;
            box-shadow: none;
        }}
        
        .btn-secondary {{
            background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
        }}
        
        .btn-success {{
            background: linear-gradient(135deg, #27ae60 0%, #229954 100%);
        }}
        
        .btn-warning {{
            background: linear-gradient(135deg, #f39c12 0%, #e67e22 100%);
        }}
        
        .grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 20px;
        }}
        
        .list-container {{
            border: 1px solid #e1e8ed;
            border-radius: 8px;
            background: white;
            max-height: 300px;
            overflow-y: auto;
        }}
        
        .list-item {{
            padding: 10px 15px;
            border-bottom: 1px solid #f1f1f1;
            cursor: pointer;
            transition: background-color 0.2s;
        }}
        
        .list-item:hover {{
            background-color: #f8f9fa;
        }}
        
        .list-item input[type="checkbox"] {{
            margin-right: 10px;
        }}
        
        .status {{
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
            font-weight: 600;
        }}
        
        .status.ready {{
            background-color: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }}
        
        .status.loading {{
            background-color: #fff3cd;
            color: #856404;
            border: 1px solid #ffeaa7;
        }}
        
        .status.error {{
            background-color: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }}
        
        .log-container {{
            background: #2c3e50;
            color: #ecf0f1;
            padding: 15px;
            border-radius: 8px;
            max-height: 200px;
            overflow-y: auto;
            font-family: 'Monaco', 'Menlo', monospace;
            font-size: 12px;
            line-height: 1.4;
        }}
        
        .log-entry {{
            margin-bottom: 5px;
        }}
        
        .help-text {{
            font-size: 12px;
            color: #7f8c8d;
            margin-top: 5px;
        }}
        
        @media (max-width: 768px) {{
            .grid {{
                grid-template-columns: 1fr;
            }}
            
            .header h1 {{
                font-size: 2em;
            }}
            
            .content {{
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 DataCamp Downloader</h1>
            <p>Download your completed courses and tracks with ease</p>
        </div>
        
        <div class="content">
            <!-- Status -->
            <div id="status" class="status ready">
                Ready to start
            </div>
            
            <!-- Authentication -->
            <div class="section">
                <h2>🔐 Authentication</h2>
                <div class="form-group">
                    <label for="token">DataCamp Token:</label>
                    <input type="password" id="token" placeholder="Enter your DataCamp authentication token">
                    <div class="help-text">
                        To get your token: Visit datacamp.com → Developer Tools → Storage → Cookies → Find '_dct' value
                    </div>
                </div>
                <button class="btn" onclick="login()">Login</button>
            </div>
            
            <!-- Content Management -->
            <div class="section">
                <h2>📚 Content Management</h2>
                <div class="grid">
                    <div>
                        <h3>Courses</h3>
                        <button class="btn btn-secondary" onclick="loadCourses()">Load Courses</button>
                        <button class="btn btn-secondary" onclick="selectAllCourses()">Select All</button>
                        <button class="btn btn-secondary" onclick="clearCourses()">Clear</button>
                        <div id="coursesList" class="list-container"></div>
                    </div>
                    <div>
                        <h3>Tracks</h3>
                        <button class="btn btn-secondary" onclick="loadTracks()">Load Tracks</button>
                        <button class="btn btn-secondary" onclick="selectAllTracks()">Select All</button>
                        <button class="btn btn-secondary" onclick="clearTracks()">Clear</button>
                        <div id="tracksList" class="list-container"></div>
                    </div>
                </div>
            </div>
            
            <!-- Download -->
            <div class="section">
                <h2>📥 Download</h2>
                <div class="form-group">
                    <label for="downloadDir">Download Directory:</label>
                    <input type="text" id="downloadDir" value="{os.getcwd()}">
                </div>
                <button class="btn btn-success" onclick="downloadSelected()">Download Selected</button>
                <button class="btn btn-warning" onclick="downloadAllCourses()">Download All Courses</button>
                <button class="btn btn-warning" onclick="downloadAllTracks()">Download All Tracks</button>
            </div>
            
            <!-- Log -->
            <div class="section">
                <h2>📋 Progress & Log</h2>
                <div id="logContainer" class="log-container">
                    <div class="log-entry">Ready to start...</div>
                </div>
            </div>
        </div>
    </div>

    <script>
        let selectedCourses = new Set();
        let selectedTracks = new Set();
        
        // Update status
        function updateStatus() {{
            fetch('/api/status')
                .then(response => response.json())
                .then(data => {{
                    const statusEl = document.getElementById('status');
                    if (data.is_downloading) {{
                        statusEl.className = 'status loading';
                        statusEl.textContent = '⏳ ' + data.status;
                    }} else {{
                        statusEl.className = 'status ready';
                        statusEl.textContent = '✅ ' + data.status;
                    }}
                }});
        }}
        
        // Update log
        function updateLog() {{
            fetch('/api/log')
                .then(response => response.json())
                .then(data => {{
                    const logContainer = document.getElementById('logContainer');
                    logContainer.innerHTML = data.map(entry => 
                        `<div class="log-entry">${{entry}}</div>`
                    ).join('');
                    logContainer.scrollTop = logContainer.scrollHeight;
                }});
        }}
        
        // Login
        function login() {{
            const token = document.getElementById('token').value.trim();
            if (!token) {{
                alert('Please enter your DataCamp token');
                return;
            }}
            
            fetch('/api/login', {{
                method: 'POST',
                headers: {{'Content-Type': 'application/json'}},
                body: JSON.stringify({{token: token}})
            }})
            .then(response => response.json())
            .then(data => {{
                if (data.success) {{
                    updateLog();
                }} else {{
                    alert(data.message);
                }}
            }});
        }}
        
        // Load courses
        function loadCourses() {{
            fetch('/api/load_courses', {{
                method: 'POST',
                headers: {{'Content-Type': 'application/json'}},
                body: JSON.stringify({{}})
            }})
                .then(response => response.json())
                .then(data => {{
                    if (data.success) {{
                        updateLog();
                        setTimeout(updateCourses, 1000);
                    }}
                }});
        }}
        
        // Update courses list
        function updateCourses() {{
            fetch('/api/courses')
                .then(response => response.json())
                .then(data => {{
                    const container = document.getElementById('coursesList');
                    container.innerHTML = data.map(course => 
                        `<div class="list-item">
                            <input type="checkbox" id="course_${{course.id}}" 
                                   onchange="toggleCourse('${{course.id}}', this.checked)">
                            <label for="course_${{course.id}}">${{course.id}}: ${{course.title}}</label>
                        </div>`
                    ).join('');
                }});
        }}
        
        // Load tracks
        function loadTracks() {{
            fetch('/api/load_tracks', {{
                method: 'POST',
                headers: {{'Content-Type': 'application/json'}},
                body: JSON.stringify({{}})
            }})
                .then(response => response.json())
                .then(data => {{
                    if (data.success) {{
                        updateLog();
                        setTimeout(updateTracks, 1000);
                    }}
                }});
        }}
        
        // Update tracks list
        function updateTracks() {{
            fetch('/api/tracks')
                .then(response => response.json())
                .then(data => {{
                    const container = document.getElementById('tracksList');
                    container.innerHTML = data.map(track => 
                        `<div class="list-item">
                            <input type="checkbox" id="track_${{track.id}}" 
                                   onchange="toggleTrack('${{track.id}}', this.checked)">
                            <label for="track_${{track.id}}">${{track.id}}: ${{track.title}}</label>
                        </div>`
                    ).join('');
                }});
        }}
        
        // Toggle course selection
        function toggleCourse(id, checked) {{
            if (checked) {{
                selectedCourses.add(id);
            }} else {{
                selectedCourses.delete(id);
            }}
        }}
        
        // Toggle track selection
        function toggleTrack(id, checked) {{
            if (checked) {{
                selectedTracks.add(id);
            }} else {{
                selectedTracks.delete(id);
            }}
        }}
        
        // Select all courses
        function selectAllCourses() {{
            selectedCourses.clear();
            const checkboxes = document.querySelectorAll('#coursesList input[type="checkbox"]');
            checkboxes.forEach(cb => {{
                cb.checked = true;
                const id = cb.id.replace('course_', '');
                selectedCourses.add(id);
            }});
        }}
        
        // Clear courses
        function clearCourses() {{
            selectedCourses.clear();
            const checkboxes = document.querySelectorAll('#coursesList input[type="checkbox"]');
            checkboxes.forEach(cb => cb.checked = false);
        }}
        
        // Select all tracks
        function selectAllTracks() {{
            selectedTracks.clear();
            const checkboxes = document.querySelectorAll('#tracksList input[type="checkbox"]');
            checkboxes.forEach(cb => {{
                cb.checked = true;
                const id = cb.id.replace('track_', '');
                selectedTracks.add(id);
            }});
        }}
        
        // Clear tracks
        function clearTracks() {{
            selectedTracks.clear();
            const checkboxes = document.querySelectorAll('#tracksList input[type="checkbox"]');
            checkboxes.forEach(cb => cb.checked = false);
        }}
        
        // Download selected
        function downloadSelected() {{
            const downloadDir = document.getElementById('downloadDir').value;
            const courses = Array.from(selectedCourses);
            const tracks = Array.from(selectedTracks);
            
            if (courses.length === 0 && tracks.length === 0) {{
                alert('Please select at least one course or track to download');
                return;
            }}
            
            fetch('/api/download', {{
                method: 'POST',
                headers: {{'Content-Type': 'application/json'}},
                body: JSON.stringify({{
                    courses: courses,
                    tracks: tracks,
                    directory: downloadDir
                }})
            }})
            .then(response => response.json())
            .then(data => {{
                if (data.success) {{
                    updateLog();
                }} else {{
                    alert(data.message);
                }}
            }});
        }}
        
        // Download all courses
        function downloadAllCourses() {{
            fetch('/api/download_all_courses')
                .then(response => response.json())
                .then(data => {{
                    if (data.success) {{
                        updateLog();
                    }}
                }});
        }}
        
        // Download all tracks
        function downloadAllTracks() {{
            fetch('/api/download_all_tracks')
                .then(response => response.json())
                .then(data => {{
                    if (data.success) {{
                        updateLog();
                    }}
                }});
        }}
        
        // Auto-update
        setInterval(updateStatus, 2000);
        setInterval(updateLog, 3000);
        
        // Initial update
        updateStatus();
        updateLog();
    </script>
</body>
</html>'''

def main():
    """Main function to run the simple web server"""
    PORT = 4200
    
    with socketserver.TCPServer(("", PORT), DataCampHandler) as httpd:
        print("🌐 Starting DataCamp Downloader Simple Web GUI...")
        print("📱 Open your browser and go to: http://localhost:4200")
        print("🔧 Make sure the virtual environment is activated first!")
        print(f"🛑 Press Ctrl+C to stop the server")
        httpd.serve_forever()

if __name__ == "__main__":
    main()
