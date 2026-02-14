# import re
# from docx import Document
# from pathlib import Path

# # ====== 配置 ======
# input_file = r"C:\Users\86135\Downloads\Chapter1_sample.docx"
# output_base = Path(r"C:\Users\86135\Downloads")

# # ====== 1. 读取文档（所有内容在第一个段落） ======
# doc = Document(input_file)
# raw_text = doc.paragraphs[0].text  # 只取第一个段落

# print(f"📄 原始文本长度：{len(raw_text)} 字符")

# # ====== 2. 按行切割 ======
# lines = raw_text.split('\n')
# print(f"📊 切割后行数：{len(lines)} 行")

# # ====== 3. 智能重组段落 ======
# # 逻辑：
# # - 空行 → 段落分隔符
# # - 连续非空行 → 合并成一个段落

# paragraphs = []
# current_para = []

# for line in lines:
#     line = line.strip()
    
#     if line:  # 非空行
#         current_para.append(line)
#     else:  # 空行，结束当前段落
#         if current_para:
#             # 合并当前段落
#             para_text = ' '.join(current_para)
#             paragraphs.append(para_text)
#             current_para = []

# # 处理最后一个段落
# if current_para:
#     para_text = ' '.join(current_para)
#     paragraphs.append(para_text)

# print(f"📦 重组后段落数：{len(paragraphs)} 个")

# # ====== 4. 清理和过滤 ======
# cleaned = []

# for para in paragraphs:
#     # 清理多余空格
#     para = re.sub(r'\s+', ' ', para).strip()
    
#     # 跳过纯页码
#     if re.match(r'^\d+$', para):
#         continue
    
#     # 跳过引号开头的奇怪格式（如 "'1"）
#     if re.match(r"^['\"]?\d+['\"]?$", para):
#         continue
    
#     cleaned.append(para)

# print(f"✅ 清理后段落数：{len(cleaned)} 个")

# # ====== 5. 转换为 Markdown ======
# markdown_lines = []

# for para in cleaned:
#     # 识别标题：1.1 Introduction 或 1.2.1 Historical context
#     heading_match = re.match(r'^(\d+(?:\.\d+)+)\s+(.+)$', para)
    
#     if heading_match:
#         number, title = heading_match.groups()
        
#         # 计算层级
#         # 1.1 → 1个点 → # (Level 1)
#         # 1.2.1 → 2个点 → ## (Level 2)
#         # 1.2.1.1 → 3个点 → ### (Level 3)
#         level = number.count('.')
        
#         markdown_lines.append(f"{'#' * level} {number} {title}")
#     else:
#         # 普通段落
#         markdown_lines.append(para)

# # ====== 6. 输出 ======
# version = input("第几次尝试？ ")
# output_path = output_base / f"Chapter1_final_v{version}.md"

# with open(output_path, "w", encoding="utf-8") as f:
#     f.write("\n\n".join(markdown_lines))

# # ====== 7. 统计报告 ======
# num_headings = sum(1 for line in markdown_lines if line.startswith('#'))
# num_paragraphs = len(markdown_lines) - num_headings

# print(f"\n{'='*70}")
# print(f"✅ 处理完成！")
# print(f"{'='*70}")
# print(f"📄 输入：{input_file}")
# print(f"📄 输出：{output_path}")
# print(f"\n📊 统计：")
# print(f"   • 原始字符数：{len(raw_text):,}")
# print(f"   • 原始行数：{len(lines):,}")
# print(f"   • 重组段落数：{len(paragraphs)}")
# print(f"   • 清理后段落数：{len(cleaned)}")
# print(f"   • 标题数：{num_headings}")
# print(f"   • 普通段落数：{num_paragraphs}")
# print(f"{'='*70}\n")

# # ====== 8. 预览 ======
# print("📋 前 20 行预览：")
# print("-" * 70)
# for i, line in enumerate(markdown_lines[:20], 1):
#     # 截断过长行
#     preview = line[:65] + "..." if len(line) > 65 else line
#     marker = "📌" if line.startswith('#') else "  "
#     print(f"{marker} {i:2d}. {preview}")
# print("-" * 70)

