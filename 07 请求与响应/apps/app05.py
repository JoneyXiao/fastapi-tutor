from fastapi import APIRouter
from typing import List

from fastapi import Form, File, UploadFile

import os

app05 = APIRouter()


# 接收的是字节流的 File 对象
@app05.post("/file")
async def get_file(file: bytes = File()):
    # 适合小文件上传，内存中读取
    print("file", file)
    return {
        "file": len(file)
    }


# 上传多个文件
@app05.post("/files")
async def get_files(files: List[bytes] = File()):
    # 适合小文件上传
    # print("file", files)
    for file in files:
        print(len(file))
    return {
        "file": len(files)
    }


# 常用，适合大文件上传
@app05.post("/uploadFile")
async def get_file(file: UploadFile):
    print("file", file)

    path = os.path.join("imgs", file.filename)
    #  文件保存
    with open(path, "wb") as f:
        for line in file.file:
            f.write(line)

    return {
        "file": file.filename,
    }


# 常用，适合大文件上传，上传多个文件
@app05.post("/uploadFiles")
async def getUploadFiles(files: List[UploadFile]):
    print("file", files)

    return {
        "names": [file.filename for file in files]
    }
