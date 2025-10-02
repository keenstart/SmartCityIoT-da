#!/bin/bash
# Smart City IoT Platform - Startup Script

echo "========================================="
echo "🏙️  Smart City IoT Platform"
echo "========================================="
echo ""
echo "Starting the integrated platform..."
echo ""
echo "Access the application at:"
echo "  Main Dashboard: http://localhost:5000"
echo "  Waste Management: http://localhost:5000/waste/dashboard"
echo "  Traffic Simulation: http://localhost:5000/traffic/simulation"
echo "  Citizen Reporting: http://localhost:5000/citizen/dashboard"
echo ""
echo "Press Ctrl+C to stop the server"
echo "-----------------------------------------"
echo ""

python3 main.py