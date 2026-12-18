import os
import smtplib

import requests


END_POINT = "https://api.openweathermap.org/data/2.5/forecast"


def main():
    my_email = os.environ["MY_EMAIL_ADRESS"]
    my_password = os.environ["MY_APP_PASSWORD"]
    api_key = os.environ["THE_API"]

    parameters = {
        "lat": 13.91,
        "lon": 60.98,
        "appid": api_key,
    }

    response = requests.get(END_POINT, params=parameters, timeout=30)
    response.raise_for_status()
    weather_data = response.json()

    will_rain = any(
        int(hour_data["weather"][0]["id"]) < 700
        for hour_data in weather_data["list"]
    )

    if will_rain:
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(my_email, my_password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs=my_email,
                msg="Subject:Quick weather Alert\n\nBring an umbrella",
            )


if __name__ == "__main__":
    main()
