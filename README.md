# Rain Alert System

A Python-based weather monitoring system that automatically sends SMS alerts when rain is forecasted in your area.

## Features

- Fetches weather forecast data from OpenWeatherMap API
- Monitors upcoming weather conditions for rain probability
- Sends SMS notifications via Twilio when rain is expected
- Configurable location coordinates
- Environment-based configuration for security

## Prerequisites

- Python 3.6 or higher
- OpenWeatherMap API key
- Twilio account with phone number

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd <repository-name>
```

2. Install required dependencies:
```bash
pip install requests twilio python-dotenv
```

3. Create a `.env` file in the project root with your credentials:
```env
open_weatherEndpoint=https://api.openweathermap.org/data/2.5/forecast
api_key=your_openweathermap_api_key
account_sid=your_twilio_account_sid
auth_token=your_twilio_auth_token
twilio_from_number=your_twilio_phone_number
twilio_to_number=recipient_phone_number
```

## Configuration

### Weather Location
Update the coordinates in `main.py` to match your desired location:
```python
parameters={
    "lat": 34.524601,  # Your latitude
    "lon": 74.259598,  # Your longitude
    "appid": api_key,
    "cnt": 4,          # Number of forecast periods to check
}
```

### Getting API Keys

**OpenWeatherMap:**
1. Sign up at [OpenWeatherMap](https://openweathermap.org/api)
2. Get your free API key from the dashboard

**Twilio:**
1. Create account at [Twilio](https://www.twilio.com/)
2. Get your Account SID and Auth Token
3. Purchase a phone number for sending SMS

## Usage

Run the script manually:
```bash
python main.py
```

For automated alerts, set up a cron job or task scheduler to run the script at regular intervals (e.g., every morning).

## How It Works

1. The system fetches weather forecast data for the next 12 hours
2. Checks weather condition codes for rain indicators (codes < 700)
3. If rain is detected in any forecast period, sends an SMS alert
4. Uses Twilio's messaging service to deliver notifications

## Weather Condition Codes

The system uses OpenWeatherMap condition codes:
- Codes < 700: Rain, snow, or other precipitation
- Codes ≥ 700: Clear, cloudy, or other non-precipitation conditions

## Security

- All sensitive credentials are stored in `.env` file
- The `.env` file is excluded from version control via `.gitignore`
- Never commit API keys or tokens to the repository

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues or questions, please open an issue in the repository.