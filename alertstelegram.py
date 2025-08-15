import requests

bot_token = '7896899377:AAGaIvlMXHhvWOe0fupXP5CgRYNw4lpce3U'
chat_id='5398210484'

message='hello fvg detected'
url = f'https://api.telegram.org/bot{bot_token}/sendMessage?chat_id={chat_id}&text={message}'
r=requests.get(url)
print(r.json())