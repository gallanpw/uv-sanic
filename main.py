from sanic import Sanic
from sanic.response import json
from sanic_ext import openapi

app = Sanic("HelloWorld")


@app.get("/hello")
@openapi.summary("Hello World")
@openapi.description("Returns a hello world message")
@openapi.response(200, {"application/json": {"message": str}}, "Success")
async def hello(request):
    return json({"message": "Hello, World!"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
