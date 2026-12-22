from enum import StrEnum
from dataclasses import dataclass


class SkillCode(StrEnum):
    """
    领域分组(五个领域，五个组)
    """

    PRODUCT_SERVICE = "product_service"
    ORDER_SERVICE = "order_service"
    AFTER_SALES_SERVICE = "after_sales_service"
    LOGISTICS_SERVICE = "logistics_service"
    POLICY_SERVICE = "policy_service"


@dataclass(slots=True, frozen=True)
class SkillDefinition:
    """定义技能包"""
    skill_code: SkillCode  # 技能属于哪个领域下
    description: str  # 技能包的描述
    tools: list[str]  # 技能包下的干活工具的名字
    guidance: list[str]  # 技能包的指导规则


class SkillCatalog:
    """
    职责：集中管理技能包
    """

    def __init__(self, skill_definitions: list[SkillDefinition]):
        self.skill_definitions = skill_definitions
        self.code_mapping = {skill.skill_code: skill for skill in skill_definitions}

    def get_skill_definitions(self) -> list[SkillDefinition]:
        return self.skill_definitions

    def get_skill_definition(self, skill_code: SkillCode) -> SkillDefinition:
        return self.code_mapping[skill_code]

    def get_skill_index(self) -> str:
        """
        职责：提供给LLM 推理当前任务属于哪个领域的必要信息
        """

        return "\n".join(f"{skill_definition.skill_code}: {skill_definition.description}" for skill_definition in
                         self.skill_definitions)

# 是向调用方明确声明：这是进程启动时一次性定义好的全局静态清单，运行期间只读不改
SKILL_CATALOG = SkillCatalog(
    skill_definitions=[
        SkillDefinition(
            skill_code=SkillCode.PRODUCT_SERVICE,
            description="商品搜索与详情查询（价格、规格、实时库存）",
            tools=["search_products", "get_product"],
            guidance=[
                "未提供商品编号时，先调用 search_products 按关键词搜索商品。",
                "已提供商品编号时，调用 get_product 查询商品详情、价格、规格或实时库存。",
            ],
        ),
        SkillDefinition(
            skill_code=SkillCode.ORDER_SERVICE,
            description="个人订单查询（列表、状态、金额）及取消订单、修改地址",
            tools=["list_orders", "get_order"],
            guidance=[
                "未提供订单编号时，先调用 list_orders 查询订单列表，不得替用户选定订单。",
                "已提供订单编号时，调用 get_order 查询订单详情或核实订单状态。",
            ],
        ),
        SkillDefinition(
            skill_code=SkillCode.LOGISTICS_SERVICE,
            description="订单物流与配送进度查询（物流公司、运单号、轨迹）",
            tools=["list_orders", "get_logistics"],
            guidance=[
                "未提供订单编号时，先调用 list_orders 查询订单列表，不得替用户选定订单。",
                "已提供订单编号时，调用 get_logistics 查询配送进度、物流公司、运单号和物流轨迹。",
            ],
        ),
        SkillDefinition(
            skill_code=SkillCode.POLICY_SERVICE,
            description="平台通用规则与服务政策咨询（如退换货、退款规则）",
            tools=["search_knowledge"],
            guidance=[
                "询问平台退换货政策、退款规则或服务说明时，调用 search_knowledge 查询知识库。",
                "知识库内容仅用于解释平台通用规则，不用于判断用户实际的售后申请进度。",
            ],
        ),
        SkillDefinition(
            skill_code=SkillCode.AFTER_SALES_SERVICE,
            description="个人售后进度查询（退款、退货、换货记录）及申请售后",
            tools=["list_orders", "get_order", "list_after_sales"],
            guidance=[
                "查询个人退款、退货或换货进度时，调用 list_after_sales 查询售后记录。",
                "申请售后但未提供订单编号时，先调用 list_orders 查询订单列表，不得替用户选定订单。",
                "申请售后且已提供订单编号时，必须先调用 get_order 核实订单状态。",
            ],
        ),
    ]
)
