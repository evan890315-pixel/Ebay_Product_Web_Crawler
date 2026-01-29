"""
eBay 筆記型電腦爬蟲 - 2025
Evan WU
"""
import re

from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.devtools.v142.debugger import Location
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
from datetime import datetime


class EbayLaptopScraper2025:
    """eBay筆電爬蟲 - 2025更新版"""

    def __init__(self, min_price=300, max_price=1000, headless=False):
        """初始化爬蟲"""
        self.min_price = min_price
        self.max_price = max_price
        self.laptops_data = []

        options = webdriver.ChromeOptions()

        if headless:
            options.add_argument('--headless=new')
            print("🔇 無頭模式")
        else:
            print("👀 有頭模式: 你會看到完整過程!")

        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('user-agent=Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36')

        print("\n🚀 正在啟動Chrome...")
        try:
            self.driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=options
            )
            self.wait = WebDriverWait(self.driver, 15)
            print("✓ 瀏覽器啟動成功!\n")
        except Exception as e:
            print(f"❌ 錯誤: {str(e)}")
            raise

    def search_laptops(self, keyword="gaming laptop"):
        """執行搜尋"""

        print("="*80)
        print("📍 步驟 1: 打開 eBay 首頁")
        print("="*80)

        self.driver.get("https://www.ebay.com")
        print("✓ eBay首頁已載入")
        time.sleep(2)

        print("\n" + "="*80)
        print("📍 步驟 2: 輸入搜尋關鍵字")
        print("="*80)

        try:
            print(f"🔍 搜尋關鍵字: '{keyword}'")

            search_box = self.wait.until(
                EC.presence_of_element_located((By.ID, "gh-ac"))
            )
            print("✓ 找到搜尋框")

            search_box.clear()

            print("⌨️  正在輸入關鍵字...")
            for char in keyword:
                search_box.send_keys(char)
                time.sleep(0.08)

            print("✓ 關鍵字輸入完成")
            time.sleep(1)

        except Exception as e:
            print(f"❌ 搜尋框操作失敗: {str(e)}")
            raise

        print("\n" + "="*80)
        print("📍 步驟 3: 執行搜尋 (Enter鍵)")
        print("="*80)

        try:
            print("⌨️  按下 Enter 鍵...")
            search_box.send_keys(Keys.RETURN)
            print("✓ Enter 鍵已按下")

            time.sleep(3)

            current_url = self.driver.current_url
            print(f"\n📍 當前頁面: {current_url[:70]}...")

            if "/sch/" in current_url:
                print("✓ 成功到達搜尋結果頁!")
            else:
                print("⚠️  URL看起來不像搜尋結果頁")

        except Exception as e:
            print(f"❌ 搜尋執行失敗: {str(e)}")
            raise

        print("\n" + "="*80)
        print("📍 步驟 4: 應用價格篩選")
        print("="*80)

        self.apply_price_filter()

    def apply_price_filter(self):
        """應用價格篩選"""
        print(f"💰 設定價格範圍: ${self.min_price} - ${self.max_price}")

        try:
            time.sleep(2)
            current_url = self.driver.current_url

            if '?' in current_url:
                separator = "&"
            else:
                separator = "?"

            price_params = f"{separator}_udlo={self.min_price}&_udhi={self.max_price}&_sop=12"

            if "_udlo" not in current_url:
                filtered_url = current_url + price_params
                print(f"🔄 套用價格篩選...")
                self.driver.get(filtered_url)
                time.sleep(3)
                print("✓ 價格篩選已套用")
            else:
                print("✓ 頁面已有價格篩選")

        except Exception as e:
            print(f"⚠️  價格篩選失敗: {str(e)}")

    def scrape_results(self, max_items=20):
        """爬取商品結果 """

        print("\n" + "=" * 80)
        print("📍 步驟 5: 爬取商品資料（eBay 2025 新版）")
        print("=" * 80)

        try:
            print("⏳ 等待商品列表載入...")
            time.sleep(3)

            # 🔑 關鍵：只抓真正商品卡片
            items = self.driver.find_elements(By.CSS_SELECTOR, "li.s-card")

            if not items:
                print("❌ 找不到商品卡片 (li.s-card)")
                self.driver.save_screenshot("/mnt/user-data/outputs/error_no_items.png")
                return 0

            print(f"\n📦 找到 {len(items)} 個商品卡片")
            print(f"🎯 開始爬取前 {max_items} 個...\n")

            count = 0
            for idx, item in enumerate(items):
                if count >= max_items:
                    break

                    # DEBUG：看這個 item 實際包含什麼文字
                print(f"\n--- DEBUG ITEM #{idx} ---")
                print("DEBUG item text:", item.text[:200])

                laptop_info = self.extract_item_info_new(item, idx)

                if not laptop_info:
                    continue

                if not laptop_info.get("price"):
                    continue

                self.laptops_data.append(laptop_info)
                count += 1

                # 高亮（debug 用）
                try:
                    self.driver.execute_script(
                        "arguments[0].style.border='2px solid #00ff00';",
                        item
                    )
                    time.sleep(0.12)
                except:
                    pass

                print(
                    f"✓ [{count:2d}] "
                    f"{laptop_info['title'][:55]:<55} "
                    f"${laptop_info['price']:>7.2f}"
                )

            print(f"\n✅ 成功爬取 {count} 個商品!")
            return count

        except Exception as e:
            print(f"❌ 錯誤：{str(e)}")
            import traceback
            traceback.print_exc()
            return 0

    def extract_item_info_new(self, item, idx):
        try:
            text_lines = [line.strip() for line in item.text.splitlines() if line.strip()]

            if len(text_lines) < 3:
                return None

            # ======================
            # 📋 標題：第一行
            # ======================
            title = text_lines[0]

            if len(title) < 15:
                return None

            # ======================
            # 💰 價格：找第一個 $
            # ======================
            price = None
            for line in text_lines:
                match = re.search(r"\$([\d,]+(?:\.\d{1,2})?)", line)
                if match:
                    price = float(match.group(1).replace(",", ""))
                    break

            if price is None:
                return None

            # ======================
            # 🔗 連結
            # ======================
            link = None
            try:
                link = item.find_element(
                    By.CSS_SELECTOR, "a[href*='/itm/']"
                ).get_attribute("href")
            except:
                link = None

            # ======================
            # 🚚 運費（可選）
            # ======================
            shipping = "N/A"
            for line in text_lines:
                if "delivery" in line.lower() or "shipping" in line.lower():
                    shipping = line
                    break

            # ======================
            # 📍 位置（可選）
            # ======================
            location = "N\A"
            for line in text_lines:
                if "located in" in line.lower():
                    location = line.replace("Located in", "").strip()
                    break

            return {
                "idx": idx,
                "title": title,
                "price": price,
                "shipping": shipping,
                "location": location,
                "link": link,
                "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            }

        except Exception:
            return None


    def save_to_excel(self, filename="ebay_laptops_2025.xlsx"):
        """儲存到Excel"""
        if not self.laptops_data:
            print("⚠️  沒有資料可以儲存!")
            return

        df = pd.DataFrame(self.laptops_data)

        # 過濾無效資料
        df = df[df['title'].notna() & df['price'].notna()]
        df = df.sort_values('price', ignore_index=True)

        columns = ['title', 'price', 'shipping', 'location', 'link', 'scraped_at']
        df = df[columns]

        output_path = f"C:\\Users\evan8\OneDrive\桌面\Ebay_Laptop_AutoSearch/{filename}"
        df.to_excel(output_path, index=False, sheet_name='Gaming Laptops')

        print(f"\n✓ 資料已儲存到: {output_path}")
        print(f"  📊 共 {len(df)} 筆資料")

        if not df['price'].isna().all() and len(df) > 0:
            print(f"\n💰 價格統計:")
            print(f"   最低價: ${df['price'].min():.2f}")
            print(f"   最高價: ${df['price'].max():.2f}")
            print(f"   平均價: ${df['price'].mean():.2f}")

        return output_path

    def close(self):
        """關閉瀏覽器"""
        if hasattr(self, 'driver') and self.driver:
            print("\n⏳ 5秒後關閉瀏覽器...")
            time.sleep(5)
            self.driver.quit()
            print("🔚 瀏覽器已關閉")


def main():
    """主程式"""
    print("="*80)
    print("🎮 eBay Gaming Laptop Scraper - 2025更新版")
    print("   適配eBay最新網頁結構")
    print("="*80 + "\n")

    MIN_PRICE = 300
    MAX_PRICE = 1500
    MAX_ITEMS = 50
    KEYWORD = "gaming laptop"
    LOCATION = "AU"

    HEADLESS = False

    print(f"🔍 搜尋: {KEYWORD}")
    print(f"💰 價格: ${MIN_PRICE} - ${MAX_PRICE}")
    print(f"📦 數量: 最多 {MAX_ITEMS} 個\n")

    scraper = EbayLaptopScraper2025(
        min_price=MIN_PRICE,
        max_price=MAX_PRICE,
        location= LOCATION,
        headless=HEADLESS
    )

    try:
        scraper.search_laptops(keyword=KEYWORD)
        count = scraper.scrape_results(max_items=MAX_ITEMS)

        if count > 0:
            scraper.save_to_excel(
                filename=f"ebay_2026_{MIN_PRICE}_{MAX_PRICE}.xlsx"
            )

        print(f"\n{'='*80}")
        print("✅ 完成!")
        print(f"{'='*80}")

    except KeyboardInterrupt:
        print("\n\n⚠️  程式被中斷")
    except Exception as e:
        print(f"\n❌ 錯誤: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        scraper.close()


if __name__ == "__main__":
    main()