from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def main():
    return {"data":{"name":"this is the json format"}}

@app.get('/about')
def about():
    return {"about":"information about this page"}