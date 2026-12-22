import json

import urllib3
from requests import Session
from requests.auth import HTTPBasicAuth
from zeep import Client
from zeep.cache import SqliteCache
from zeep.exceptions import Fault
from zeep.helpers import serialize_object
from zeep.transports import Transport
from dotenv import load_dotenv
from pathlib import Path
import os

# ── ayarlar: koda gömülü (lab değerleri) ─────────────────────



BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

WSDL = str(BASE_DIR /"app"/"wsdl")+"/AXLAPI.wsdl"

CUCM=os.getenv("CUCM")
USERNAME=os.getenv("AXL_USERNAME")
PASSWORD=os.getenv("AXL_PASSWORD")


BINDING = "{http://www.cisco.com/AXLAPIService/}AXLAPIBinding"
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)



def connection():
    session = Session()
    session.verify = False
    session.auth = HTTPBasicAuth(USERNAME, PASSWORD)
    transport = Transport(cache=SqliteCache(), session=session, timeout=20)
    client = Client(wsdl=WSDL, transport=transport)

    axl = client.create_service(BINDING, f"https://{CUCM}:8443/axl/")
    return axl


def to_dict(obj):
    return serialize_object(obj)
