import requests
from twilio.rest import Client
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

open_weatherEndpoint = os.getenv("OPEN_WEATHER_ENDPOINT")
api_key = os.getenv("API_KEY")
account_sid = os.getenv("ACCOUNT_SID")
auth_token = os.getenv("AUTH_TOKEN")
twilio_from_number = os.getenv("TWILIO_FROM_NUMBER")
twilio_to_number = os.getenv("TWILIO_TO_NUMBER")

parameters={
    "lat":34.524601,
    "lon":74.259598,
    "appid":api_key,
    "cnt":4,
}

response = requests.get(open_weatherEndpoint, params=parameters)
# print(response.status_code)
response.raise_for_status()
weather_data= response.json()
# print(weather_data["list"][0]["weather"][0]["id"])

will_rain = False


for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True

if will_rain:
    # print("Bring an umbrella")
    client = Client(account_sid, auth_token)
    message = client.messages\
    .create(
        body="It's going to rain today. Remember to bring an ☂️",
        from_=twilio_from_number,
        to=twilio_to_number
    )

    print(message.status)


































































# twilio app - THJTRUE6KB9FFDW57SJ1WXRK
# Auth Token - e8199cac6aa30b4e8c85f4e2a72f01e8
# Account SID - AC77ff93c536a9dde73a3656045a6e0b01
# phone No -    +17814563174



# from twilio.rest import Client

# account_sid = 'AC77ff93c536a9dde73a3656045a6e0b01'
# auth_token = '[AuthToken]'
# client = Client(account_sid, auth_token)

# message = client.messages.create(
#   from_='+17814563174',
#   to='+916202947413'
# )

# print(message.sid)


# IN JAVA
# import com.twilio.Twilio;
# import com.twilio.converter.Promoter;
# import com.twilio.rest.api.v2010.account.Message;
# import com.twilio.type.PhoneNumber;

# import java.net.URI;
# import java.math.BigDecimal;

# public class Example {
#   // Find your Account Sid and Token at twilio.com/console
#   public static final String ACCOUNT_SID = "AC77ff93c536a9dde73a3656045a6e0b01";
#   public static final String AUTH_TOKEN = "[AuthToken]";

#   public static void main(String[] args) {
#     Twilio.init(ACCOUNT_SID, AUTH_TOKEN);
#     Message message = Message.creator(
#       new com.twilio.type.PhoneNumber("+916202947413"),
#       new com.twilio.type.PhoneNumber("+17814563174"),
#       "Your message")
#     .create();

#     System.out.println(message.getSid());
#   }
# }
# Response
