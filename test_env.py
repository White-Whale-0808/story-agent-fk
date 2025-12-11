try:
    import google.generativeai
    from pptx import Presentation
    from dotenv import load_dotenv
    print("✅ 環境設定成功！所有套件都能正常讀取。")
except ImportError as e:
    print(f"❌ 環境設定失敗，找不到套件: {e}")