# # ====== 9. 显示标题结构 ======
# print("\n📚 标题结构：")
# print("-" * 70)
# heading_count = 0
# for line in markdown_lines:
#     if line.startswith('#'):
#         heading_count += 1
#         if heading_count <= 15:  # 只显示前15个标题
#             print(line)
# if heading_count > 15:
#     print(f"... 还有 {heading_count - 15} 个标题")
# print("-" * 70)




# zong wen jian 



# from docx import Document

# # ====== 配置 ======
# input_file = r"c:\Users\86135\Downloads\pil_all.docx"

# # ====== 读取 ======
# doc = Document(input_file)
# raw_text = doc.paragraphs[0].text

# print(f"{'='*70}")
# print("🔬 深度字符分析")
# print(f"{'='*70}\n")

# # ====== 1. 前200个字符的详细信息 ======
# print("📋 前 200 个字符：")
# print("-" * 70)
# sample = raw_text[:200]
# print(repr(sample))  # 显示转义字符
# print("-" * 70)
# print()

# # ====== 2. 字符编码分析 ======
# print("🔍 换行符检测：")
# print("-" * 70)

# # 检查各种可能的换行符
# newline_types = {
#     '\\n (真换行)': '\n',
#     '\\r (回车)': '\r',
#     '\\r\\n (Windows)': '\r\n',
#     '字符串\\\\n': '\\n',  # 转义的 \n
#     'Unicode换行': '\u2028',
#     'Unicode段落': '\u2029',
# }

# for name, char in newline_types.items():
#     count = raw_text.count(char)
#     if count > 0:
#         print(f"✓ {name}: {count} 个")
#         # 显示第一个出现的位置
#         pos = raw_text.find(char)
#         context = raw_text[max(0, pos-20):pos+20]
#         print(f"  首次出现在位置 {pos}: {repr(context)}")
#         print()

# # ====== 3. 尝试不同的分割方法 ======
# print("\n🔧 尝试不同分割方法：")
# print("-" * 70)

# # 方法1: 按真正的换行符
# lines1 = raw_text.split('\n')
# print(f"方法1 - split('\\n'):  {len(lines1)} 行")

# # 方法2: 按字符串 '\n'
# lines2 = raw_text.split('\\n')
# print(f"方法2 - split('\\\\n'): {len(lines2)} 行")

# # 方法3: 按 \r\n
# lines3 = raw_text.split('\r\n')
# print(f"方法3 - split('\\r\\n'): {len(lines3)} 行")

# # 方法4: 按 \r
# lines4 = raw_text.split('\r')
# print(f"方法4 - split('\\r'):  {len(lines4)} 行")

# print()

# # ====== 4. 显示哪种方法最有效 ======
# results = [
#     ('split(\'\\n\')', lines1),
#     ('split(\'\\\\n\')', lines2),
#     ('split(\'\\r\\n\')', lines3),
#     ('split(\'\\r\')', lines4),
# ]

# # 找出分割最多的方法
# best_method, best_lines = max(results, key=lambda x: len(x[1]))

# if len(best_lines) > 1:
#     print(f"✅ 最佳方法：{best_method}")
#     print(f"   分割成 {len(best_lines)} 行")
#     print()
#     print("前 10 行示例：")
#     print("-" * 70)
#     for i, line in enumerate(best_lines[:10], 1):
#         preview = line[:60].strip()
#         print(f"{i:2d}. {repr(preview)}")
#     print("-" * 70)
# else:
#     print("❌ 所有方法都无法分割文本！")
#     print()
#     print("📝 建议：")
#     print("   1. 检查原始 Word 文件是否正常")
#     print("   2. 尝试另存为新文件")
#     print("   3. 或者直接复制文本到 .txt 文件")

# print(f"\n{'='*70}")

from docx import Document
import re

# ====== 配置 ======
input_file = r"c:\Users\86135\Downloads\pil_all.docx"

