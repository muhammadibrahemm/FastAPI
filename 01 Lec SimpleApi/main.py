from fastapi import FastAPI

app = FastAPI()

print("app:",app)

@app.get("/")
def hello():
    return{
        'message':'Hello World'
    }

@app.get('/about')
def about():
    return {
        'message':'South Korea is one of the most hardworking nation and progressive nation in the world'
    }