from playwright.sync_api import sync_playwright
import os

# ================= 配置区 =================
INPUT_HTML = 'poster.html'  # 这里替换成你修改后的 HTML 文件名
OUTPUT_PDF = 'rollup_banner_80x200.pdf'
# =========================================

def generate_pdf():
    # 检查 HTML 文件是否存在
    if not os.path.exists(INPUT_HTML):
        print(f"❌ 找不到文件 {INPUT_HTML}，请检查文件名或路径。")
        return

    with sync_playwright() as p:
        print("🚀 正在启动后台浏览器渲染引擎...")
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # 获取 HTML 文件的绝对路径
        file_path = f"file://{os.path.abspath(INPUT_HTML)}"
        print(f"📄 正在加载网页: {INPUT_HTML}")
        
        # 打开页面并等待网络空闲（确保所有字体和CSS完全加载）
        page.goto(file_path, wait_until="networkidle")
        
        print("🖨️ 正在导出 80cm × 200cm 的无边距 PDF...")
        
        # 核心导出配置
        page.pdf(
            path=OUTPUT_PDF,
            width="800mm",          # 强制设定易拉宝宽度 80cm
            height="2000mm",        # 强制设定易拉宝高度 200cm
            print_background=True,  # 必须开启，否则没有科技感背景色
            margin={"top": "0", "right": "0", "bottom": "0", "left": "0"} # 强制无白边
        )
        
        browser.close()
        print(f"✅ 转换大功告成！完美 80x200 海报已保存为: {OUTPUT_PDF}")

if __name__ == "__main__":
    generate_pdf()