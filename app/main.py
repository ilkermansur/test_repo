from fastapi import FastAPI,HTTPException
from app.services.lines import line_list, line_add, line_delete, Line
from zeep.exceptions import Fault
from fastapi.responses import JSONResponse
from app.database import add_row, get_record
import datetime

app = FastAPI(title="Phone-ADM")

def now():
    _now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return _now

@app.get("/health")

def health():
    return {"message":"Hello Phone ADM"}

@app.get("/line_list/{criteria}")

def line_listesi(criteria:str="%") -> list:

    return line_list(criteria)

@app.delete("/line/delete/{pattern}")

def delete(pattern) -> str:

    response = line_delete(ptrn=pattern)

    add_row(time=now(),process_type="delete_line",pattern=pattern)

    return response


@app.post("/line_add")

def adding_line(data: Line):

    uuid = line_add(data) 

    add_row(time=now(),process_type="add_line",pattern=data.ptrn)

    return {"uuid": uuid}

@app.exception_handler(Fault)
def value_error(request, f):
    return JSONResponse(status_code=400,content={"detail": str(f.message)},
)

