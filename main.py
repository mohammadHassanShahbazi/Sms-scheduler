
import os
from melipayamak import Api


def send_test_sms():
    username = os.environ["MELIPAYAMAK_USERNAME"]
    password = os.environ["MELIPAYAMAK_PASSWORD"]

    api = Api(username, password)
    sms = api.sms()

    to = "09330028657"
    from_number = "50004001209201"
    text = "سلام، این یک پیام تست است."

    response = sms.send(to, from_number, text)
    print("SMS response:", response)


if __name__ == "__main__":
    send_test_sms()
