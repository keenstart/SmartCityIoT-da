"""
Manager for citizen reports - handles CRUD operations and business logic
"""

import uuid
from typing import List, Optional, Dict
from datetime import datetime, timezone
from .models import CitizenReport, IssueCategory, IssuePriority, IssueStatus, Department, StatusUpdate

# In-memory storage for demonstration purposes
# In production, this would be replaced with a database
_reports: Dict[str, CitizenReport] = {}
_departments: Dict[str, Department] = {}
_status_updates: Dict[str, List[StatusUpdate]] = {}

def initialize_departments():
    """Initialize default city departments"""
    default_departments = [
        Department(
            department_id="dept_roads",
            name="Roads and Transportation",
            email="roads@smartcity.gov",
            phone="555-0101",
            categories_handled=[IssueCategory.POTHOLE, IssueCategory.SIDEWALK_DAMAGE, IssueCategory.TRAFFIC_SIGNAL]
        ),
        Department(
            department_id="dept_utilities",
            name="Utilities Department",
            email="utilities@smartcity.gov",
            phone="555-0102",
            categories_handled=[IssueCategory.STREET_LIGHT, IssueCategory.WATER_LEAK]
        ),
        Department(
            department_id="dept_sanitation",
            name="Sanitation Department",
            email="sanitation@smartcity.gov",
            phone="555-0103",
            categories_handled=[IssueCategory.GARBAGE, IssueCategory.GRAFFITI]
        ),
        Department(
            department_id="dept_parks",
            name="Parks and Recreation",
            email="parks@smartcity.gov",
            phone="555-0104",
            categories_handled=[IssueCategory.TREE_HAZARD]
        ),
        Department(
            department_id="dept_general",
            name="General Services",
            email="general@smartcity.gov",
            phone="555-0105",
            categories_handled=[IssueCategory.NOISE_COMPLAINT, IssueCategory.OTHER]
        )
    ]
    
    for dept in default_departments:
        _departments[dept.department_id] = dept

def create_report(
    category: str,
    description: str,
    location: Dict[str, float],
    address: Optional[str] = None,
    reporter_name: Optional[str] = None,
    reporter_email: Optional[str] = None,
    reporter_phone: Optional[str] = None,
    image_urls: Optional[List[str]] = None,
    priority: Optional[str] = None
) -> CitizenReport:
    """
    Create a new citizen report
    """
    # Generate unique ID
    report_id = f"RPT_{uuid.uuid4().hex[:8].upper()}"
    
    # Validate and convert category
    try:
        issue_category = IssueCategory(category)
    except ValueError:
        issue_category = IssueCategory.OTHER
    
    # Determine priority if not provided
    if priority:
        try:
            issue_priority = IssuePriority(priority)
        except ValueError:
            issue_priority = IssuePriority.MEDIUM
    else:
        # Auto-assign priority based on category
        if issue_category in [IssueCategory.WATER_LEAK, IssueCategory.TRAFFIC_SIGNAL]:
            issue_priority = IssuePriority.HIGH
        elif issue_category in [IssueCategory.POTHOLE, IssueCategory.STREET_LIGHT]:
            issue_priority = IssuePriority.MEDIUM
        else:
            issue_priority = IssuePriority.LOW
    
    # Create the report
    report = CitizenReport(
        report_id=report_id,
        category=issue_category,
        description=description,
        location=location,
        address=address,
        reporter_name=reporter_name,
        reporter_email=reporter_email,
        reporter_phone=reporter_phone,
        image_urls=image_urls or [],
        priority=issue_priority,
        status=IssueStatus.SUBMITTED
    )
    
    # Assign to appropriate department
    assigned_dept = _assign_to_department(issue_category)
    if assigned_dept:
        report.assigned_department = assigned_dept.department_id
        assigned_dept.active_issues += 1
    
    # Store the report
    _reports[report_id] = report
    
    # Create initial status update
    _add_status_update(report_id, IssueStatus.SUBMITTED, "Report submitted by citizen")
    
    return report

def _assign_to_department(category: IssueCategory) -> Optional[Department]:
    """Assign a report to the appropriate department based on category"""
    for dept in _departments.values():
        if category in dept.categories_handled:
            return dept
    return _departments.get("dept_general")  # Default to general services

def _add_status_update(report_id: str, status: IssueStatus, notes: str, updated_by: str = "System"):
    """Add a status update to the history"""
    update = StatusUpdate(
        update_id=f"UPD_{uuid.uuid4().hex[:8].upper()}",
        report_id=report_id,
        status=status,
        notes=notes,
        updated_by=updated_by
    )
    
    if report_id not in _status_updates:
        _status_updates[report_id] = []
    _status_updates[report_id].append(update)

def get_report(report_id: str) -> Optional[CitizenReport]:
    """Get a specific report by ID"""
    return _reports.get(report_id)

