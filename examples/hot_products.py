"""
示例 - 获取热门商品
Example - Get hot products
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

# 获取热门商品
print("正在获取热门商品...\n")
response = aliexpress.get_hotproducts(
    keywords="手机壳",       # 可选：按关键词筛选
    page_size=10,            # 获取10个
    # category_id=None,      # 可选：按分类筛选
    # max_sale_price=2000,   # 可选：最高价格（分）
)

if response and response.products:
    print(f"🔥 热门商品 TOP {len(response.products)}:\n")
    for i, p in enumerate(response.products, 1):
        print(f"  [{i}] {p.product_title}")
        print(f"      💰 价格: {p.target_sale_price} {p.target_sale_price_currency}")
        print(f"      🖼️  图片: {p.product_main_image_url}")
        print()
else:
    print("没有找到热门商品")
