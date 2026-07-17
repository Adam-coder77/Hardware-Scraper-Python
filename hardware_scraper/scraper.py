import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def scrape_hardware_prices(search_query):
    print(f"🔄 جاري البحث على: {search_query} ...")
    
    # إعدادات المتصفح باش يبان مستخدم حقيقي
    options = webdriver.ChromeOptions()
    options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36")
    # إذا بغيتي المتصفح ما يبانش، رجع هاد السطر (شيد الكومونتير)
    # options.add_argument("--headless") 
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    # رابط البحث ف eBay
    url = f"https://www.ebay.com/sch/i.html?_nkw={search_query.replace(' ', '+')}"
    
    try:
        driver.get(url)
        time.sleep(5) # انتظار باش الصفحة تحمل كاملة
        
        # تحويل كود الصفحة لـ BeautifulSoup
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        
        # استخراج العناصر
        items = soup.find_all('div', class_='s-item__info')
        
        results = []
        for item in items[1:6]: # كنبداو من 1 باش نتفاداو أول عنصر اللي غالبا كيكون إعلان
            title_element = item.find('div', class_='s-item__title')
            price_element = item.find('span', class_='s-item__price')
            
            if title_element and price_element:
                title = title_element.text.strip()
                price = price_element.text.strip()
                if "Shop on eBay" not in title:
                    results.append({'title': title, 'price': price})
        
        return results

    except Exception as e:
        print(f"❌ وقع خطأ: {e}")
        return []
    
    finally:
        driver.quit()

# تشغيل السكريبت
if __name__ == "__main__":
    products = scrape_hardware_prices("RTX 4060")
    
    if products:
        print("\n🚀 النتائج اللي لقينا:")
        for p in products:
            print(f"📦 {p['title']} ---> 💰 {p['price']}")
    else:
        print("\n⚠️ ما لقينا حتى نتيجة، تأكد من اتصالك بالإنترنت أو جرب تبدل كلمة البحث.")