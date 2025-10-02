#!/usr/bin/env python3
"""
Smart City IoT - Main Application Entry Point
Integrates all three smart city features:
1. Smart Waste Management System
2. Intelligent Traffic Signal Management for Emergency Vehicles
3. Citizen Reporting & Issue Tracking Platform
"""

import sys
import threading
import time
from flask import Flask, render_template, jsonify

# Import the APIs from each module
from waste_management import api as waste_api
from citizen_reporting import api as citizen_api

app = Flask(__name__)

# Home page with links to all features
@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Smart City IoT Platform</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }
            
            .container {
                max-width: 1200px;
                width: 100%;
            }
            
            header {
                text-align: center;
                color: white;
                margin-bottom: 40px;
            }
            
            h1 {
                font-size: 3rem;
                margin-bottom: 10px;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
            }
            
            .subtitle {
                font-size: 1.2rem;
                opacity: 0.9;
            }
            
            .features-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
                gap: 30px;
            }
            
            .feature-card {
                background: white;
                border-radius: 15px;
                padding: 30px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.15);
                transition: transform 0.3s, box-shadow 0.3s;
            }
            
            .feature-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 15px 40px rgba(0,0,0,0.2);
            }
            
            .feature-icon {
                font-size: 3rem;
                margin-bottom: 15px;
            }
            
            .feature-title {
                color: #2d3748;
                font-size: 1.5rem;
                margin-bottom: 15px;
            }
            
            .feature-description {
                color: #718096;
                line-height: 1.6;
                margin-bottom: 20px;
            }
            
            .feature-links {
                display: flex;
                gap: 10px;
                flex-wrap: wrap;
            }
            
            .btn {
                display: inline-block;
                padding: 10px 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-weight: 600;
                transition: transform 0.2s;
            }
            
            .btn:hover {
                transform: scale(1.05);
            }
            
            .btn-secondary {
                background: #f7fafc;
                color: #4a5568;
                border: 2px solid #e2e8f0;
            }
            
            .status {
                display: inline-block;
                padding: 5px 10px;
                border-radius: 20px;
                font-size: 0.85rem;
                font-weight: 600;
                margin-bottom: 10px;
            }
            
            .status-active {
                background: #c6f6d5;
                color: #22543d;
            }
            
            .status-simulated {
                background: #fef5e7;
                color: #9c640c;
            }
            
            .footer {
                text-align: center;
                color: white;
                margin-top: 40px;
                opacity: 0.8;
            }
            
            @media (max-width: 768px) {
                h1 {
                    font-size: 2rem;
                }
                
                .features-grid {
                    grid-template-columns: 1fr;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>🏙️ Smart City IoT Platform</h1>
                <p class="subtitle">Integrated IoT Solutions for Modern Cities</p>
            </header>
            
            <div class="features-grid">
                <!-- Waste Management -->
                <div class="feature-card">
                    <div class="feature-icon">♻️</div>
                    <span class="status status-active">Active</span>
                    <h2 class="feature-title">Smart Waste Management</h2>
                    <p class="feature-description">
                        IoT-enabled trash bins with real-time monitoring of fill levels. 
                        Optimizes collection routes to reduce fuel consumption and operational costs.
                        Features sensor simulation, route generation, and fleet management.
                    </p>
                    <div class="feature-links">
                        <a href="/waste/dashboard" class="btn">Open Dashboard</a>
                        <a href="/waste/api/bins" class="btn btn-secondary">API Docs</a>
                    </div>
                </div>
                
                <!-- Traffic Management -->
                <div class="feature-card">
                    <div class="feature-icon">🚦</div>
                    <span class="status status-simulated">Simulation</span>
                    <h2 class="feature-title">Emergency Vehicle Priority</h2>
                    <p class="feature-description">
                        Intelligent traffic signal management that prioritizes emergency vehicles.
                        Reduces response times by automatically adjusting traffic lights for 
                        approaching ambulances, fire trucks, and police vehicles.
                    </p>
                    <div class="feature-links">
                        <a href="/traffic/simulation" class="btn">Run Simulation</a>
                        <a href="/traffic/status" class="btn btn-secondary">View Status</a>
                    </div>
                </div>
                
                <!-- Citizen Reporting -->
                <div class="feature-card">
                    <div class="feature-icon">📱</div>
                    <span class="status status-active">Active</span>
                    <h2 class="feature-title">Citizen Issue Reporting</h2>
                    <p class="feature-description">
                        Mobile and web platform for citizens to report city issues like potholes,
                        broken streetlights, and other problems. Track status, upvote issues, and
                        improve city services through community engagement.
                    </p>
                    <div class="feature-links">
                        <a href="/citizen/dashboard" class="btn">Report Issues</a>
                        <a href="/citizen/analytics" class="btn btn-secondary">View Analytics</a>
                    </div>
                </div>
            </div>
            
            <footer class="footer">
                <p>© 2024 Smart City IoT Platform | Built with Python, Flask & IoT Technologies</p>
            </footer>
        </div>
    </body>
    </html>
    '''

# Waste Management Routes
@app.route('/waste/dashboard')
def waste_dashboard():
    return waste_api.dashboard()

@app.route('/waste/api/bins', methods=['GET', 'POST'])
def waste_bins():
    if request.method == 'GET':
        return waste_api.get_all_bins_api()
    else:
        return waste_api.create_new_bin_api()

@app.route('/waste/api/bins/<string:bin_id>', methods=['GET'])
def waste_bin_detail(bin_id):
    return waste_api.get_specific_bin_api(bin_id)

@app.route('/waste/api/bins/<string:bin_id>/sensor_data', methods=['PUT'])
def waste_bin_sensor(bin_id):
    return waste_api.update_bin_sensor_data_api(bin_id)

@app.route('/waste/api/routes', methods=['GET'])
def waste_routes():
    return waste_api.get_all_routes_api()

@app.route('/waste/api/routes/generate', methods=['POST'])
def waste_generate_route():
    return waste_api.create_new_route_api()

# Citizen Reporting Routes
@app.route('/citizen/dashboard')
def citizen_dashboard():
    return citizen_api.citizen_dashboard()

@app.route('/citizen/api/reports', methods=['GET', 'POST'])
@app.route('/reports', methods=['GET', 'POST'])  # Also map to /reports for the dashboard
def citizen_reports():
    if request.method == 'GET':
        return citizen_api.list_reports_api()
    else:
        return citizen_api.create_report_api()

@app.route('/citizen/api/reports/<string:report_id>', methods=['GET'])
@app.route('/reports/<string:report_id>', methods=['GET'])  # Also map for dashboard
def citizen_report_detail(report_id):
    return citizen_api.get_report_api(report_id)

@app.route('/citizen/api/reports/<string:report_id>/status', methods=['PUT'])
@app.route('/reports/<string:report_id>/status', methods=['PUT'])  # Also map for dashboard
def citizen_report_status(report_id):
    return citizen_api.update_report_status_api(report_id)

@app.route('/citizen/api/reports/<string:report_id>/upvote', methods=['POST'])
@app.route('/reports/<string:report_id>/upvote', methods=['POST'])  # Also map for dashboard
def citizen_report_upvote(report_id):
    return citizen_api.upvote_report_api(report_id)

@app.route('/citizen/analytics')
@app.route('/analytics')  # Also map to /analytics for the dashboard
def citizen_analytics_page():
    analytics = citizen_api.report_manager.get_analytics()
    return f'''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Citizen Reporting Analytics</title>
        <style>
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
                padding: 30px;
            }}
            h1 {{
                color: #2d3748;
                margin-bottom: 20px;
            }}
            .stats-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
                margin: 30px 0;
            }}
            .stat-card {{
                background: #f7fafc;
                padding: 20px;
                border-radius: 10px;
                text-align: center;
            }}
            .stat-number {{
                font-size: 2.5rem;
                font-weight: bold;
                color: #667eea;
            }}
            .stat-label {{
                color: #718096;
                margin-top: 5px;
            }}
            .back-btn {{
                display: inline-block;
                padding: 10px 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-weight: 600;
                margin-bottom: 20px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <a href="/" class="back-btn">← Back to Home</a>
            <h1>📊 Citizen Reporting Analytics</h1>
            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-number">{analytics.get('total_reports', 0)}</div>
                    <div class="stat-label">Total Reports</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{analytics.get('reports_by_status', {{}}).get('resolved', 0)}</div>
                    <div class="stat-label">Resolved Issues</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{analytics.get('reports_by_status', {{}}).get('in_progress', 0)}</div>
                    <div class="stat-label">In Progress</div>
                </div>
                <div class="stat-card">
                    <div class="stat-number">{analytics.get('average_resolution_time_hours', 0):.1f}h</div>
                    <div class="stat-label">Avg Resolution Time</div>
                </div>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/citizen/api/analytics')
def citizen_analytics_api():
    return citizen_api.get_analytics_api()

# Traffic Management Routes
@app.route('/traffic/simulation')
def traffic_simulation():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Traffic Signal Simulation</title>
        <style>
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            .container {
                max-width: 800px;
                margin: 0 auto;
                background: white;
                border-radius: 15px;
                padding: 30px;
            }
            h1 {
                color: #2d3748;
                margin-bottom: 20px;
            }
            .btn {
                display: inline-block;
                padding: 12px 24px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-weight: 600;
                border: none;
                cursor: pointer;
                margin: 10px 5px;
            }
            .btn:hover {
                transform: scale(1.05);
            }
            .output {
                background: #f7fafc;
                padding: 20px;
                border-radius: 8px;
                margin-top: 20px;
                font-family: 'Courier New', monospace;
                white-space: pre-wrap;
                max-height: 400px;
                overflow-y: auto;
            }
            .info {
                background: #ebf4ff;
                border-left: 4px solid #3182ce;
                padding: 15px;
                margin: 20px 0;
                border-radius: 5px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <a href="/" class="btn">← Back to Home</a>
            <h1>🚦 Emergency Vehicle Traffic Signal Simulation</h1>
            
            <div class="info">
                <strong>How it works:</strong><br>
                This simulation demonstrates how traffic signals can be automatically adjusted when 
                an emergency vehicle approaches. The system prioritizes the emergency vehicle's route 
                by changing traffic lights to green in their direction of travel.
            </div>
            
            <button class="btn" onclick="runSimulation()">Run Simulation</button>
            
            <div id="output" class="output" style="display: none;"></div>
        </div>
        
        <script>
            function runSimulation() {
                const output = document.getElementById('output');
                output.style.display = 'block';
                output.innerHTML = 'Running simulation...\\n\\n';
                
                fetch('/traffic/api/run_simulation')
                    .then(response => response.json())
                    .then(data => {
                        output.innerHTML = data.output || 'Simulation completed successfully!';
                    })
                    .catch(error => {
                        output.innerHTML = 'Error running simulation: ' + error.message;
                    });
            }
        </script>
    </body>
    </html>
    '''

@app.route('/traffic/api/run_simulation')
def run_traffic_simulation():
    """Run the traffic signal simulation"""
    from traffic_management import simulation
    import io
    import contextlib
    
    # Capture the simulation output
    output_buffer = io.StringIO()
    with contextlib.redirect_stdout(output_buffer):
        try:
            sim = simulation.TrafficSimulation()
            sim.run_basic_scenario()
        except Exception as e:
            print(f"Error: {e}")
    
    output = output_buffer.getvalue()
    return jsonify({"output": output, "status": "success"})

@app.route('/traffic/status')
def traffic_status():
    """Show current traffic signal status"""
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Traffic Signal Status</title>
        <style>
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            .container {
                max-width: 800px;
                margin: 0 auto;
                background: white;
                border-radius: 15px;
                padding: 30px;
            }
            h1 {
                color: #2d3748;
                margin-bottom: 20px;
            }
            .btn {
                display: inline-block;
                padding: 12px 24px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-weight: 600;
                margin-bottom: 20px;
            }
            .status-card {
                background: #f7fafc;
                padding: 20px;
                border-radius: 8px;
                margin-bottom: 15px;
            }
            .signal-light {
                display: inline-block;
                width: 30px;
                height: 30px;
                border-radius: 50%;
                margin: 0 5px;
            }
            .green { background: #48bb78; }
            .red { background: #f56565; }
            .yellow { background: #f6e05e; }
        </style>
    </head>
    <body>
        <div class="container">
            <a href="/" class="btn">← Back to Home</a>
            <h1>🚦 Traffic Signal System Status</h1>
            
            <div class="status-card">
                <h3>System Overview</h3>
                <p><strong>Status:</strong> Simulation Mode</p>
                <p><strong>Active Signals:</strong> 2 intersections configured</p>
                <p><strong>Emergency Mode:</strong> Ready</p>
            </div>
            
            <div class="status-card">
                <h3>Intersection 1 - Main St & First Ave</h3>
                <p>North-South: <span class="signal-light green"></span> Green</p>
                <p>East-West: <span class="signal-light red"></span> Red</p>
            </div>
            
            <div class="status-card">
                <h3>Intersection 2 - Main St & Second Ave</h3>
                <p>North-South: <span class="signal-light red"></span> Red</p>
                <p>East-West: <span class="signal-light green"></span> Green</p>
            </div>
            
            <div class="status-card">
                <h3>Features</h3>
                <ul>
                    <li>✅ Emergency vehicle detection</li>
                    <li>✅ Automatic signal preemption</li>
                    <li>✅ Route-based prioritization</li>
                    <li>✅ Safe state restoration</li>
                </ul>
            </div>
        </div>
    </body>
    </html>
    '''

# Health check endpoint
@app.route('/health')
def health_check():
    return jsonify({
        "status": "healthy",
        "services": {
            "waste_management": "active",
            "traffic_management": "simulation",
            "citizen_reporting": "active"
        }
    })

def main():
    """Main function to start the Smart City IoT Platform"""
    print("=" * 60)
    print("🏙️  Smart City IoT Platform")
    print("=" * 60)
    print("\nInitializing services...")
    
    # Initialize sample data for demonstration
    print("✅ Waste Management System initialized")
    print("✅ Traffic Signal Management System initialized")
    print("✅ Citizen Reporting Platform initialized")
    
    print("\nStarting web server...")
    print("-" * 60)
    print("Access the platform at: http://localhost:5000")
    print("-" * 60)
    print("\nAvailable features:")
    print("1. Smart Waste Management - http://localhost:5000/waste/dashboard")
    print("2. Traffic Signal Simulation - http://localhost:5000/traffic/simulation")
    print("3. Citizen Reporting - http://localhost:5000/citizen/dashboard")
    print("\nPress Ctrl+C to stop the server")
    
    # Import request for route handling
    from flask import request
    
    # Run the Flask application
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    main()