# ====== 读取文档 ======
doc = Document(input_file)

print(f"\n{'='*70}")
print(f"📄 文档深度诊断：pil_all.docx")
print(f"{'='*70}\n")

# ====== 1. 基本信息 ======
print(f"📊 基本信息：")
print(f"   • 段落总数：{len(doc.paragraphs)}")
print(f"   • 表格总数：{len(doc.tables)}")
print()

# ====== 2. 前10个段落详情 ======
print(f"{'='*70}")
print("📋 前 10 个段落详情：")
print(f"{'='*70}\n")

for i, p in enumerate(doc.paragraphs[:10], 1):
    text = p.text
    style = p.style.name if p.style else "无样式"
    
    display_text = text[:80] + "..." if len(text) > 80 else text
    display_text = display_text.replace('\n', '\\n')
    
    print(f"段落 {i:2d}:")
    print(f"  样式：{style}")
    print(f"  长度：{len(text):,} 字符")
    print(f"  内容：{repr(display_text)}")
    print()

# ====== 3. 段落长度分布 ======
print(f"{'='*70}")
print("📊 段落长度分布：")
print(f"{'='*70}\n")

lengths = [len(p.text) for p in doc.paragraphs]
if lengths:
    print(f"   • 最短段落：{min(lengths)} 字符")
    print(f"   • 最长段落：{max(lengths):,} 字符")
    print(f"   • 平均长度：{sum(lengths)//len(lengths):,} 字符")
    print()
    
    # 分类统计
    empty = sum(1 for l in lengths if l == 0)
    short = sum(1 for l in lengths if 0 < l < 50)
    medium = sum(1 for l in lengths if 50 <= l < 500)
    long_para = sum(1 for l in lengths if 500 <= l < 10000)
    super_long = sum(1 for l in lengths if l >= 10000)
    
    print(f"   • 空段落（0字符）：{empty}")
    print(f"   • 短段落（1-50）：{short}")
    print(f"   • 中等段落（50-500）：{medium}")
    print(f"   • 长段落（500-10k）：{long_para}")
    print(f"   • 超长段落（>10k）：{super_long}")
    print()

# ====== 4. 检查换行符类型 ======
print(f"{'='*70}")
print("🔍 换行符检测：")
print(f"{'='*70}\n")

all_text = "\n".join([p.text for p in doc.paragraphs])

tests = {
    '真换行符 \\n': '\n',
    '转义字符串 \\\\n': '\\n',
    '回车符 \\r': '\r',
    'Windows换行 \\r\\n': '\r\n',
}

for name, char in tests.items():
    count = all_text.count(char)
    if count > 0:
        print(f"✓ {name}: {count} 个")

# ====== 5. 检查表格内容 ======
if doc.tables:
    print(f"\n{'='*70}")
    print("📊 表格内容：")
    print(f"{'='*70}\n")
    
    for i, table in enumerate(doc.tables[:3], 1):
        print(f"表格 {i}:")
        print(f"  行数：{len(table.rows)}")
        print(f"  列数：{len(table.columns)}")
        
        # 显示前3行
        for row_idx, row in enumerate(table.rows[:3], 1):
            cells = [cell.text[:30].strip() for cell in row.cells]
            print(f"    行 {row_idx}: {cells}")
        print()

# ====== 6. 建议 ======
print(f"\n{'='*70}")
print("💡 处理建议：")
print(f"{'='*70}\n")

if max(lengths) > 10000:
    print("✓ 检测到超长段落，使用类型A处理（单段落模式）")
    print("  建议使用：regulate_universal.py")
elif len([l for l in lengths if l > 0]) > 50:
    print("✓ 检测到多个段落，使用类型B处理（多段落模式）")
    print("  建议使用：regulate_universal.py")
elif len(doc.tables) > 0:
    print("⚠️ 内容可能在表格中")
    print("  需要特殊处理表格内容")
else:
    print("❓ 无法确定文档类型")
    print("  请手动检查Word文档")

print(f"\n{'='*70}\n")