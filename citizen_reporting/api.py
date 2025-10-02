"""
Flask API for Citizen Reporting & Issue Tracking Platform
"""

from flask import Flask, request, jsonify, render_template
from dataclasses import asdict
from typing import Optional
from . import report_manager
from .models import IssueCategory, IssuePriority, IssueStatus

app = Flask(__name__)

# --- Report Endpoints ---

@app.route('/reports', methods=['GET'])
def list_reports_api():
    """
    List all reports with optional filters
    Query parameters:
    - status: Filter by status (submitted, acknowledged, in_progress, resolved, closed)
    - category: Filter by category (pothole, street_light, etc.)
    - priority: Filter by priority (low, medium, high, urgent)
    - department: Filter by assigned department ID
    """
    status_filter = request.args.get('status')
    category_filter = request.args.get('category')
    priority_filter = request.args.get('priority')
    department_filter = request.args.get('department')
    
    reports = report_manager.list_reports(
        status_filter=status_filter,
        category_filter=category_filter,
        priority_filter=priority_filter,
        department_filter=department_filter
    )
    
    reports_as_dicts = [asdict(r) for r in reports]
    return jsonify(reports_as_dicts), 200

@app.route('/reports', methods=['POST'])
def create_report_api():
    """
    Create a new citizen report
    Expected JSON payload:
    {
        "category": "pothole",
        "description": "Large pothole on Main Street",
        "location": {"lat": 40.7128, "lon": -74.0060},
        "address": "123 Main St" (optional),
        "reporter_name": "John Doe" (optional),
        "reporter_email": "john@example.com" (optional),
        "reporter_phone": "555-1234" (optional),
        "image_urls": ["url1", "url2"] (optional),
        "priority": "high" (optional, auto-assigned if not provided)
    }
    """
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON payload"}), 400
    
    # Validate required fields
    required_fields = ['category', 'description', 'location']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing required field: {field}"}), 400
    
    # Validate location format
    location = data['location']
    if not isinstance(location, dict) or 'lat' not in location or 'lon' not in location:
        return jsonify({"error": "Location must be a dict with 'lat' and 'lon' keys"}), 400
    
    try:
        report = report_manager.create_report(
            category=data['category'],
            description=data['description'],
            location=location,
            address=data.get('address'),
            reporter_name=data.get('reporter_name'),
            reporter_email=data.get('reporter_email'),
            reporter_phone=data.get('reporter_phone'),
            image_urls=data.get('image_urls', []),
            priority=data.get('priority')
        )
        return jsonify(asdict(report)), 201
    except Exception as e:
        app.logger.error(f"Error creating report: {e}")
        return jsonify({"error": "Failed to create report"}), 500

@app.route('/reports/<string:report_id>', methods=['GET'])
def get_report_api(report_id: str):
    """Get a specific report by ID"""
    report = report_manager.get_report(report_id)
    if report:
        return jsonify(asdict(report)), 200
    else:
        return jsonify({"error": f"Report with ID '{report_id}' not found"}), 404

@app.route('/reports/<string:report_id>/status', methods=['PUT'])
def update_report_status_api(report_id: str):
    """
    Update the status of a report
    Expected JSON payload:
    {
        "status": "acknowledged",
        "notes": "Team dispatched to location" (optional),
        "updated_by": "John Smith" (optional)
    }
    """
    data = request.get_json()
    if not data or 'status' not in data:
        return jsonify({"error": "Missing required field: 'status'"}), 400
    
    report = report_manager.update_report_status(
        report_id=report_id,
        new_status=data['status'],
        notes=data.get('notes'),
        updated_by=data.get('updated_by', 'System')
    )
    
    if report:
        return jsonify(asdict(report)), 200
    else:
        return jsonify({"error": f"Report with ID '{report_id}' not found or invalid status"}), 404

@app.route('/reports/<string:report_id>/upvote', methods=['POST'])
def upvote_report_api(report_id: str):
    """Upvote a report to increase its visibility and priority"""
    report = report_manager.upvote_report(report_id)
    if report:
        return jsonify({
            "report_id": report.report_id,
            "upvotes": report.upvotes,
            "priority": report.priority.value
        }), 200
    else:
        return jsonify({"error": f"Report with ID '{report_id}' not found"}), 404

@app.route('/reports/<string:report_id>/history', methods=['GET'])
def get_report_history_api(report_id: str):
    """Get the status update history for a report"""
    history = report_manager.get_status_history(report_id)
    if history:
        history_dicts = [asdict(update) for update in history]
        return jsonify(history_dicts), 200
    else:
        return jsonify({"error": f"No history found for report '{report_id}'"}), 404

# --- Analytics Endpoints ---

@app.route('/analytics', methods=['GET'])
def get_analytics_api():
    """Get analytics data for all reports"""
    analytics = report_manager.get_analytics()
    return jsonify(analytics), 200

# --- Department Endpoints ---

@app.route('/departments', methods=['GET'])
def list_departments_api():
    """List all city departments"""
    departments = report_manager.list_departments()
    dept_dicts = [asdict(dept) for dept in departments]
    return jsonify(dept_dicts), 200

# --- Category/Priority/Status Information ---

@app.route('/metadata', methods=['GET'])
def get_metadata_api():
    """Get available categories, priorities, and statuses"""
    metadata = {
        "categories": [cat.value for cat in IssueCategory],
        "priorities": [pri.value for pri in IssuePriority],
        "statuses": [stat.value for stat in IssueStatus]
    }
    return jsonify(metadata), 200

# --- Dashboard ---

@app.route('/citizen-dashboard')
def citizen_dashboard():
    """Serve the citizen reporting dashboard"""
    return render_template('citizen_dashboard.html')

# --- Health Check ---

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "Citizen Reporting API"}), 200

if __name__ == '__main__':
    # Add some sample data for testing
    print("Initializing Citizen Reporting API with sample data...")
    
    # Create sample reports
    sample_reports = [
        {
            "category": "pothole",
            "description": "Large pothole causing traffic hazard on Main Street near the library",
            "location": {"lat": 40.7128, "lon": -74.0060},
            "address": "123 Main Street",
            "reporter_name": "Jane Citizen",
            "reporter_email": "jane@example.com"
        },
        {
            "category": "street_light",
            "description": "Street light out on Oak Avenue, very dark at night",
            "location": {"lat": 40.7135, "lon": -74.0055},
            "address": "456 Oak Avenue",
            "reporter_name": "Bob Reporter"
        },
        {
            "category": "water_leak",
            "description": "Water leak creating large puddle on sidewalk",
            "location": {"lat": 40.7140, "lon": -74.0050},
            "address": "789 Elm Street",
            "priority": "high"
        }
    ]
    
    for report_data in sample_reports:
        try:
            report = report_manager.create_report(**report_data)
            print(f"Created sample report: {report.report_id} - {report.description[:30]}...")
        except Exception as e:
            print(f"Error creating sample report: {e}")
    
    print("Starting Citizen Reporting API server...")
    app.run(debug=True, port=5001, host='0.0.0.0')