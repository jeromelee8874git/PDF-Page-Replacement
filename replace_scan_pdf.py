import fitz  # PyMuPDF
import os

def replace_last_two_pages_with_scan(original_pdf_path, replacement_pdf_path, output_folder, output_filename="final_output.pdf"):
    # 确保输出目录存在
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    output_pdf_path = os.path.join(output_folder, output_filename)

    # 打开原 PDF
    orig_doc = fitz.open(original_pdf_path)
    rep_doc = fitz.open(replacement_pdf_path)

    # 获取原 PDF 页面尺寸
    ref_width, ref_height = orig_doc[0].rect.width, orig_doc[0].rect.height

    # 删除原 PDF 最后两页
    for _ in range(2):
        orig_doc.delete_page(-1)

    # 添加替换 PDF 前两页（扫描图像），调整尺寸
    for i in range(min(2, len(rep_doc))):
        img_page = rep_doc[i]
        # 将扫描图像绘制到新页面
        new_page = orig_doc.new_page(width=ref_width, height=ref_height)
        # 按比例缩放填满页面
        img_rect = img_page.rect
        scale_x = ref_width / img_rect.width
        scale_y = ref_height / img_rect.height
        scale = min(scale_x, scale_y)  # 保持比例，避免拉伸
        # 居中
        new_width = img_rect.width * scale
        new_height = img_rect.height * scale
        pos_x = (ref_width - new_width) / 2
        pos_y = (ref_height - new_height) / 2
        new_page.show_pdf_page(fitz.Rect(pos_x, pos_y, pos_x+new_width, pos_y+new_height), rep_doc, i)

    # 保存新 PDF
    orig_doc.save(output_pdf_path)
    orig_doc.close()
    rep_doc.close()
    print(f"替换完成，新 PDF 保存为: {output_pdf_path}")


if __name__ == "__main__":
    original_pdf = r"C:\Users\Lenovo\Desktop\original.pdf"
    replacement_pdf = r"C:\Users\Lenovo\Desktop\replacement.pdf"
    output_folder = r"C:\Users\Lenovo\Desktop"

    replace_last_two_pages_with_scan(original_pdf, replacement_pdf, output_folder)