"""
没有做split/embedding,知识库能够闭环
"""
from io import BytesIO

from sqlalchemy.ext.asyncio import AsyncSession
from pypdf import PdfReader

from atguigu.app.models.models import KnowledgeChunk


class AdminService:

    def __init__(self, session: AsyncSession):
        self._session = session

    async def upload_knowledge(self,
                               file_name: str,
                               file_bytes: bytes) -> int:
        """
        职责：上传知识文档pdf,切分chunks，返回分片数。
        """
        # 1. 获取pdf读取器
        pdf_reader = PdfReader(BytesIO(file_bytes))  # BytesIO

        # 2. 提取内容
        content = "\n".join(page.extract_text() for page in pdf_reader.pages)

        # 3. 存储到数据库中
        knowledge_chunk = KnowledgeChunk(file_name=file_name, content=content)
        self._session.add(knowledge_chunk)

        await self._session.commit()

        # 4. 返回固定切片数1
        return 1
