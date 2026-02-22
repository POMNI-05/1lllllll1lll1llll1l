"""
上传 Markdown 章节到 Google Docs - 修复版

修复了索引计算错误的问题
"""

import os
import re
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import time

# Google API 权限范围
SCOPES = ['https://www.googleapis.com/auth/documents']

# 配置
CHAPTERS_DIR = Path(r"/Users/am/Downloads/PIL_Chapters")
DOCUMENT_ID = "15zlTTawHQXO-5EoYfFxJbJifKMj9jGTUL9Db8wcM7YA"

def get_credentials():
    """获取 Google API 认证"""
    creds = None
    
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    
    return creds

def get_document_end_index(service, document_id):
    """获取文档当前的结束索引（实时）"""
    doc = service.documents().get(documentId=document_id).execute()
    content = doc.get('body').get('content')
    # 最后一个元素的 endIndex - 1 是实际可插入的位置
    return content[-1].get('endIndex') - 1

def parse_markdown(md_file):
    """解析 Markdown 文件"""
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    elements = []
    
    for block in content.split('\n\n'):
        block = block.strip()
        if not block:
            continue
        
        # 识别 Markdown 标题
        heading_match = re.match(r'^(#{1,6})\s+(.+)$', block)
        
        if heading_match:
            level = len(heading_match.group(1))
            text = heading_match.group(2)
            
            elements.append({
                'type': f'heading{level}',
                'text': text
            })
        else:
            elements.append({
                'type': 'paragraph',
                'text': block
            })
    
    return elements

def upload_chapter(service, document_id, md_file, chapter_name):
    """上传单个章节 - 修复版"""
    
    print(f"\n📄 处理：{md_file.name}")
    
    # 解析 Markdown
    elements = parse_markdown(md_file)
    print(f"   • 解析出 {len(elements)} 个元素")
    
    # 获取当前文档末尾位置
    print(f"   • 获取文档当前位置...")
    end_index = get_document_end_index(service, document_id)
    print(f"   • 当前结束索引：{end_index}")
    
    # 创建章节标题和分页符
    print(f"   • 创建标签页：{chapter_name}")
    
    requests = [
        # 1. 插入分页符
        {
            'insertPageBreak': {
                'location': {'index': end_index}
            }
        },
        # 2. 插入章节标题
        {
            'insertText': {
                'location': {'index': end_index + 1},
                'text': f'\n{chapter_name}\n\n'
            }
        },
        # 3. 设置标题样式为 TITLE
        {
            'updateParagraphStyle': {
                'range': {
                    'startIndex': end_index + 1,
                    'endIndex': end_index + len(chapter_name) + 3
                },
                'paragraphStyle': {
                    'namedStyleType': 'TITLE'
                },
                'fields': 'namedStyleType'
            }
        }
    ]
    
    try:
        service.documents().batchUpdate(
            documentId=document_id,
            body={'requests': requests}
        ).execute()
    except HttpError as error:
        print(f"   ❌ 创建标签页失败：{error}")
        return False
    
    # 等待一下，让 Google 处理完
    time.sleep(0.5)
    
    # 重新获取文档末尾位置
    current_index = get_document_end_index(service, document_id)
    
    # 插入章节内容
    print(f"   • 开始插入内容...")
    
    # 分批处理，避免一次请求太多
    batch_size = 100  # 减小批次大小，更稳定
    total_batches = (len(elements) - 1) // batch_size + 1
    
    for i in range(0, len(elements), batch_size):
        batch_elements = elements[i:i + batch_size]
        
        # 重新获取当前位置
        current_index = get_document_end_index(service, document_id)
        
        # 为这批元素生成请求
        batch_requests = []
        
        for element in batch_elements:
            text = element['text'] + '\n'
            
            # 插入文本
            batch_requests.append({
                'insertText': {
                    'location': {'index': current_index},
                    'text': text
                }
            })
            
            # 应用样式
            style = element['type']
            if style.startswith('heading'):
                level = int(style.replace('heading', ''))
                named_style = f'HEADING_{level}'
            else:
                named_style = 'NORMAL_TEXT'
            
            batch_requests.append({
                'updateParagraphStyle': {
                    'range': {
                        'startIndex': current_index,
                        'endIndex': current_index + len(text)
                    },
                    'paragraphStyle': {
                        'namedStyleType': named_style
                    },
                    'fields': 'namedStyleType'
                }
            })
            
            current_index += len(text)
        
        # 执行这一批
        try:
            service.documents().batchUpdate(
                documentId=document_id,
                body={'requests': batch_requests}
            ).execute()
            print(f"   • 上传批次 {i//batch_size + 1}/{total_batches}")
            
            # 每批之间等待一下
            time.sleep(0.3)
            
        except HttpError as error:
            print(f"   ❌ 批次 {i//batch_size + 1} 失败：{error}")
            return False
    
    print(f"   ✓ 完成！")
    return True

def main():
    print(f"\n{'='*70}")
    print("📚 上传 PIL 章节到 Google Docs - 修复版")
    print(f"{'='*70}\n")
    
    # 检查目录
    if not CHAPTERS_DIR.exists():
        print(f"❌ 错误：找不到目录 {CHAPTERS_DIR}")
        return
    
    # 获取所有 Markdown 文件
    md_files = sorted(CHAPTERS_DIR.glob("Chapter_*.md"))
    print(f"📁 找到 {len(md_files)} 个章节文件\n")
    
    if not md_files:
        print("❌ 没有找到任何 Markdown 文件")
        return
    
    # 认证
    print("🔐 Google API 认证中...")
    try:
        creds = get_credentials()
        service = build('docs', 'v1', credentials=creds)
        print("✓ 认证成功\n")
    except Exception as e:
        print(f"❌ 认证失败：{e}")
        return
    
    # 确认操作
    print(f"📄 目标文档：https://docs.google.com/document/d/{DOCUMENT_ID}/edit")
    
    # 询问从哪个章节开始
    print(f"\n上次上传到 Chapter 12")
    start_from = input("从哪个章节开始？(输入数字，如 13，或按回车从头开始): ").strip()
    
    if start_from:
        try:
            start_num = int(start_from)
            md_files = [f for f in md_files if int(re.search(r'Chapter_(\d+)', f.name).group(1)) >= start_num]
            print(f"✓ 将上传从 Chapter {start_num} 开始的 {len(md_files)} 个章节")
        except:
            print("输入无效，将上传所有章节")
    
    confirm = input("\n继续？(y/n): ")
    
    if confirm.lower() != 'y':
        print("❌ 已取消")
        return
    
    # 上传每个章节
    print(f"\n{'='*70}")
    print("开始上传...")
    print(f"{'='*70}")
    
    success_count = 0
    
    for md_file in md_files:
        # 提取章节名称
        match = re.match(r'Chapter_(\d+)_(.+)\.md', md_file.name)
        if match:
            chapter_num = match.group(1)
            chapter_name = f"Chapter {chapter_num}"
        else:
            chapter_name = md_file.stem
        
        if upload_chapter(service, DOCUMENT_ID, md_file, chapter_name):
            success_count += 1
        else:
            print(f"\n⚠️  Chapter {chapter_num} 上传失败，是否继续？")
            cont = input("继续？(y/n): ")
            if cont.lower() != 'y':
                break
    
    # 总结
    print(f"\n{'='*70}")
    print(f"✅ 完成！")
    print(f"{'='*70}")
    print(f"成功上传：{success_count}/{len(md_files)} 章节")
    print(f"\n查看文档：https://docs.google.com/document/d/{DOCUMENT_ID}/edit")
    print(f"{'='*70}\n")

if __name__ == '__main__':
    main()