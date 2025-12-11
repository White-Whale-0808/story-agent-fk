import requests
import os
import time
import random

class ImageGenerator:
    def __init__(self, output_dir='images'):
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        self.output_dir = output_dir

    def generate(self, prompt, page_num):
        """
        使用 Pollinations.ai (免費開源 API) 生成圖片
        """
        print(f"🎨 正在繪製第 {page_num} 頁的插圖 (使用 Pollinations)...")
        
        # 1. 處理 Prompt (加上一些風格詞，讓圖片比較像繪本)
        # seed 參數是用來增加隨機性，避免快取
        seed = int(time.time()) + random.randint(0, 1000)
        style = "children's book illustration, warm watercolor style, cute, high quality, vibrant colors"
        # 處理 prompt 中的空格，避免網址錯誤
        safe_prompt = f"{prompt}, {style}"
        
        # Pollinations 的 API 網址格式
        url = f"https://image.pollinations.ai/prompt/{safe_prompt}?seed={seed}&width=1024&height=768&nologo=true"

        try:
            # 2. 發送請求下載圖片
            response = requests.get(url, timeout=30)
            
            if response.status_code == 200:
                # 3. 存檔
                filename = f"page_{page_num}.png"
                filepath = os.path.join(self.output_dir, filename)
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                print(f"✅ 第 {page_num} 頁繪製完成！")
                return os.path.abspath(filepath)
            else:
                print(f"⚠️ 繪圖失敗，狀態碼: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ 繪圖發生錯誤: {e}")
            return None