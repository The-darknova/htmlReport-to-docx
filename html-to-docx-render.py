import argparse
import asyncio
from playwright.async_api import async_playwright
import pypandoc
import os
import sys

async def convert_edr_report_to_docx(html_path, docx_path):
    async with async_playwright() as p:
        # Launch browser with extra arguments to allow local file access & disable security limits for rendering
        browser = await p.chromium.launch(
            headless=True, 
            args=["--disable-web-security", "--allow-file-access-from-files"]
        )
        page = await browser.new_page()
        
        # Open your EDR HTML Report
        await page.goto(f"file://{os.path.abspath(html_path)}")
        
        # EDRs have massive JS trees. Wait until the network is completely quiet 
        print("Waiting for EDR JavaScript graphs to render...")
        await page.wait_for_load_state("networkidle")
        await page.wait_for_timeout(3000) # Safety buffer for heavy animations
        
        # CRITICAL: This script converts active HTML Canvas/SVG charts into frozen base64 image strings 
        # so Word can actually display them.
        await page.evaluate("""() => {
            document.querySelectorAll('canvas').forEach(canvas => {
                let img = document.createElement('img');
                img.src = canvas.toDataURL('image/png');
                img.style.width = canvas.style.width || (canvas.width + 'px');
                img.style.height = canvas.style.height || (canvas.height + 'px');
                canvas.parentNode.replaceChild(img, canvas);
            });
        }""")
        
        # Grab the fully compiled layout
        final_html = await page.content()
        await browser.close()
        
    print("Compiling into Word Document...")
    # Pandoc processes the layout, maintaining embedded base64 graphics perfectly into Word
    pypandoc.convert_text(final_html, 'docx', format='html', outputfile=docx_path)
    print(f"Success! EDR report saved to {docx_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert an HTML report to DOCX.")
    parser.add_argument("input_file", help="Path to the input HTML file")
    parser.add_argument("-o", "--output", help="Path to the output DOCX file (defaults to input filename with .docx extension)", default=None)
    
    args = parser.parse_args()
    
    input_path = args.input_file
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' not found.")
        sys.exit(1)
        
    output_path = args.output
    if not output_path:
        base_name = os.path.splitext(input_path)[0]
        output_path = f"{base_name}.docx"
        
    asyncio.run(convert_edr_report_to_docx(input_path, output_path))
