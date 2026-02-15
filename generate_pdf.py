import asyncio
from pyppeteer import launch
import os

async def html_to_pdf(src_html: str, out_pdf: str):
    browser = await launch()
    page = await browser.newPage()
    await page.goto('file://' + os.path.abspath(src_html))
    await page.pdf({'path': out_pdf, 'format': 'A4', 'printBackground': True})
    await browser.close()

if __name__ == '__main__':
    src = 'cv2.html'
    out = 'resume.pdf'
    print('Generating PDF from', src, '->', out)
    asyncio.get_event_loop().run_until_complete(html_to_pdf(src, out))
    print('Done: ', out)
