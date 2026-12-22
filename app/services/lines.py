from app.axl_connection import connection, to_dict
from zeep.exceptions import Fault
from pydantic import BaseModel, Field

axl = connection()

class Line(BaseModel):
    ptrn: str
    alName: str
    desc: str
    usage : str | None = "Device"
    partition: str | None = "dCloud_PT"

def line_add(line_add : Line) -> str:

    """ Dahili numara eklemek için kullanılır """
    try:
        response = axl.addLine(line = {
                                        "pattern" : line_add.ptrn,
                                        "description" : line_add.desc,
                                        "routePartitionName" : line_add.partition,
                                        "alertingName" : line_add.alName,
                                        "usage" : line_add.usage
                                        })
        return response["return"]
    
    except Fault as f:
        print (f"hata oldu: {f.message}")

def line_delete(ptrn:str, partition:str="dCloud_PT") -> str:

    """ Dahili numara silmek için kullanılır """

    try:
        response =axl.removeLine(pattern=ptrn, routePartitionName=partition)
        return response["return"]
    
    except Fault as f:
        print (f"hata oldu: {f.message}")



def line_list(ptrn:str="%"):
    try:
        response = axl.listLine(
        searchCriteria={"pattern": ptrn, "routePartitionName": "dCloud_PT"},
        returnedTags={"pattern": "", "description": "", "alertingName": ""},
        )

        _line_list = response["return"]["line"]

        line_list = []

        for line in _line_list:

            line_info= {}

            line_info["pattern"] = line["pattern"]
            line_info["description"] = line["description"]
            line_info["alertingName"] = line["alertingName"]

            line_list.append(line_info)

        return line_list

    
    except Fault as f:
        print (f"hata oldu: {f.message}")