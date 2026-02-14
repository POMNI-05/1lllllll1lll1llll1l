import re
from docx import Document
from pathlib import Path

# ====== 配置 ======
input_file = r"c:\Users\86135\Downloads\pil_all.docx"
output_base = Path(r"C:\Users\86135\Downloads")

# ====== 1. 读取文档 ======
doc = Document(input_file)
raw_text = doc.paragraphs[0].text

print(f"📄 原始文本长度：{len(raw_text):,} 字符")

# ====== 2. 按 \\n 切割（注意是双反斜杠） ======
lines = raw_text.split('\\n')  # 这是关键！
print(f"📊 切割后行数：{len(lines):,} 行")

# ====== 3. 去掉开头的单引号 ======
# 第一行可能是 "'1"，去掉开头的引号
if lines[0].startswith("'"):
    lines[0] = lines[0][1:]

# ====== 4. 智能重组段落 ======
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

# 处理最后一个段落
if current_para:
    para_text = ' '.join(current_para)
    paragraphs.append(para_text)

print(f"📦 重组后段落数：{len(paragraphs)} 个")

# ====== 5. 清理和过滤 ======
cleaned = []

for para in paragraphs:
    # 清理多余空格
    para = re.sub(r'\s+', ' ', para).strip()
    
    # 跳过纯页码
    if re.match(r'^\d+$', para):
        continue
    
    cleaned.append(para)

print(f"✅ 清理后段落数：{len(cleaned)} 个")

# ====== 6. 转换为 Markdown ======
markdown_lines = []

for para in cleaned:
    # 识别标题：1.1 Introduction 或 1.2.1 Historical context
    heading_match = re.match(r'^(\d+(?:\.\d+)+)\s+(.+)$', para)
    
    if heading_match:
        number, title = heading_match.groups()
        
        # 计算层级
        # 1.1 → 1个点 → # (Level 1)
        # 1.2.1 → 2个点 → ## (Level 2)
        # 1.2.1.1 → 3个点 → ### (Level 3)
        level = number.count('.')
        
        markdown_lines.append(f"{'#' * level} {number} {title}")
    else:
        # 普通段落
        markdown_lines.append(para)

# ====== 7. 输出 ======
version = input("第几次尝试？ ")
output_path = output_base / f"pil_v{version}.md"

with open(output_path, "w", encoding="utf-8") as f:
    f.write("\n\n".join(markdown_lines))

# ====== 8. 统计报告 ======
num_headings = sum(1 for line in markdown_lines if line.startswith('#'))
num_paragraphs = len(markdown_lines) - num_headings

print(f"\n{'='*70}")
print(f"✅ 处理完成！")
print(f"{'='*70}")
print(f"📄 输入：{input_file}")
print(f"📄 输出：{output_path}")
print(f"\n📊 统计：")
print(f"   • 原始字符数：{len(raw_text):,}")
print(f"   • 原始行数：{len(lines):,}")
print(f"   • 重组段落数：{len(paragraphs)}")
print(f"   • 清理后段落数：{len(cleaned)}")
print(f"   • Markdown总行数：{len(markdown_lines)}")
print(f"   • 标题数：{num_headings}")
print(f"   • 普通段落数：{num_paragraphs}")
print(f"{'='*70}\n")

# ====== 9. 预览前20行 ======
print("📋 前 20 行预览：")
print("-" * 70)
for i, line in enumerate(markdown_lines[:20], 1):
    preview = line[:65] + "..." if len(line) > 65 else line
    marker = "📌" if line.startswith('#') else "  "
    print(f"{marker} {i:2d}. {preview}")
print("-" * 70)

# ====== 10. 显示标题结构 ======
print("\n📚 文档标题结构：")
print("-" * 70)
headings = [line for line in markdown_lines if line.startswith('#')]
for i, heading in enumerate(headings[:20], 1):
    print(f"{i:2d}. {heading}")
if len(headings) > 20:
    print(f"... 还有 {len(headings) - 20} 个标题")
print("-" * 70)

print(f"\n🎉 大功告成！文件已保存到：")
print(f"   {output_path}")