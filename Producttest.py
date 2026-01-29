"""
eBay 商品HTML結構分析工具
印出實際的HTML來找出正確的選擇器
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


def analyze_item_structure():
    """分析商品內部HTML結構"""

    print("="*80)
    print("🔬 eBay 商品HTML結構分析")
    print("="*80 + "\n")

    options = webdriver.ChromeOptions()
    options.add_argument('--window-size=1920,1080')

    print("🚀 啟動Chrome...")
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    try:
        # 打開eBay並搜尋
        print("\n📍 Step 1: 搜尋商品")
        driver.get("https://www.ebay.com")
        time.sleep(2)

        search_box = driver.find_element(By.ID, "gh-ac")
        search_box.send_keys("gaming laptop")
        search_box.send_keys(Keys.RETURN)

        print("✓ 搜尋完成")
        time.sleep(4)

        # 找商品列表
        print("\n📍 Step 2: 定位商品列表")
        items = driver.find_elements(By.CSS_SELECTOR, "ul.srp-results li")
        print(f"✓ 找到 {len(items)} 個商品\n")

        # 分析前5個商品
        print("="*80)
        print("📋 分析前5個商品的HTML結構")
        print("="*80)

        for idx in range(min(5, len(items))):
            item = items[idx]

            print(f"\n{'='*80}")
            print(f"商品 #{idx+1}")
            print(f"{'='*80}")

            # 取得完整HTML
            html = item.get_attribute('outerHTML')

            # 高亮這個商品
            driver.execute_script(
                "arguments[0].style.border='5px solid red'; arguments[0].scrollIntoView();",
                item
            )
            time.sleep(1)

            print(f"\n📄 完整HTML (前1000字元):")
            print("-"*80)
            print(html[:1000])
            print("-"*80)

            # 嘗試找所有可能的元素
            print(f"\n🔍 嘗試找各種元素:")
            print("-"*80)

            # 找所有 <a> 標籤
            links = item.find_elements(By.TAG_NAME, "a")
            print(f"找到 {len(links)} 個 <a> 標籤")
            for i, link in enumerate(links[:3]):
                try:
                    href = link.get_attribute("href")
                    text = link.text.strip()
                    if href and "/itm/" in href:
                        print(f"  Link {i+1}:")
                        print(f"    URL: {href[:60]}...")
                        print(f"    文字: {text[:50]}")
                except:
                    pass

            # 找所有包含 $ 的元素
            print(f"\n💰 尋找價格 (包含 '$' 的元素):")
            all_text_elements = item.find_elements(By.XPATH, ".//*")
            price_elements = []
            for elem in all_text_elements[:50]:  # 只看前50個
                try:
                    text = elem.text.strip()
                    if '$' in text and len(text) < 50:
                        tag = elem.tag_name
                        classes = elem.get_attribute("class")
                        print(f"  → <{tag} class='{classes}'>: {text}")
                        price_elements.append(text)
                except:
                    pass

            if not price_elements:
                print("  ✗ 找不到包含 $ 的元素")

            # 找所有可能的標題
            print(f"\n📋 尋找標題:")
            title_tags = ["h1", "h2", "h3", "h4", "div", "span"]
            found_title = False
            for tag in title_tags:
                try:
                    elems = item.find_elements(By.TAG_NAME, tag)
                    for elem in elems[:5]:
                        text = elem.text.strip()
                        if len(text) > 20 and len(text) < 200:  # 合理的標題長度
                            classes = elem.get_attribute("class")
                            print(f"  → <{tag} class='{classes}'>: {text[:60]}...")
                            found_title = True
                            break
                    if found_title:
                        break
                except:
                    pass

            if not found_title:
                print("  ✗ 找不到合理的標題元素")

            # 截圖這個商品
            screenshot_path = f"/mnt/user-data/outputs/item_{idx+1}_analysis.png"
            driver.save_screenshot(screenshot_path)
            print(f"\n📸 已截圖: item_{idx+1}_analysis.png")

            print("\n" + "="*80)

            # 暫停讓你看清楚
            if idx < 2:
                time.sleep(2)

        # 最後的建議
        print("\n" + "="*80)
        print("💡 根據上面的分析，找出:")
        print("="*80)
        print("1. 標題在哪個標籤？用什麼class？")
        print("2. 價格在哪個標籤？用什麼class？")
        print("3. 連結的href包含什麼？")
        print("\n把這些資訊告訴我，我幫你寫正確的選擇器!")

        # 保存完整HTML到檔案
        html_output = "/mnt/user-data/outputs/ebay_items_full_html.txt"
        with open(html_output, 'w', encoding='utf-8') as f:
            f.write("="*80 + "\n")
            f.write("前10個商品的完整HTML\n")
            f.write("="*80 + "\n\n")
            for idx in range(min(10, len(items))):
                f.write(f"\n{'='*80}\n")
                f.write(f"商品 #{idx+1}\n")
                f.write(f"{'='*80}\n")
                f.write(items[idx].get_attribute('outerHTML'))
                f.write("\n\n")

        print(f"\n✓ 完整HTML已儲存到: {html_output}")

        print("\n⏳ 視窗將在30秒後關閉...")
        time.sleep(30)

    except Exception as e:
        print(f"\n❌ 錯誤: {str(e)}")
        import traceback
        traceback.print_exc()
        time.sleep(30)

    finally:
        driver.quit()
        print("\n🔚 瀏覽器已關閉")


if __name__ == "__main__":
    analyze_item_structure()