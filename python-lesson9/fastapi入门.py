from fastapi import FastAPI
#实例对象
app= FastAPI()
@app.get("/")
def index():
    return {"xxxxxxxxxxxxxxxxxxxxx"}
@app.get("/good")
def good():
    return [{"name": "张三"}, {"name": "张三"}, {"name": "张三"}, {"name": "张三"}, {"name": "张三"}, {"name": "张三"}]
if __name__== "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)