"""
示例 - 浏览商品分类
Example - Browse product categories
"""

from aliexpress_api import AliexpressApi, models
from config import APP_KEY, APP_SECRET, TRACKING_ID

aliexpress = AliexpressApi(
    APP_KEY,
    APP_SECRET,
    models.Language.ZH,
    models.Currency.CNY,
    TRACKING_ID
)

# 1. 获取所有父分类
print("正在获取商品分类...\n")
parent_categories = aliexpress.get_parent_categories()

if parent_categories:
    print(f"📂 共有 {len(parent_categories)} 个主分类:\n")
    for cat in parent_categories:
        print(f"  [{cat.category_id}] {cat.category_name}")

    # 2. 获取第一个分类的子分类
    first_id = parent_categories[0].category_id
    first_name = parent_categories[0].category_name
    print(f"\n📂 '{first_name}' 的子分类:\n")

    child_categories = aliexpress.get_child_categories(first_id)
    if child_categories:
        for cat in child_categories:
            print(f"  [{cat.category_id}] {cat.category_name}")
    else:
        print("  没有子分类")
else:
    print("获取分类失败")
