from typing import Any

from fastapi import APIRouter, UploadFile

from atguigu.app.dependencies import AdminDep, AdminServiceDep

router = APIRouter(prefix="/api/v1", tags=["管理员端对应的路由"])


@router.post("/knowledge/upload")
async def upload_knowledge_endpoint(_: AdminDep,
                                    file: UploadFile,
                                    service: AdminServiceDep) -> dict[str, Any]:
    file_bytes = await file.read()
    chunks = await service.upload_knowledge(file.filename, file_bytes)
    return {"file_name": file.filename, "chunks": chunks}


@router.get("/knowledge")
async def list_knowledge_endpoint(_: AdminDep,
                                  service: AdminServiceDep) ->list[dict[str,Any]]:
    return await service.list_knowledge()
