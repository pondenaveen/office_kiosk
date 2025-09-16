

from fastapi import APIRouter
import paho.mqtt.client as mqtt
from app.database.base import get_db
from sqlalchemy.orm import Session
from app.api.user.models import UserModel
import time
from datetime import datetime , timedelta,date
from fastapi import APIRouter
import paho.mqtt.client as mqtt
from app.api.integration.models import IaqModel,FootfallModel
import json
router = APIRouter()

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT Broker")
        client.subscribe("4ct/entrance")
        client.subscribe("4ct/meetingroom")
        client.subscribe("kaiterra/device/history/+")
    else:
        print(f"Failed to connect to MQTT Broker with result code {rc}")

def on_message(client, userdata, message):
    try:
        # Decode message payload
        payload = message.payload.decode('utf-8')
        data = json.loads(payload)

        db = next(get_db())

        # Initialize result dictionary
        result = {}

        # Check the topic and handle accordingly
        if message.topic == "4ct/entrance" or message.topic == "4ct/meetingroom":
            if 'MetricId' in data:
                if data['MetricId'] == 2:
                    result["EXIT"] = 1
                elif data['MetricId'] == 1:
                    result["ENTRY"] = 1

            # Set deviceId based on topic
            result["deviceId"] = "entrance" if message.topic == "4ct/entrance" else "meetingroom"

            # Prepare data based on the presence of ENTRY or EXIT
            if "ENTRY" in result:
                footfall_data = {
                    "ENTRY": result["ENTRY"],
                    "deviceId": result["deviceId"]
                }
            elif "EXIT" in result:
                footfall_data = {
                    "EXIT": result["EXIT"],
                    "deviceId": result["deviceId"]
                }
            else:
                # No ENTRY or EXIT data, skip saving
                return

            
           

            # Create and save new footfall data
            new_footfall = FootfallModel(
                data=json.dumps(footfall_data),  # Store the entire data dictionary as JSON
                location=result.get("deviceId", "")
            )
            db.add(new_footfall)
            db.commit()
            
        elif message.topic.startswith("kaiterra/device/history/"):
            if 'data' in data and isinstance(data['data'], dict):
                result["CO2"] = data["data"].get("co2")
                result["Hum"] = data["data"].get("humidity")
                result["TVOC"] = data["data"].get("tvoc")
                result["Temp"] = data["data"].get("temperature")
                result["pm10"] = data["data"].get("pm10")
                result["pm25"] = data["data"].get("pm25")
                result["deviceId"] = "office"

                # Debugging: Print result dictionary before saving
                print(f"IAQ data to save: {result}")

                # Create and save new IAQ data
                iaq_data = {
                    "CO2": result.get("CO2", 0),
                    "Hum": result.get("Hum", 0),
                    "TVOC": result.get("TVOC", 0),
                    "Temp": result.get("Temp", 0),
                    "pm10": result.get("pm10", 0),
                    "pm25": result.get("pm25", 0),
                    "deviceId": result.get("deviceId", "")
                }

                new_iaq = IaqModel(
                    data=json.dumps(iaq_data),  # Store the entire data dictionary as JSON
                    location=result.get("deviceId", "")
                )
                db.add(new_iaq)
                db.commit()
                
            else:
                print("Unexpected data structure for kaiterra/device/history message")

        

    except json.JSONDecodeError:
        print("Failed to decode JSON from message payload")
    except Exception as e:
        print(f"An error occurred: {e}")






def start_subscribe():
    print("Started subscribe")
    global mqtt_client
    mqtt_client = mqtt.Client()  
    mqtt_client.on_connect = on_connect
    mqtt_client.on_message = on_message
    mqtt_client.connect("164.52.197.111", 1883)
    mqtt_client.loop_start()





