"""
eBay 元素檢測工具
用來找出正確的搜尋框和按鈕選擇器
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


def test_ebay_elements():
    """測試eBay的元素定位"""

    print("=" * 80)
    print("🔍 eBay 元素檢測工具")
    print("=" * 80 + "\n")

    # 設定Chrome
    options = webdriver.ChromeOptions()
    options.add_argument('--window-size=1920,1080')
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')

    print("🚀 啟動Chrome...")
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    wait = WebDriverWait(driver, 10)

    try:
        # 打開eBay首頁
        print("\n📍 Step 1: 打開eBay首頁")
        driver.get("https://www.ebay.com")
        time.sleep(3)
        print("✓ 頁面已載入\n")

        # 測試搜尋框
        print("=" * 80)
        print("🔍 測試搜尋框 (Search Box)")
        print("=" * 80)

        search_box = None
        search_selectors = [
            ("ID: gh-ac", By.ID, "gh-ac"),
            ("NAME: _nkw", By.NAME, "_nkw"),
            ("CSS: input[type='text'][placeholder*='Search']", By.CSS_SELECTOR,
             "input[type='text'][placeholder*='Search']"),
            ("CSS: #gh-ac", By.CSS_SELECTOR, "#gh-ac"),
            ("XPATH: //input[@id='gh-ac']", By.XPATH, "//input[@id='gh-ac']"),
            ("XPATH: //input[@type='text' and @aria-label='Search for anything']", By.XPATH,
             "//input[@type='text' and @aria-label='Search for anything']"),
        ]

        for name, by, selector in search_selectors:
            try:
                element = driver.find_element(by, selector)
                print(f"✓ 找到搜尋框: {name}")

                # 高亮顯示
                driver.execute_script(
                    "arguments[0].style.border='3px solid red'",
                    element
                )

                if search_box is None:
                    search_box = element
                    print(f"  → 將使用此選擇器\n")

            except Exception as e:
                print(f"✗ 無法使用: {name}")

        if search_box:
            print(f"✅ 搜尋框測試成功!\n")

            # 輸入測試文字
            print("⌨️  測試輸入文字...")
            search_box.clear()
            search_box.send_keys("laptop")
            print("✓ 文字輸入成功\n")
        else:
            print("❌ 找不到搜尋框!\n")
            driver.save_screenshot("/mnt/user-data/outputs/ebay_debug_no_search_box.png")
            return

        time.sleep(2)

        # 測試搜尋按鈕
        print("=" * 80)
        print("🔘 測試搜尋按鈕 (Search Button)")
        print("=" * 80)

        search_button = None
        button_selectors = [
            ("ID: gh-btn", By.ID, "gh-btn"),
            ("CSS: #gh-btn", By.CSS_SELECTOR, "#gh-btn"),
            ("CSS: input[type='submit'][value='Search']", By.CSS_SELECTOR, "input[type='submit'][value='Search']"),
            ("CSS: button[type='submit']", By.CSS_SELECTOR, "button[type='submit']"),
            ("XPATH: //input[@id='gh-btn']", By.XPATH, "//input[@id='gh-btn']"),
            ("XPATH: //input[@type='submit' and @value='Search']", By.XPATH,
             "//input[@type='submit' and @value='Search']"),
            ("XPATH: //button[@type='submit']", By.XPATH, "//button[@type='submit']"),
            ("XPATH: //input[@type='submit']", By.XPATH, "//input[@type='submit']"),
        ]

        for name, by, selector in button_selectors:
            try:
                element = driver.find_element(by, selector)
                print(f"✓ 找到搜尋按鈕: {name}")

                # 高亮顯示
                driver.execute_script(
                    "arguments[0].style.border='3px solid blue'",
                    element
                )

                if search_button is None:
                    search_button = element
                    print(f"  → 將使用此選擇器\n")

            except Exception as e:
                print(f"✗ 無法使用: {name}")

        if search_button:
            print(f"✅ 搜尋按鈕測試成功!\n")
        else:
            print("❌ 找不到搜尋按鈕!")
            print("💡 建議：直接按 Enter 鍵代替點擊按鈕\n")
            driver.save_screenshot("/mnt/user-data/outputs/ebay_debug_no_button.png")

        time.sleep(2)

        # 測試搜尋功能
        print("=" * 80)
        print("🚀 測試搜尋功能")
        print("=" * 80)

        if search_button:
            print("方法1: 點擊搜尋按鈕")
            try:
                search_button.click()
                print("✓ 點擊成功!")
            except Exception as e:
                print(f"✗ 點擊失敗: {str(e)}")
                print("嘗試方法2...")
                search_box.send_keys("\n")  # 按 Enter
                print("✓ 使用Enter鍵成功!")
        else:
            print("方法2: 使用 Enter 鍵")
            search_box.send_keys("\n")
            print("✓ 使用Enter鍵成功!")

        time.sleep(3)

        # 檢查是否到達搜尋結果頁
        print("\n📍 檢查搜尋結果頁...")
        current_url = driver.current_url
        print(f"當前URL: {current_url}")

        if "sch/i.html" in current_url or "/sch/" in current_url:
            print("✓ 成功到達搜尋結果頁!")

            # 檢查商品列表
            try:
                items = driver.find_elements(By.CLASS_NAME, "s-item")
                print(f"✓ 找到 {len(items)} 個商品")
            except:
                print("⚠️  找不到商品列表")
        else:
            print("⚠️  可能沒有成功搜尋")

        # 截圖
        screenshot_path = "/mnt/user-data/outputs/ebay_debug_final.png"
        driver.save_screenshot(screenshot_path)
        print(f"\n📸 已截圖: {screenshot_path}")

        print("\n" + "=" * 80)
        print("✅ 測試完成!")
        print("=" * 80)

        print("\n💡 建議:")
        if search_box and not search_button:
            print("   → 搜尋框正常，但找不到按鈕")
            print("   → 建議使用 Enter 鍵代替點擊按鈕")
        elif search_box and search_button:
            print("   → 搜尋框和按鈕都正常")

        print("\n⏳ 視窗將在10秒後關閉...")
        time.sleep(10)

    except Exception as e:
        print(f"\n❌ 錯誤: {str(e)}")
        import traceback
        traceback.print_exc()

        # 錯誤截圖
        driver.save_screenshot("/mnt/user-data/outputs/ebay_debug_error.png")

        time.sleep(10)

    finally:
        driver.quit()
        print("\n🔚 瀏覽器已關閉")


def print_page_source_snippet(driver):
    """印出部分頁面原始碼來檢查"""
    print("\n" + "=" * 80)
    print("📄 頁面原始碼片段 (搜尋相關)")
    print("=" * 80)

    source = driver.page_source

    # 尋找搜尋框相關
    if "gh-ac" in source:
        print("✓ 找到 'gh-ac' 在原始碼中")
    else:
        print("✗ 找不到 'gh-ac'")

    if "gh-btn" in source:
        print("✓ 找到 'gh-btn' 在原始碼中")
    else:
        print("✗ 找不到 'gh-btn'")


if __name__ == "__main__":
    test_ebay_elements()