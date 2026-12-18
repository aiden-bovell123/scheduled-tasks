import requests
import smtplib
import datetime
import os


alarm = [(7,15)]

s = True
while s == True:
    now = datetime.datetime.now()


    if (now.hour,now.minute)in alarm:


        end_point = "https://api.openweathermap.org/data/2.5/forecast"

        MY_EMAIL=os.environ.get("MY_EMAIL_ADRESS")
        MY_PASSWORD=os.environ.get("MY_APP_PASSWORD")

        api =os.environ.get("THE_API")

        parameters = {
            "lat": 13.91,
            "lon": 60.98,
            "appid": api
        }

        response = requests.get(end_point, params=parameters)
        response.raise_for_status()
        weather_data = response.json()


        will_rain = False
        for hour_data in weather_data["list"]:
            condition_code = hour_data["weather"][0]["id"]
            if int(condition_code) < 700:
                will_rain = True
        if will_rain:
            with smtplib.SMTP("smtp.gmail.com") as connection:
                    connection.starttls()
                    connection.login(MY_EMAIL, MY_PASSWORD)
                    connection.sendmail(
                        from_addr=MY_EMAIL,
                        to_addrs=MY_EMAIL,
                        msg="Subject:Quick weather Alert\n\nbring an umbrella")
                    break


