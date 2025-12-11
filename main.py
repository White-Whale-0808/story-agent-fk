import os
from dotenv import load_dotenv
from agents.script_writer import ScriptWriter
from tools.ppt_creator import PPTCreator
# 👇 關鍵：一定要引入繪圖工具
from tools.image_gen import ImageGenerator 

# 1. 載入環境變數
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ 錯誤：找不到 API Key，請檢查 .env 檔案")
    exit()

# 2. 初始化 Agent 和工具
writer = ScriptWriter(api_key)
# 初始化繪圖工具 (如果這行報錯，代表 image_gen.py 有問題)
painter = ImageGenerator() 
publisher = PPTCreator()

# 3. 程式開始
def main():
    print("===歡迎使用故事生成 Agent (ADK Demo)===")
    topic = input("請輸入你想看的故事主題 (例如: 住在森林裡的貪吃小熊): ")

    if not topic:
        print("未輸入主題，程式結束。")
        return

    # --- Phase 1: 寫劇本 (Gemini) ---
    story_json = writer.generate_story(topic)
    
    if not story_json:
        print("❌ 故事生成失敗。")
        return

    print(f"✅ 劇本完成！共 {len(story_json)} 頁。")

    # --- Phase 2: AI 自動繪圖 (原本被跳過的部分) ---
    print("\n--- 開始進入 AI 繪圖階段 ---")
    
    # 取得預設圖片路徑 (當作備案)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    default_img_path = os.path.join(base_dir, 'images', 'default.png')

    for page in story_json:
        prompt = page.get('image_prompt', 'cute animal')
        page_num = page.get('page', 1)
        
        # 呼叫繪圖工具
        # 這會去執行 tools/image_gen.py 裡的 generate 函式
        generated_path = painter.generate(prompt, page_num)
        
        # 如果生成成功就用新圖，失敗就用預設圖
        if generated_path:
            page['image_path'] = generated_path
        else:
            print(f"⚠️ 第 {page_num} 頁使用預設圖片")
            page['image_path'] = default_img_path
            
    print("✅ 所有插圖繪製完成！")

    # --- Phase 3: 製作簡報 (python-pptx) ---
    print("\n📊 正在排版簡報...")
    final_path = publisher.create_slides(story_json)
    
    print(f"\n🎉 大功告成！簡報已儲存為: {os.path.abspath(final_path)}")

if __name__ == "__main__":
    main()