def list_reports(
    status_filter: Optional[str] = None,
    category_filter: Optional[str] = None,
    priority_filter: Optional[str] = None,
    department_filter: Optional[str] = None
) -> List[CitizenReport]:
    """
    List reports with optional filters
    """
    reports = list(_reports.values())
    
    if status_filter:
        try:
            filter_status = IssueStatus(status_filter)
            reports = [r for r in reports if r.status == filter_status]
        except ValueError:
            pass
    
    if category_filter:
        try:
            filter_category = IssueCategory(category_filter)
            reports = [r for r in reports if r.category == filter_category]
        except ValueError:
            pass
    
    if priority_filter:
        try:
            filter_priority = IssuePriority(priority_filter)
            reports = [r for r in reports if r.priority == filter_priority]
        except ValueError:
            pass
    
    if department_filter:
        reports = [r for r in reports if r.assigned_department == department_filter]
    
    # Sort by priority (urgent first) and then by creation date (newest first)
    priority_order = {IssuePriority.URGENT: 0, IssuePriority.HIGH: 1, 
                     IssuePriority.MEDIUM: 2, IssuePriority.LOW: 3}
    reports.sort(key=lambda r: (priority_order[r.priority], r.created_at), reverse=True)
    
    return reports

def update_report_status(
    report_id: str,
    new_status: str,
    notes: Optional[str] = None,
    updated_by: str = "System"
) -> Optional[CitizenReport]:
    """Update the status of a report"""
    report = _reports.get(report_id)
    if not report:
        return None
    
    try:
        status = IssueStatus(new_status)
    except ValueError:
        return None
    
    old_status = report.status
    report.update_status(status)
    
    # Update department statistics
    if status == IssueStatus.RESOLVED and old_status != IssueStatus.RESOLVED:
        dept = _departments.get(report.assigned_department)
        if dept:
            dept.active_issues = max(0, dept.active_issues - 1)
            dept.resolved_issues += 1
    
    # Add status update to history
    update_notes = notes or f"Status changed from {old_status} to {status}"
    _add_status_update(report_id, status, update_notes, updated_by)
    
    return report

def upvote_report(report_id: str) -> Optional[CitizenReport]:
    """Upvote a report to increase its visibility"""
    report = _reports.get(report_id)
    if report:
        report.upvotes += 1
        report.updated_at = datetime.now(timezone.utc).isoformat()
        
        # Increase priority if upvotes reach certain thresholds
        if report.upvotes >= 50 and report.priority != IssuePriority.URGENT:
            report.priority = IssuePriority.URGENT
        elif report.upvotes >= 20 and report.priority == IssuePriority.LOW:
            report.priority = IssuePriority.MEDIUM
        elif report.upvotes >= 10 and report.priority == IssuePriority.LOW:
            report.priority = IssuePriority.MEDIUM
            
        return report
    return None

def get_status_history(report_id: str) -> List[StatusUpdate]:
    """Get the status update history for a report"""
    return _status_updates.get(report_id, [])

def get_analytics() -> Dict:
    """Get analytics data for all reports"""
    from datetime import timedelta
    
    analytics = {
        "total_reports": len(_reports),
        "reports_by_category": {},
        "reports_by_status": {},
        "reports_by_priority": {},
        "average_resolution_time_hours": 0.0,
        "most_upvoted_reports": [],
        "department_performance": {}
    }
    
    # Count by category
    for category in IssueCategory:
        count = len([r for r in _reports.values() if r.category == category])
        if count > 0:
            analytics["reports_by_category"][category.value] = count
    
    # Count by status
    for status in IssueStatus:
        count = len([r for r in _reports.values() if r.status == status])
        if count > 0:
            analytics["reports_by_status"][status.value] = count
    
    # Count by priority
    for priority in IssuePriority:
        count = len([r for r in _reports.values() if r.priority == priority])
        if count > 0:
            analytics["reports_by_priority"][priority.value] = count
    
    # Calculate average resolution time
    resolved_reports = [r for r in _reports.values() if r.status == IssueStatus.RESOLVED and r.resolved_at]
    if resolved_reports:
        total_hours = 0
        for report in resolved_reports:
            created = datetime.fromisoformat(report.created_at.replace('Z', '+00:00'))
            resolved = datetime.fromisoformat(report.resolved_at.replace('Z', '+00:00'))
            delta = resolved - created
            total_hours += delta.total_seconds() / 3600
        analytics["average_resolution_time_hours"] = round(total_hours / len(resolved_reports), 2)
    
    # Most upvoted reports
    sorted_reports = sorted(_reports.values(), key=lambda r: r.upvotes, reverse=True)[:5]
    analytics["most_upvoted_reports"] = [
        {"report_id": r.report_id, "description": r.description[:50], "upvotes": r.upvotes}
        for r in sorted_reports if r.upvotes > 0
    ]
    
    # Department performance
    for dept in _departments.values():
        analytics["department_performance"][dept.name] = {
            "active_issues": dept.active_issues,
            "resolved_issues": dept.resolved_issues,
            "resolution_rate": round(dept.resolved_issues / (dept.active_issues + dept.resolved_issues) * 100, 1) 
                if (dept.active_issues + dept.resolved_issues) > 0 else 0
        }
    
    return analytics

def list_departments() -> List[Department]:
    """List all departments"""
    return list(_departments.values())

# Initialize departments on module load
initialize_departments()