"""
速卖通联盟 API 工具
AliExpress Affiliate API Tool

功能：
1. 搜索商品 - 根据关键词搜索速卖通商品
2. 获取商品详情 - 获取指定商品的详细信息
3. 生成联盟链接 - 将普通商品链接转为你的推广链接
4. 获取热门商品 - 获取当前热卖商品
5. 获取分类 - 获取商品分类列表
"""

from aliexpress_api import AliexpressApi, models
from config import APP_KEY, APP_SECRET, TRACKING_ID, LANGUAGE, CURRENCY


def create_client():
    """创建 API 客户端"""
    # 语言映射
    lang_map = {
        "CN": models.Language.ZH,
        "EN": models.Language.EN,
    }
    # 货币映射
    currency_map = {
        "CNY": models.Currency.CNY,
        "USD": models.Currency.USD,
        "EUR": models.Currency.EUR,
    }

    lang = lang_map.get(LANGUAGE, models.Language.EN)
    curr = currency_map.get(CURRENCY, models.Currency.USD)

    return AliexpressApi(APP_KEY, APP_SECRET, lang, curr, TRACKING_ID)


def search_products(keywords, max_price=None, min_price=None, page_size=10, page_no=1):
    """
    搜索商品

    参数：
        keywords: 搜索关键词，例如 "蓝牙耳机"
        max_price: 最高价格（单位：分，例如 3000 = 30元）
        min_price: 最低价格
        page_size: 每页显示数量（1-50）
        page_no: 页码
    """
    client = create_client()

    kwargs = {
        "keywords": keywords,
        "page_size": page_size,
        "page_no": page_no,
    }
    if max_price is not None:
        kwargs["max_sale_price"] = max_price
    if min_price is not None:
        kwargs["min_sale_price"] = min_price

    try:
        response = client.get_products(**kwargs)
        if response and response.products:
            print(f"\n✅ 搜索 '{keywords}' 找到商品：\n")
            for i, product in enumerate(response.products, 1):
                print(f"  [{i}] {product.product_title}")
                print(f"      价格: {product.target_sale_price} {product.target_sale_price_currency}")
                print(f"      原价: {product.target_original_price} {product.target_original_price_currency}")
                print(f"      链接: {product.product_detail_url}")
                print(f"      图片: {product.product_main_image_url}")
                print()
            return response.products
        else:
            print(f"\n❌ 搜索 '{keywords}' 没有找到商品")
            return []
    except Exception as e:
        print(f"\n❌ 搜索出错: {e}")
        return []


def get_product_details(product_ids):
    """
    获取商品详情

    参数：
        product_ids: 商品ID列表，例如 ['1005003091506814'] 或商品链接列表
    """
    client = create_client()

    try:
        products = client.get_products_details(product_ids)
        if products:
            print(f"\n✅ 获取到 {len(products)} 个商品详情：\n")
            for product in products:
                print(f"  商品名: {product.product_title}")
                print(f"  价格: {product.target_sale_price} {product.target_sale_price_currency}")
                print(f"  链接: {product.product_detail_url}")
                print()
            return products
        else:
            print("\n❌ 未找到商品详情")
            return []
    except Exception as e:
        print(f"\n❌ 获取详情出错: {e}")
        return []


def get_affiliate_links(urls):
    """
    生成联盟推广链接

    参数：
        urls: 商品链接，可以是单个链接字符串或链接列表
    """
    client = create_client()

    if isinstance(urls, str):
        urls = [urls]

    try:
        links = client.get_affiliate_links(urls)
        if links:
            print(f"\n✅ 生成了 {len(links)} 个联盟链接：\n")
            for link in links:
                print(f"  原链接: {link.source_value}")
                print(f"  推广链接: {link.promotion_link}")
                print()
            return links
        else:
            print("\n❌ 未能生成联盟链接")
            return []
    except Exception as e:
        print(f"\n❌ 生成链接出错: {e}")
        return []


def get_hot_products(keywords=None, category_id=None, page_size=10):
    """
    获取热门商品

    参数：
        keywords: 搜索关键词（可选）
        category_id: 分类ID（可选）
        page_size: 每页数量
    """
    client = create_client()

    kwargs = {"page_size": page_size}
    if keywords:
        kwargs["keywords"] = keywords
    if category_id:
        kwargs["category_id"] = category_id

    try:
        response = client.get_hotproducts(**kwargs)
        if response and response.products:
            print(f"\n🔥 热门商品（共 {len(response.products)} 个）：\n")
            for i, product in enumerate(response.products, 1):
                print(f"  [{i}] {product.product_title}")
                print(f"      价格: {product.target_sale_price} {product.target_sale_price_currency}")
                print(f"      图片: {product.product_main_image_url}")
                print()
            return response.products
        else:
            print("\n❌ 未找到热门商品")
            return []
    except Exception as e:
        print(f"\n❌ 获取热门商品出错: {e}")
        return []


def get_categories():
    """获取所有父分类"""
    client = create_client()

    try:
        categories = client.get_parent_categories()
        if categories:
            print(f"\n📂 商品分类（共 {len(categories)} 个）：\n")
            for cat in categories:
                print(f"  [{cat.category_id}] {cat.category_name}")
            return categories
        else:
            print("\n❌ 未找到分类")
            return []
    except Exception as e:
        print(f"\n❌ 获取分类出错: {e}")
        return []


def get_child_categories(parent_category_id):
    """
    获取子分类

    参数：
        parent_category_id: 父分类ID
    """
    client = create_client()

    try:
        categories = client.get_child_categories(parent_category_id)
        if categories:
            print(f"\n📂 子分类（共 {len(categories)} 个）：\n")
            for cat in categories:
                print(f"  [{cat.category_id}] {cat.category_name}")
            return categories
        else:
            print("\n❌ 未找到子分类")
            return []
    except Exception as e:
        print(f"\n❌ 获取子分类出错: {e}")
        return []


# ============================================================
# 主菜单 - 交互式使用
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  速卖通联盟 API 工具 v1.0")
    print("  AliExpress Affiliate API Tool")
    print("=" * 60)

    # 检查配置
    if APP_KEY == "YOUR_APP_KEY_HERE":
        print("\n⚠️  请先在 config.py 中填入你的 API 密钥！")
        print("   参考 README.md 中的教程获取密钥。")
        exit()

    while True:
        print("\n请选择功能：")
        print("  1. 搜索商品")
        print("  2. 获取商品详情")
        print("  3. 生成联盟推广链接")
        print("  4. 获取热门商品")
        print("  5. 获取商品分类")
        print("  0. 退出")

        choice = input("\n请输入数字 (0-5): ").strip()

        if choice == "1":
            kw = input("请输入搜索关键词: ").strip()
            if kw:
                search_products(kw)

        elif choice == "2":
            pid = input("请输入商品ID或链接（多个用逗号分隔）: ").strip()
            if pid:
                ids = [x.strip() for x in pid.split(",")]
                get_product_details(ids)

        elif choice == "3":
            url = input("请输入商品链接: ").strip()
            if url:
                get_affiliate_links(url)

        elif choice == "4":
            kw = input("请输入关键词（直接回车查看全部热门）: ").strip()
            get_hot_products(keywords=kw if kw else None)

        elif choice == "5":
            get_categories()

        elif choice == "0":
            print("\n👋 再见！")
            break

        else:
            print("\n❌ 无效选择，请重新输入")
