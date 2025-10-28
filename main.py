# 1. Import package
from fastapi import FastAPI, HTTPException
import pandas as pd

# 2. Create FastAPI object
app = FastAPI()

# 3. Create some endpoints (GET)
# 3.1. endpoint main
@app.get('/')
def handleMain():
    return {
        'msg': 'hello world'
    }

# 3.2. endpoint get all data
@app.get('/data')
def handleMain():
    df = pd.read_csv('bikeshare_trips.csv').dropna()
    return df.to_dict(orient='records')

# 3.3. endpoint get specific data
@app.get('/data/{trip_id}')
def handleMain(trip_id: int):
    df = pd.read_csv('bikeshare_trips.csv').dropna()
    result = df[ df.trip_id == trip_id ]
    if len(result) == 0:
        raise HTTPException(status_code=404, detail='Waduh, datanya engga ada, bro!') 
    return result.to_dict(orient='records')