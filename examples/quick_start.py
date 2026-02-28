"""
快速示例 - 搜索商品并生成联盟链接
Quick Example - Search products and generate affiliate links
"""

from aliexpress_api import AliexpressApi, models
from config import APP_KEY, APP_SECRET, TRACKING_ID

# 1. 创建 API 客户端
aliexpress = AliexpressApi(
    APP_KEY,
    APP_SECRET,
    models.Language.ZH,     # 中文
    models.Currency.CNY,    # 人民币
    TRACKING_ID
)

# 2. 搜索商品（以"蓝牙耳机"为例）
print("正在搜索商品...")
response = aliexpress.get_products(
    keywords="蓝牙耳机",
    page_size=5,            # 只取5个结果
    # max_sale_price=5000,  # 最高50元（单位是分）
)

if response and response.products:
    print(f"\n找到 {len(response.products)} 个商品:\n")
    for i, product in enumerate(response.products, 1):
        print(f"[{i}] {product.product_title}")
        print(f"    价格: {product.target_sale_price} {product.target_sale_price_currency}")
        print(f"    链接: {product.product_detail_url}")
        print()

    # 3. 把第一个商品的链接转为联盟推广链接
    first_url = response.products[0].product_detail_url
    links = aliexpress.get_affiliate_links(first_url)

    if links:
        print("=" * 50)
        print("生成的联盟推广链接:")
        print(links[0].promotion_link)
        print("=" * 50)
else:
    print("没有找到商品")
