
import os
from melipayamak import Api

def send_test_sms():
    username = os.environ["MELIPAYAMAK_USERNAME"]
    password = os.environ["MELIPAYAMAK_PASSWORD"]
    api = Api(username, password)
    sms = api.sms()

    to = "09330028657"
    from_ = "50004001209201"
    text = "پیامک از سرور ابری"

    response = sms.send(to, from_, text)
    print("SMS response:", response)

send_test_sms()
