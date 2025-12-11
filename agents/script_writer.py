import google.generativeai as genai
import json
import os

class ScriptWriter:
    def __init__(self, api_key):
        genai.configure(api_key=api_key)
        # 使用 Gemini 1.5 Flash，速度快且免費額度高
        self.model = genai.GenerativeModel('gemini-2.5-flash',
            # 強制讓 AI 輸出 JSON 格式，方便程式讀取
            generation_config={"response_mime_type": "application/json"}
        )

    def generate_story(self, topic):
        print(f"🤖 編劇正在構思關於「{topic}」的故事...")
        
        prompt = f"""
        你是一個兒童繪本作家。請根據主題「{topic}」寫一個 3 頁的故事。
        
        請嚴格輸出為 JSON 列表格式，包含以下欄位：
        - page: 頁碼 (數字)
        - text: 故事內容 (中文，約 30-50 字)
        - image_prompt: 繪圖提示詞 (英文，描述畫面細節，風格為 warm watercolor illustration)

        範例格式：
        [
            {{"page": 1, "text": "...", "image_prompt": "..."}},
            {{"page": 2, "text": "...", "image_prompt": "..."}}
        ]
        """
        
        try:
            response = self.model.generate_content(prompt)
            # 將回傳的 JSON 字串轉為 Python 列表
            return json.loads(response.text)
        except Exception as e:
            print(f"❌ 編劇出錯了: {e}")
            return []