from fastapi import FastAPI,HTTPException
from app.services.lines import line_list, line_add, line_delete, Line
from zeep.exceptions import Fault

app = FastAPI(title="Phone-ADM")

@app.get("/health")

def health():
    return {"message":"Hello Phone ADM"}

@app.get("/line_list/{criteria}")
def line_listesi(criteria:str="%") -> list:

    return line_list(criteria)

@app.delete("/line/delete/{pattern}")
def delete(pattern) -> str:

    return line_delete(ptrn=pattern)


@app.post("/line_add")
def adding_line(data: Line):
    try:
        uuid = line_add(data)
        return {"uuid": uuid}
    except Fault as f:
        raise HTTPException(status_code=400, detail=f.message)