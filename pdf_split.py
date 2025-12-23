# pip install pymupdf
import fitz  # 导入PyMuPDF库，别名fitz是惯例
import os    # 用于处理文件路径（可选，方便管理输出）

# ===================== 配置参数（根据需求修改）=====================
input_pdf_path = "emfa2-中文.pdf"  # 原始PDF文件的路径（替换为你的文件路径）
output_pdf_path = "第八章_异常检测与孤立森林.pdf"  # 拆分后新PDF的保存路径
start_page = 189  # 起始页码（要拆分的第一页）
end_page = 213    # 结束页码（要拆分的最后一页）

# ===================== 核心拆分逻辑 =====================
def split_pdf_by_pages(input_path, output_path, start, end):
    # 1. 打开原始PDF文档
    # fitz.open()会返回一个PDF文档对象，包含所有页面
    with fitz.open(input_path) as doc:
        # 2. 检查页码是否合法（避免超出PDF总页数）
        total_pages = len(doc)
        if start < 1 or end > total_pages or start > end:
            raise ValueError(f"页码不合法！PDF总页数为{total_pages}，请检查起始/结束页码。")
        
        # 3. 创建新的空白PDF文档
        new_doc = fitz.open()
        
        # 4. 将指定页码范围的页面插入到新文档中
        # 注意：PyMuPDF的页码是**0索引**（即第1页对应索引0，第189页对应索引188）
        # insert_pdf参数：from_page（起始索引），to_page（结束索引，包含）
        new_doc.insert_pdf(
            doc,
            from_page=start - 1,  # 转换为0索引
            to_page=end - 1       # 转换为0索引
        )
        
        # 5. 保存新的PDF文件
        new_doc.save(output_path)
        # 6. 关闭新文档（释放资源，with语句会自动关闭原始文档）
        new_doc.close()
        
        print(f"拆分成功！新PDF已保存至：{os.path.abspath(output_path)}")

# ===================== 执行拆分 =====================
if __name__ == "__main__":
    # 检查原始文件是否存在
    if not os.path.exists(input_pdf_path):
        print(f"错误：未找到文件 {input_pdf_path}，请检查文件路径。")
    else:
        try:
            split_pdf_by_pages(input_pdf_path, output_pdf_path, start_page, end_page)
        except Exception as e:
            print(f"拆分失败：{str(e)}")
