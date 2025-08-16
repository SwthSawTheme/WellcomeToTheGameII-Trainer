from pymem.process import *
from pymem import *
from builtins import open
import json


with open("models/settings.json","r") as file:
    data = json.load(file)
    name = data["module"]

pm = Pymem("WTTG2.exe")
module = module_from_name(pm.process_handle,name).lpBaseOfDll

def getPointer(base, offsets):
    # Lê o endereço base na memória do processo
    addr = pm.read_ulonglong(base)
    # Itera sobre os offsets fornecidos para calcular o endereço final
    for offset in offsets:
        if offset != offsets[-1]:  # Se não for o último offset, continua o cálculo
            addr = pm.read_ulonglong(addr + offset)
    # Adiciona o último offset para obter o endereço final
    addr += offsets[-1]
    return addr


def dosCoin(value:float):
    endereco = int(data["endereco"],16)
    offsets = [int(f"0x{offset}",16) for offset in data["offsets"]]
    return pm.write_float(getPointer(module+endereco,offsets),float(value))