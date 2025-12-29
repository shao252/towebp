import os,sys
from PIL import Image
SUPPORTED_EXTENSIONS = {'.jpg','.jpeg','.png','.bmp','.tiff'}
def convert_to_webp(input_path, target_quality=80):
    try:
        if not os.path.exists(input_path):
            return False,"错误:找不到该文件。"
        
        ext = os.path.splitext(input_path)[1].lower()
        if ext not in SUPPORTED_EXTENSIONS:
            return False,f"错误:暂不支持{ext}格式。"
        
        if os.path.getsize(input_path) == 0:
            return False,"错误:文件大小为0,可能是损坏的文件。"
        
        file_dir = os.path.dirname(input_path)
        file_name = os.path.basename(input_path)
        name_without_ext = os.path.splitext(file_name)[0]
        output_path = os.path.join(file_dir,f"{name_without_ext}.webp")
        
        with Image.open(input_path) as img:
            img = img.convert("RGBA")
            img.save(output_path, "webp", quality=target_quality)
        return True,output_path
    except Exception as e:
        return False,f"处理失败：{str(e)}"

                