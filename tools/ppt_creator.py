from pptx import Presentation
from pptx.util import Inches, Pt
import os

class PPTCreator:
    def create_slides(self, story_data, output_filename="output/story.pptx"):
        print("📊 正在排版簡報...")
        
        # 建立一個空白簡報
        prs = Presentation()

        for page in story_data:
            # 使用「只有標題」的版型 (Layout index 5)
            slide = prs.slides.add_slide(prs.slide_layouts[5])
            
            # 1. 設定文字 (放在標題區)
            title = slide.shapes.title
            title.text = page['text']
            
            # 調整文字大小 (稍微美化一下)
            for paragraph in title.text_frame.paragraphs:
                paragraph.font.size = Pt(28)

            # 2. 插入圖片
            # 這裡我們讀取傳進來的圖片路徑
            img_path = page.get('image_path', 'images/default.png')
            
            # 如果圖片存在才插入
            if os.path.exists(img_path):
                # 放在簡報中間下面一點的位置
                slide.shapes.add_picture(img_path, Inches(1), Inches(2.5), height=Inches(4))
            else:
                print(f"⚠️ 找不到圖片: {img_path}")

        # 存檔
        prs.save(output_filename)
        return output_filename