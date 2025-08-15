from websocket import create_connection
import json
import pandas as pd
import re
import time
import requests  # Import the requests module to send messages to Telegram

# Your Telegram Bot details
bot_token = '7896899377:AAGaIvlMXHhvWOe0fupXP5CgRYNw4lpce3U'  # Replace with your bot token
chat_id = '5398210484'  # Replace with your chat_id

# Function to send a message to your Telegram bot
def send_telegram_message(message):
    url = f'https://api.telegram.org/bot{bot_token}/sendMessage?chat_id={chat_id}&text={message}'
    response = requests.get(url)
    print("Message sent to Telegram:", response.json())  # Optionally print the response for debugging

# WebSocket connection setup
while True:
    socket = "wss://data.tradingview.com/socket.io/websocket"
    socket1 = "wss://data.tradingview.com/socket.io/websocket"

    ws  = create_connection(socket)
    ws1 = create_connection(socket1)

    def create_msg(ws, fun, arg):
        ms = json.dumps({"m": fun, "p": arg})
        msg = "~m~" + str(len(ms)) + "~m~" + ms
        ws.send(msg)

    def create_msg1(ws1, fun, arg):
        ms = json.dumps({"m": fun, "p": arg})
        msg = "~m~" + str(len(ms)) + "~m~" + ms
        ws1.send(msg)

    # Send messages for USDCAD and USDCHF (as per your code)
    create_msg(ws, fun="chart_create_session", arg=["cs_VCpBmkrmw8om",""])
    create_msg(ws, fun="resolve_symbol", arg=["cs_VCpBmkrmw8om","sds_sym_1","={\"adjustment\":\"splits\",\"session\":\"regular\",\"symbol\":\"OANDA:USDCAD\"}"])
    create_msg(ws, fun="create_series", arg=["cs_VCpBmkrmw8om","sds_1","s1","sds_sym_1","5",7,""])
    create_msg1(ws1, fun="chart_create_session", arg=["cs_5hN0Mx8E3uS9",""])
    create_msg1(ws1, fun="resolve_symbol", arg=["cs_5hN0Mx8E3uS9","sds_sym_1","={\"adjustment\":\"splits\",\"session\":\"regular\",\"symbol\":\"OANDA:USDCHF\"}"])
    create_msg1(ws1, fun="create_series", arg=["cs_5hN0Mx8E3uS9","sds_1","s1","sds_sym_1","5",7,""])

    def format_data(data):
        match = re.search(r'"s":\[(.*?)\],"ns":', data)
        if match:
            try:
                final_data = json.loads(f'[{match.group(1)}]')  # Parse the JSON list
                
                fdata = []
                for item in final_data:
                    fdata.append(item["v"])  # Assuming "v" is the key holding the data you need
                
                df = pd.DataFrame(fdata)
                df_filtered = df.iloc[:, [1, 2, 3, 4]]
                last_elements = df_filtered.iloc[-1]

                last_open = df.iloc[-2, 1]
                last_high = df.iloc[-2, 2]
                last_low = df.iloc[-2, 3]
                last_close = df.iloc[-2, 4]

                # Create the message to send to Telegram
                message = f"************USDCAD***********************\n" \
                          f"Open: {last_open}\n" \
                          f"High: {last_high}\n" \
                          f"Low: {last_low}\n" \
                          f"Close: {last_close}\n" \
                          f"------------------------------------------"
                send_telegram_message(message)  # Send the message to Telegram

                return df
            except json.JSONDecodeError as e:
                print(f"JSON decoding failed: {e}")
                return None
        else:
            print("No matching data found.")
            return None
        
    def format_data1(data1):
        match = re.search(r'"s":\[(.*?)\],"ns":', data1)
        if match:
            try:
                final_data1 = json.loads(f'[{match.group(1)}]')  # Parse the JSON list
                
                fdata1 = []
                for item in final_data1:
                    fdata1.append(item["v"])  # Assuming "v" is the key holding the data you need
                
                df1 = pd.DataFrame(fdata1)
                df1_filtered = df1.iloc[:, [1, 2, 3, 4]]
                last_elements = df1_filtered.iloc[-1]

                last_open = df1.iloc[-2, 1]
                last_high = df1.iloc[-2, 2]
                last_low = df1.iloc[-2, 3]
                last_close = df1.iloc[-2, 4]

                # Create the message to send to Telegram
                message1 = f"****************USDCHF*******************************\n" \
                           f"Open: {last_open}\n" \
                           f"High: {last_high}\n" \
                           f"Low: {last_low}\n" \
                           f"Close: {last_close}\n" \
                           f"-------------------------------------------------------"
                send_telegram_message(message1)  # Send the message to Telegram

                return df1
            except json.JSONDecodeError as e:
                print(f"JSON decoding failed: {e}")
                return None
        else:
            print("No matching data found.")
            return None

    # WebSocket listening loop
    while True:
        res = ws.recv()
        res1 = ws1.recv()

        if '"s":[' in res and ',"ns":' in res:
            df = format_data(res)

        if '"s":[' in res1 and ',"ns":' in res1:
            df1 = format_data1(res1)

        if "series_completed" in res:
            break

        if "series_completed" in res1:
            break

    time.sleep(300)  # Sleep for 5 minutes before restarting the process
