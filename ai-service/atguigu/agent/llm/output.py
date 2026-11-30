from pydantic import BaseModel, Field

from atguigu.app.models.enums import ReplyType


class AgentOutput(BaseModel):
    """
    Agent的结构化输出
    """

    reply_type: ReplyType = Field(description="本轮客服回复的业务类型")
    text: str = Field(description="可以直接展示给用户的完整回复内容")
    handoff_summary: str | None = Field(
        default=None,
        description="仅当 reply_type 为 REQUEST_HANDOFF 时提供面向人工客服的问题摘要"
    )

