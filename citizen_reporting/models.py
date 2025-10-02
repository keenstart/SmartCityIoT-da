"""
Data models for the Citizen Reporting & Issue Tracking Platform
"""

import datetime
from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum

class IssueCategory(str, Enum):
    """Categories for different types of city issues"""
    POTHOLE = "pothole"
    STREET_LIGHT = "street_light"
    GRAFFITI = "graffiti"
    GARBAGE = "garbage"
    WATER_LEAK = "water_leak"
    TREE_HAZARD = "tree_hazard"
    SIDEWALK_DAMAGE = "sidewalk_damage"
    TRAFFIC_SIGNAL = "traffic_signal"
    NOISE_COMPLAINT = "noise_complaint"
    OTHER = "other"

class IssuePriority(str, Enum):
    """Priority levels for issues"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class IssueStatus(str, Enum):
    """Status of reported issues"""
    SUBMITTED = "submitted"
    ACKNOWLEDGED = "acknowledged"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"
    CANCELLED = "cancelled"

@dataclass
class CitizenReport:
    """Represents a citizen-submitted issue report"""
    report_id: str
    category: IssueCategory
    description: str
    location: dict[str, float]  # {"lat": float, "lon": float}
    address: Optional[str] = None
    reporter_name: Optional[str] = None
    reporter_email: Optional[str] = None
    reporter_phone: Optional[str] = None
    image_urls: List[str] = field(default_factory=list)
    priority: IssuePriority = IssuePriority.MEDIUM
    status: IssueStatus = IssueStatus.SUBMITTED
    created_at: str = field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat())
    updated_at: str = field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat())
    assigned_department: Optional[str] = None
    assigned_to: Optional[str] = None
    resolution_notes: Optional[str] = None
    resolved_at: Optional[str] = None
    upvotes: int = 0
    
    def update_status(self, new_status: IssueStatus):
        """Update the status of the report"""
        self.status = new_status
        self.updated_at = datetime.datetime.now(datetime.timezone.utc).isoformat()
        if new_status == IssueStatus.RESOLVED:
            self.resolved_at = self.updated_at

@dataclass
class Department:
    """Represents a city department that handles issues"""
    department_id: str
    name: str
    email: str
    phone: str
    categories_handled: List[IssueCategory] = field(default_factory=list)
    active_issues: int = 0
    resolved_issues: int = 0
    
@dataclass
class StatusUpdate:
    """Represents a status update on an issue"""
    update_id: str
    report_id: str
    timestamp: str = field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc).isoformat())
    status: IssueStatus = IssueStatus.SUBMITTED
    notes: Optional[str] = None
    updated_by: Optional[str] = None
    
@dataclass
class Analytics:
    """Analytics data for issue tracking"""
    total_reports: int = 0
    reports_by_category: dict[str, int] = field(default_factory=dict)
    reports_by_status: dict[str, int] = field(default_factory=dict)
    reports_by_priority: dict[str, int] = field(default_factory=dict)
    average_resolution_time_hours: float = 0.0
    most_reported_locations: List[dict] = field(default_factory=list)
    department_performance: dict[str, dict] = field(default_factory=dict)