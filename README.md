# Defense System - AI-Powered Cybersecurity Platform

A comprehensive AI-powered defense monitoring and threat analysis system with real-time threat detection, risk prediction, and automated response capabilities.

## Features

- **Real-time Threat Monitoring**: Monitor and analyze threats as they occur
- **AI-Powered Risk Analysis**: Machine learning models for risk prediction and threat detection
- **Fine-Tuned LLaMA**: Advanced natural language processing for threat analysis and response generation
- **Commander Panel**: Centralized control dashboard for defense operations
- **Secure Architecture**: Encrypted data transfer and access control
- **Comprehensive Logging**: System, threat, and AI prediction logs

## Project Structure

```
├── frontend/              # Web UI (HTML, CSS, JavaScript)
├── backend/               # Flask API and business logic
├── ai_engine/             # AI models and inference
├── database/              # Database management
├── datasets/              # Training and sample data
├── security/              # Encryption and access control
├── logs/                  # System logs
├── config/                # Configuration files
├── tests/                 # Unit tests
├── requirements.txt       # Python dependencies
├── run_server.py         # Server entry point
└── README.md             # This file
```

## Installation

### Prerequisites
- Python 3.8+
- pip or conda
- SQLite (included with Python)

### Setup

1. Clone the repository
```bash
cd Hakathon
```

2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Initialize the database
```bash
python database/create_tables.py
```

## Usage

### Start the server
```bash
python run_server.py
```

The server will start on `http://localhost:5000`

### Access the frontend
Open your browser and navigate to:
- Dashboard: `http://localhost/dashboard.html`
- Threat Monitor: `http://localhost/threat-monitor.html`
- Commander Panel: `http://localhost/commander-panel.html`

## API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `GET /api/auth/verify` - Verify token

### Threat Management
- `GET /api/threat/list` - Get all threats
- `GET /api/threat/overview` - Get threat statistics
- `POST /api/threat/analyze` - Analyze threats

### AI Services
- `POST /api/ai/generate-response` - Generate AI response
- `POST /api/ai/analyze-threat` - Analyze threat with AI

### Commander
- `POST /api/commander/initiate-defense` - Start defense protocol
- `GET /api/commander/report` - Generate report
- `GET /api/commander/status` - Get system status

## Testing

Run the test suite:
```bash
python -m pytest tests/
```

Run specific test:
```bash
python -m pytest tests/test_api.py
```

## Configuration

### Environment Variables
Create a `.env` file in the root directory:
```
FLASK_ENV=development
API_HOST=0.0.0.0
API_PORT=5000
DB_NAME=defense_db
JWT_SECRET=your-secret-key
```

## Security Features

- JWT-based authentication
- Encryption for sensitive data
- Role-based access control (RBAC)
- Input validation and sanitization
- CORS protection

## AI Models

### Threat Detection Model
- Fine-tuned Deep Learning model
- Real-time threat classification

### Risk Prediction Model
- Random Forest classifier
- Risk score and level prediction

### LLaMA Fine-Tuned Model
- Defense-specific language model
- Response generation for threats

## Development

### Project Structure Conventions

- All Python modules include docstrings
- Configuration through `config/` directory
- Database operations through `database/` module
- API routes in `backend/api/`
- Services for business logic in `backend/services/`
- Controllers for API handling in `backend/controllers/`

## Contributing

1. Create a feature branch
2. Make your changes
3. Add tests
4. Submit a pull request

## License

This project is proprietary and confidential.

## Support

For issues or questions, contact the development team.

---

**Defense System v1.0.0** - Protecting Critical Infrastructure
