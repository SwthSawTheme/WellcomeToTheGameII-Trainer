from pymem.process import *
from pymem import *
from builtins import open
import json


with open("models/settings.json","r") as file:
    data = json.load(file)
    name = data["module"]

pm = Pymem("WTTG2.exe")