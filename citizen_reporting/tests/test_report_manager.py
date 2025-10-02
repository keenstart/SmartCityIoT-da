"""
Unit tests for the citizen report manager module
"""

import unittest
from datetime import datetime, timezone
from citizen_reporting import report_manager
from citizen_reporting.models import IssueCategory, IssuePriority, IssueStatus

class TestReportManager(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures"""
        # Clear any existing data
        report_manager._reports.clear()
        report_manager._status_updates.clear()
        # Reinitialize departments
        report_manager._departments.clear()
        report_manager.initialize_departments()
        
    def test_create_report_basic(self):
        """Test creating a basic report"""
        report = report_manager.create_report(
            category="pothole",
            description="Large pothole on Main Street",
            location={"lat": 40.7128, "lon": -74.0060},
            address="123 Main Street"
        )
        
        self.assertIsNotNone(report)
        self.assertTrue(report.report_id.startswith("RPT_"))
        self.assertEqual(report.category, IssueCategory.POTHOLE)
        self.assertEqual(report.description, "Large pothole on Main Street")
        self.assertEqual(report.location["lat"], 40.7128)
        self.assertEqual(report.status, IssueStatus.SUBMITTED)
        
    def test_create_report_with_priority(self):
        """Test creating a report with explicit priority"""
        report = report_manager.create_report(
            category="water_leak",
            description="Major water leak",
            location={"lat": 40.7128, "lon": -74.0060},
            priority="urgent"
        )
        
        self.assertEqual(report.priority, IssuePriority.URGENT)
        
    def test_auto_priority_assignment(self):
        """Test automatic priority assignment based on category"""
        # Water leak should get HIGH priority
        report1 = report_manager.create_report(
            category="water_leak",
            description="Water leak",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        self.assertEqual(report1.priority, IssuePriority.HIGH)
        
        # Graffiti should get LOW priority
        report2 = report_manager.create_report(
            category="graffiti",
            description="Graffiti on wall",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        self.assertEqual(report2.priority, IssuePriority.LOW)
        
    def test_department_assignment(self):
        """Test automatic department assignment"""
        report = report_manager.create_report(
            category="pothole",
            description="Pothole",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        self.assertEqual(report.assigned_department, "dept_roads")
        
        # Check department statistics updated
        dept = report_manager._departments["dept_roads"]
        self.assertEqual(dept.active_issues, 1)
        
    def test_update_report_status(self):
        """Test updating report status"""
        report = report_manager.create_report(
            category="pothole",
            description="Pothole",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        updated_report = report_manager.update_report_status(
            report.report_id,
            "in_progress",
            notes="Team dispatched"
        )
        
        self.assertEqual(updated_report.status, IssueStatus.IN_PROGRESS)
        
        # Check status history
        history = report_manager.get_status_history(report.report_id)
        self.assertEqual(len(history), 2)  # Initial + update
        self.assertEqual(history[-1].notes, "Team dispatched")
        
    def test_resolve_report(self):
        """Test resolving a report"""
        report = report_manager.create_report(
            category="pothole",
            description="Pothole",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        updated_report = report_manager.update_report_status(
            report.report_id,
            "resolved",
            notes="Pothole filled"
        )
        
        self.assertEqual(updated_report.status, IssueStatus.RESOLVED)
        self.assertIsNotNone(updated_report.resolved_at)
        
        # Check department statistics
        dept = report_manager._departments["dept_roads"]
        self.assertEqual(dept.active_issues, 0)
        self.assertEqual(dept.resolved_issues, 1)
        
    def test_upvote_report(self):
        """Test upvoting a report"""
        report = report_manager.create_report(
            category="pothole",
            description="Pothole",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        # Upvote multiple times
        for i in range(5):
            updated_report = report_manager.upvote_report(report.report_id)
            self.assertEqual(updated_report.upvotes, i + 1)
        
    def test_upvote_priority_escalation(self):
        """Test that upvotes can escalate priority"""
        report = report_manager.create_report(
            category="graffiti",  # Low priority by default
            description="Graffiti",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        self.assertEqual(report.priority, IssuePriority.LOW)
        
        # Upvote 10 times - should escalate to MEDIUM
        for _ in range(10):
            report = report_manager.upvote_report(report.report_id)
        
        self.assertEqual(report.priority, IssuePriority.MEDIUM)
        
        # Upvote to 50 - should escalate to URGENT
        for _ in range(40):
            report = report_manager.upvote_report(report.report_id)
        
        self.assertEqual(report.priority, IssuePriority.URGENT)
        
    def test_list_reports_with_filters(self):
        """Test listing reports with various filters"""
        # Create multiple reports
        report_manager.create_report(
            category="pothole",
            description="Pothole 1",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        report2 = report_manager.create_report(
            category="water_leak",
            description="Water leak",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        report_manager.create_report(
            category="pothole",
            description="Pothole 2",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        # Update one report status
        report_manager.update_report_status(report2.report_id, "in_progress")
        
        # Test category filter
        pothole_reports = report_manager.list_reports(category_filter="pothole")
        self.assertEqual(len(pothole_reports), 2)
        
        # Test status filter
        in_progress_reports = report_manager.list_reports(status_filter="in_progress")
        self.assertEqual(len(in_progress_reports), 1)
        
        # Test priority filter
        high_priority_reports = report_manager.list_reports(priority_filter="high")
        self.assertEqual(len(high_priority_reports), 1)  # Water leak is high priority
        
    def test_get_analytics(self):
        """Test analytics generation"""
        # Create various reports
        report1 = report_manager.create_report(
            category="pothole",
            description="Pothole",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        report2 = report_manager.create_report(
            category="water_leak",
            description="Water leak",
            location={"lat": 40.7128, "lon": -74.0060}
        )
        
        # Resolve one report
        report_manager.update_report_status(report1.report_id, "resolved")
        
        # Upvote a report
        for _ in range(5):
            report_manager.upvote_report(report2.report_id)
        
        analytics = report_manager.get_analytics()
        
        self.assertEqual(analytics["total_reports"], 2)
        self.assertEqual(analytics["reports_by_category"]["pothole"], 1)
        self.assertEqual(analytics["reports_by_category"]["water_leak"], 1)
        self.assertEqual(analytics["reports_by_status"]["resolved"], 1)
        self.assertEqual(analytics["reports_by_status"]["submitted"], 1)
        self.assertGreater(len(analytics["most_upvoted_reports"]), 0)
        
    def test_invalid_report_id(self):
        """Test operations with invalid report ID"""
        result = report_manager.get_report("INVALID_ID")
        self.assertIsNone(result)
        
        result = report_manager.update_report_status("INVALID_ID", "resolved")
        self.assertIsNone(result)
        
        result = report_manager.upvote_report("INVALID_ID")
        self.assertIsNone(result)
        
    def test_list_departments(self):
        """Test listing departments"""
        departments = report_manager.list_departments()
        
        self.assertEqual(len(departments), 5)
        
        # Check one department
        roads_dept = next((d for d in departments if d.department_id == "dept_roads"), None)
        self.assertIsNotNone(roads_dept)
        self.assertEqual(roads_dept.name, "Roads and Transportation")
        self.assertIn(IssueCategory.POTHOLE, roads_dept.categories_handled)

if __name__ == '__main__':
    unittest.main()