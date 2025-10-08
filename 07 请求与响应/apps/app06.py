from fastapi import APIRouter
from fastapi import Request

app06 = APIRouter()


@app06.post("/items")
async def items(request: Request):
    print("URL:", request.url)
    print("客户端IP地址:", request.client.host)
    print("客户端端口:", request.client.port)
    print("客户端宿主", request.headers.get("user-agent"))
    print("cookies", request.cookies)
    return {
        "URL": request.url,
        "客户端IP地址:": request.client.host,
        "客户端端口:": request.client.port,
        "客户端宿主": request.headers.get("user-agent"),
        "cookies": request.cookies.get("a"), # postman: Headers KEY "COOKIE", VALUE "a=123"
    }
