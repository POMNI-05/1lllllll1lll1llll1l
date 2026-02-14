from playwright.sync_api import sync_playwright
import time
import os

# variables definition
no_log_link = "https://www.cambridge.org/highereducation/books/public-international-law/676710E2DFC425D30703CF8E78E5B02D#overview"

# # #  这个方法打到内容页一直卡
# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
    
#     # 先打开主页
#     print("请在浏览器中登录...")
#     page.goto(no_log_link)
    
#     # 等待你手动登录
#     input("完成登录后，手动打开你要的书，然后按回车继续...")
    
#     # 现在你应该已经在书籍页面了
#     print("开始提取内容...")
#     time.sleep(3)
    
#     # 尝试多个选择器
#     selectors = [
#         "#container",
#         ".container-reader", 
#         "#readium-book-view-el",
#         "#page-wrap",
#         "body"
#     ]
    
#     text = ""
#     for selector in selectors:
#         try:
#             element = page.query_selector(selector)
#             if element:
#                 text = element.inner_text()
#                 print(f"✓ 使用选择器 {selector} 提取到 {len(text)} 字符")
#                 break
#         except Exception as e:
#             print(f"✗ {selector} 失败: {e}")
    
#     if text:
#         output_path = os.path.join(os.path.expanduser("~"), "cambridge_book.txt")
#         with open(output_path, "w", encoding="utf-8") as f:
#             f.write(text)
#         print(f"\n✓ 成功保存到: {output_path}")
#     else:
#         print("\n✗ 未提取到内容，保存截图...")
#         page.screenshot(path=os.path.join(os.path.expanduser("~"), "debug.png"))
    
#     input("按回车关闭...")
#     browser.close() 



with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
    page.goto(no_log_link)
    
    print("请在浏览器中：")
    print("1. 完成 SSO 登录")
    print("2. 手动找到并打开你的书")
    print("3. 等书的内容完全加载出来")
    input("4. 然后回到这里按回车\n")
    
    # 直接提取当前页面
    text = page.inner_text("body")
    
    output_path = os.path.join(os.path.expanduser("~"), "book_content.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    
    print(f"已保存 {len(text)} 字符到: {output_path}")
    
    input("按回车关闭...")
    browser.close()