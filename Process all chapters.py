import re
from docx import Document
from pathlib import Path

# ====== 配置 ======
input_file = r"c:\Users\86135\Downloads\pil_all.docx"
output_base = Path(r"C:\Users\86135\Downloads\PIL_Chapters")

# 创建输出目录
output_base.mkdir(exist_ok=True)

# ====== 1. 读取文档 ======
doc = Document(input_file)

print(f"\n{'='*70}")
print(f"📄 处理多章节文档：pil_all.docx")
print(f"{'='*70}\n")
print(f"📊 段落总数：{len(doc.paragraphs)}")

# ====== 2. 提取章节 ======
chapters = []

for i in range(len(doc.paragraphs)):
    para = doc.paragraphs[i]
    
    # 偶数索引（1, 3, 5...）的段落是内容
    if i % 2 == 1 and len(para.text) > 1000:  # 只处理长段落
        # 标题在前一个段落
        title = doc.paragraphs[i-1].text if i > 0 else f"Chapter_{i//2 + 1}"
        
        chapters.append({
            'index': i // 2 + 1,
            'title': title,
            'content': para.text
        })

print(f"✓ 找到 {len(chapters)} 个章节\n")

# ====== 3. 处理每个章节 ======
def process_chapter(content):
    """处理单个章节的内容"""
    
    # 按 \\n 切割
    lines = content.split('\\n')
    
    # 去掉开头的引号
    if lines and lines[0].startswith("'"):
        lines[0] = lines[0][1:]
    
    # 重组段落
    paragraphs = []
    current_para = []
    
    for line in lines:
        line = line.strip()
        
        if line:  # 非空行
            current_para.append(line)
        else:  # 空行 = 段落分隔
            if current_para:
                para_text = ' '.join(current_para)
                paragraphs.append(para_text)
                current_para = []
    
    if current_para:
        para_text = ' '.join(current_para)
        paragraphs.append(para_text)
    
    # 清理和过滤
    cleaned = []
    for para in paragraphs:
        para = re.sub(r'\s+', ' ', para).strip()
        
        # 跳过纯页码
        if re.match(r'^\d+$', para):
            continue
        
        cleaned.append(para)
    
    # 转换为 Markdown
    markdown_lines = []
    for para in cleaned:
        # 识别标题
        heading_match = re.match(r'^(\d+(?:\.\d+)+)\s+(.+)$', para)
        
        if heading_match:
            number, title = heading_match.groups()
            level = number.count('.')
            markdown_lines.append(f"{'#' * level} {number} {title}")
        else:
            markdown_lines.append(para)
    
    return markdown_lines, len(cleaned), len([l for l in markdown_lines if l.startswith('#')])

# ====== 4. 处理并保存每个章节 ======
print("📝 处理章节：")
print("-" * 70)

total_stats = {
    'chapters': 0,
    'paragraphs': 0,
    'headings': 0
}

for chapter in chapters:
    idx = chapter['index']
    title = chapter['title']
    content = chapter['content']
    
    # 处理章节
    markdown_lines, para_count, heading_count = process_chapter(content)
    
    # 生成文件名
    safe_title = re.sub(r'[^\w\s-]', '', title).strip().replace(' ', '_')
    if not safe_title or safe_title == '1':
        safe_title = f"Chapter_{idx}"
    
    filename = f"Chapter_{idx:02d}_{safe_title}.md"
    output_path = output_base / filename
    
    # 保存文件
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(markdown_lines))
    
    # 统计
    total_stats['chapters'] += 1
    total_stats['paragraphs'] += para_count
    total_stats['headings'] += heading_count
    
    print(f"✓ [{idx:2d}] {filename[:50]:<50} ({para_count:3d} 段落, {heading_count:2d} 标题)")

print("-" * 70)

# ====== 5. 总结报告 ======
print(f"\n{'='*70}")
print(f"✅ 全部完成！")
print(f"{'='*70}")
print(f"📁 输出目录：{output_base}")
print(f"\n📊 总计：")
print(f"   • 处理章节数：{total_stats['chapters']}")
print(f"   • 总段落数：{total_stats['paragraphs']}")
print(f"   • 总标题数：{total_stats['headings']}")
print(f"{'='*70}\n")

# ====== 6. 列出生成的文件 ======
print("📂 生成的文件：")
print("-" * 70)
files = sorted(output_base.glob("*.md"))
for i, f in enumerate(files, 1):
    size = f.stat().st_size
    print(f"{i:2d}. {f.name} ({size:,} bytes)")
print("-" * 70)

print(f"\n🎉 所有章节已保存到：{output_base}")