from dotenv import  load_dotenv
import os
from twilio.rest import Client
load_dotenv()

account_sid = os.environ["SID"]
account_auth = os.environ["AUTH_KEY"]

client = Client(account_sid, account_auth)

call = client.calls.create(
    to=os.environ["TO_NUMBER"],
    from_=os.environ["FROM_NUMBER"],
    twiml='<Response><Say>Call the fisherman 8806326607</Say></Response>'
)
