# Carrier Setup Wizard

A multi-carrier setup wizard for configuring inbound voice webhooks using carrier APIs. This demo project allows you to manage phone number webhooks for Twilio (fully implemented) and provides demo stubs for Vonage and SignalWire.

## Features

- **Multi-carrier support**: Twilio & SignalWire (full implementation), Vonage (demo stub)
- **Credential management**: Securely store and manage carrier credentials
- **Phone number discovery**: Automatically fetch existing numbers from your carrier account
- **Webhook auto-configuration**: One-click webhook setup for Twilio & SignalWire numbers
- **Manual instructions**: Step-by-step guides for carriers without API support
- **Webhook monitoring**: View incoming webhook events in real-time
- **Local persistence**: All data stored in local JSON file (no database required)

## Prerequisites

- Python 3.8+
- A Twilio account with at least one phone number (trial accounts work fine)
- ngrok or similar tool for creating public URLs

## Project Structure

```
carrier-setup-wizard/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── main.py      # FastAPI application
│   │   ├── config.py    # Configuration management
│   │   ├── models.py    # Pydantic models
│   │   ├── storage.py   # JSON storage layer
│   │   ├── security.py  # Webhook signature validation
│   │   ├── providers/   # Carrier provider implementations
│   │   └── routes/      # API endpoints
│   ├── data/            # Storage directory (auto-created)
│   └── .env.example
├── ui/                   # Streamlit frontend
│   └── streamlit_app.py
├── venv/                 # Shared virtual environment
├── requirements.txt      # Combined dependencies
└── README.md
```

## Installation & Setup

### 1. Clone or Navigate to Project

```bash
cd carrier-setup-wizard
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
# source venv/bin/activate

# Install all dependencies (backend + frontend)
pip install -r requirements.txt
```

### 3. Configure Backend (Optional)

```bash
cd backend

# Create .env file (optional - credentials can be set via UI)
copy .env.example .env
# Edit .env with your credentials if desired
```

## Running the Application

### Quick Start (Windows)

**Option 1: Use batch scripts**
```bash
# Start backend (terminal 1)
start-backend.bat

# Start UI (terminal 2)
start-ui.bat
```

### Manual Start

**Option 1: Start the Backend**

Open a terminal in the project root:

```bash
# Activate venv if not already active
venv\Scripts\activate

# Run FastAPI server
cd backend
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The backend API will be available at `http://localhost:8000`
- API documentation: `http://localhost:8000/docs`

**Option 2: Start ngrok (Required for Twilio Webhooks)**

Open another terminal and run:

```bash
ngrok http 8000
```

Copy the HTTPS forwarding URL (e.g., `https://abc123.ngrok.io`). You'll need this for webhook configuration.

**Important:** Make sure ngrok is pointing to port 8000 where your FastAPI backend is running.

**Option 3: Start the Streamlit UI**

Open another terminal in the project root:

```bash
# Activate venv if not already active
venv\Scripts\activate

# Run Streamlit
cd ui
streamlit run streamlit_app.py
```

The UI will open automatically in your browser at `http://localhost:8501`

## Using the Wizard

### Configuration Steps

1. **Select Carrier**
   - Choose from Twilio, Vonage, or SignalWire
   - Note: Only Twilio is fully functional; others are demo stubs

2. **Configure Credentials**
   - Enter your carrier credentials
   - For Twilio: Account SID and Auth Token
   - Click "Save Profile" to store credentials (obfuscated)

3. **Test Credentials**
   - Click "Test Connection" to verify your credentials
   - For Twilio, this fetches your account information

4. **Fetch Phone Numbers**
   - Click "Fetch Numbers" to list existing numbers in your account
   - For Twilio, this shows all your incoming phone numbers
   - Select the number you want to configure

5. **Configure Webhooks**
   - Enter your ngrok HTTPS URL (e.g., `https://abc123.ngrok.io`)
   - Click "Configure Webhooks"
   - For Twilio: Webhooks are automatically configured via API
   - For others: Manual instructions are provided

### Testing Your Configuration

1. Call your configured Twilio phone number
2. You should hear: "Hello. Twilio webhook is configured successfully. Goodbye."
3. Check the "Webhook Events" tab to see incoming webhook data
4. View your configured numbers in the "Configured Numbers" tab

## Important Notes

### Twilio Trial Accounts

- Trial accounts can receive calls but may have limitations
- Ensure your Twilio number is already provisioned (this wizard uses existing numbers)
- The wizard does NOT purchase or provision new numbers

### Security

- Credentials are obfuscated in storage (only last 4 characters visible)
- Full credentials are kept in memory cache during the session
- After restarting the backend, you'll need to create a new profile
- For production use, implement proper encryption and secure credential storage

### Demo Carriers (Vonage)

- This is a stub implementation for demonstration purposes
- It accepts credentials but doesn't actually connect to the carrier API
- "Test credentials" returns a "not implemented" message
- "Fetch numbers" returns empty with instructions
- "Configure" returns manual setup instructions instead of API calls

## API Endpoints

### Health
- `GET /health` - Health check

### Provider Management
- `POST /providers/{provider}/profiles` - Create credential profile
- `GET /providers/{provider}/profiles` - List profiles
- `POST /providers/{provider}/test` - Test credentials
- `POST /providers/{provider}/numbers` - Fetch phone numbers
- `POST /providers/{provider}/configure` - Configure webhooks

### Configuration
- `GET /configs` - List configured numbers

### Webhooks
- `GET /webhooks` - List webhook events
- `POST /webhooks/twilio/call-status` - Twilio status callback
- `POST /webhooks/twilio/call-event` - Twilio event callback
- `POST /twilio/voice` - Twilio voice endpoint (TwiML)

## Troubleshooting

### Backend won't start
- Ensure Python 3.8+ is installed
- Check that port 8000 is not in use
- Verify all dependencies are installed: `pip install -r requirements.txt`

### ngrok connection issues
- Make sure ngrok is running on the same port as the backend (8000)
- Use the HTTPS URL, not HTTP
- Check that ngrok is not blocked by firewall

### Twilio webhooks not received
- Verify ngrok is running and accessible
- Check that the webhook URL is correctly configured in Twilio
- Look at the ngrok web interface (http://localhost:4040) to see incoming requests
- Ensure your phone number has voice capabilities

### "Credentials not found in cache" error
- This occurs when the backend restarts
- Simply create a new profile with the same credentials
- For production, implement persistent credential storage with encryption

## File Storage

All data is stored in `backend/data/storage.json`:
- Provider credentials (obfuscated)
- Configured numbers and webhook URLs
- Recent webhook events (last 50)

## Development

### Adding New Providers

1. Create a new provider class in `backend/app/providers/`
2. Inherit from `ProviderBase`
3. Implement required methods:
   - `provider_name()`
   - `required_credential_fields()`
   - `test_credentials()`
   - `list_numbers()`
   - `configure_number_webhooks()`
4. Register in `backend/app/providers/__init__.py`

### Extending Functionality

- Add new webhook types in `backend/app/routes/webhooks.py`
- Customize TwiML responses in `backend/app/routes/twilio_voice.py`
- Modify storage schema in `backend/app/storage.py`

## License

This is a demo project for educational purposes.

## Support

For issues related to:
- **Twilio**: Check [Twilio documentation](https://www.twilio.com/docs)
- **ngrok**: Check [ngrok documentation](https://ngrok.com/docs)
- **Project setup**: Review this README or check the code comments
