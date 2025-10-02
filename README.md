# 🏙️ Smart City IoT Platform

A comprehensive IoT solution for smart cities featuring three integrated systems for waste management, emergency vehicle prioritization, and citizen engagement.

## 🌟 Features

### 1. ♻️ Smart Waste Management System
- **IoT-enabled trash bins** with real-time fill level monitoring
- **Automated route optimization** for waste collection vehicles
- **Sensor simulation** for testing and demonstration
- **Fleet management** and tracking
- **RESTful API** for integration with other systems
- **Web dashboard** for monitoring and control

### 2. 🚦 Intelligent Traffic Signal Management
- **Emergency vehicle priority system** for reduced response times
- **Automatic signal preemption** when emergency vehicles approach
- **Route-based prioritization** for optimized paths
- **Safe state restoration** after emergency vehicles pass
- **Simulation mode** for testing and demonstration

### 3. 📱 Citizen Reporting & Issue Tracking Platform
- **Multi-category issue reporting** (potholes, streetlights, water leaks, etc.)
- **Real-time status tracking** for reported issues
- **Community upvoting** to prioritize urgent issues
- **Department assignment** and performance tracking
- **Analytics dashboard** for city administrators
- **Mobile-responsive web interface**

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/SmartCityIoT.git
cd SmartCityIoT
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the main application:
```bash
python main.py
```

4. Open your browser and navigate to:
```
http://localhost:5000
```

## 📖 Detailed Documentation

### Main Application

The main application integrates all three smart city features into a single platform accessible at `http://localhost:5000`.

### Smart Waste Management System

#### API Endpoints

**Bins Management**
- `GET /waste/api/bins` - List all bins (filter by status)
- `POST /waste/api/bins` - Create a new bin
- `GET /waste/api/bins/<bin_id>` - Get specific bin details
- `PUT /waste/api/bins/<bin_id>/sensor_data` - Update bin fill level

**Route Management**
- `GET /waste/api/routes` - List all collection routes
- `POST /waste/api/routes/generate` - Generate optimized route
- `GET /waste/api/routes/<route_id>` - Get route details
- `PUT /waste/api/routes/<route_id>/status` - Update route status

#### Dashboard Access
```
http://localhost:5000/waste/dashboard
```

### Intelligent Traffic Signal Management

#### Running Simulations
```python
# Run from command line
python -m traffic_management.simulation

# Or use the web interface
http://localhost:5000/traffic/simulation
```

#### Key Components
- `EmergencyVehicle` - Vehicle data model with location and route tracking
- `TrafficSignal` - Signal state management with multi-aspect control
- `SignalController` - Central control logic for signal coordination
- `TrafficSimulation` - Demonstration scenarios and testing

### Citizen Reporting Platform

#### API Endpoints

**Report Management**
- `GET /citizen/api/reports` - List reports with filters
- `POST /citizen/api/reports` - Create new report
- `GET /citizen/api/reports/<report_id>` - Get report details
- `PUT /citizen/api/reports/<report_id>/status` - Update status
- `POST /citizen/api/reports/<report_id>/upvote` - Upvote report

**Analytics & Metadata**
- `GET /citizen/api/analytics` - Get system analytics
- `GET /citizen/api/departments` - List departments
- `GET /citizen/api/metadata` - Get categories/priorities/statuses

#### Dashboard Access
```
http://localhost:5000/citizen/dashboard
```

#### Issue Categories
- Pothole
- Street Light
- Water Leak
- Garbage/Litter
- Graffiti
- Tree Hazard
- Sidewalk Damage
- Traffic Signal
- Noise Complaint
- Other

## 🧪 Testing

### Run All Tests
```bash
# Waste Management tests
python -m unittest discover -s waste_management/tests -v

# Traffic Management tests
python -m unittest traffic_management.tests.test_signal_controller -v

# Citizen Reporting tests
python -m unittest citizen_reporting.tests.test_report_manager -v
```

### Run Specific Test Modules
```bash
python -m unittest waste_management.tests.test_bin_manager
python -m unittest waste_management.tests.test_route_manager
python -m unittest citizen_reporting.tests.test_report_manager
```

## 📊 Architecture

```
SmartCityIoT/
├── main.py                    # Main application entry point
├── requirements.txt           # Python dependencies
├── README.md                 # This file
│
├── waste_management/         # Smart Waste Management System
│   ├── __init__.py
│   ├── models.py            # Data models
│   ├── bin_manager.py       # Bin management logic
│   ├── route_manager.py     # Route optimization
│   ├── sensor_simulator.py  # IoT sensor simulation
│   ├── api.py              # Flask API endpoints
│   ├── templates/          # Web dashboard templates
│   └── tests/              # Unit tests
│
├── traffic_management/       # Traffic Signal Management
│   ├── __init__.py
│   ├── models.py           # Vehicle and signal models
│   ├── signal_controller.py # Signal control logic
│   ├── communication.py    # Vehicle-signal communication
│   ├── simulation.py       # Simulation scenarios
│   └── tests/              # Unit tests
│
└── citizen_reporting/        # Citizen Reporting Platform
    ├── __init__.py
    ├── models.py           # Report and department models
    ├── report_manager.py   # Report management logic
    ├── api.py             # Flask API endpoints
    ├── templates/         # Web dashboard templates
    └── tests/             # Unit tests
```

## 🔧 Configuration

### Environment Variables (Optional)
```bash
export FLASK_ENV=development  # Enable debug mode
export FLASK_PORT=5000        # Change default port
export FLASK_HOST=0.0.0.0    # Allow external connections
```

### Database Configuration (Future Enhancement)
The current implementation uses in-memory storage. For production deployment, configure a database:

```python
# Future: config.py
DATABASE_URI = 'postgresql://user:password@localhost/smartcity'
REDIS_URL = 'redis://localhost:6379'
```

## 🚢 Deployment

### Development Server
```bash
python main.py
```

### Production Server (using Gunicorn)
```bash
gunicorn -w 4 -b 0.0.0.0:8000 main:app
```

### Docker Deployment (Future Enhancement)
```dockerfile
# Dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "main:app"]
```

## 📈 Future Enhancements

- **Real IoT Integration**: Connect actual sensors and devices
- **Database Persistence**: PostgreSQL/MongoDB for data storage
- **Authentication & Authorization**: User management and role-based access
- **Mobile Applications**: Native iOS/Android apps
- **Machine Learning**: Predictive analytics for maintenance and optimization
- **Real-time Updates**: WebSocket support for live data streaming
- **Geographic Visualization**: Map-based interfaces with GIS integration
- **Multi-tenant Support**: Serve multiple cities/districts
- **API Rate Limiting**: Production-ready API security
- **Notification System**: Email/SMS alerts for critical issues

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Smart City IoT Development Team

## 🙏 Acknowledgments

- Flask framework for web development
- Python community for excellent libraries
- Smart city initiatives worldwide for inspiration

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Email: smartcity@example.com
- Documentation: [Wiki](https://github.com/yourusername/SmartCityIoT/wiki)

---

Built with ❤️ for smarter, more connected cities
