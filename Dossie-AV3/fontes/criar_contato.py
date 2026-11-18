from pathlib import Path
import subprocess
from PIL import Image, ImageOps, ImageDraw, ImageFont

root=Path(__file__).resolve().parents[1]
pdfs=sorted((root/'PDFs').glob('*.pdf'))
qa=root/'qa_visual'
pages=qa/'pages'
pages.mkdir(parents=True,exist_ok=True)
poppler=Path(r'C:\Users\MICRO\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin\pdftoppm.exe')
thumbs=[]
for pdf in pdfs:
    prefix=pages/pdf.stem
    subprocess.run([str(poppler),'-png','-scale-to','520',str(pdf),str(prefix)],check=True,capture_output=True)
    for image_path in sorted(pages.glob(pdf.stem+'-*.png')):
        im=Image.open(image_path).convert('RGB')
        label=Image.new('RGB',(im.width,im.height+28),'white')
        label.paste(im,(0,28))
        ImageDraw.Draw(label).text((6,6),image_path.stem,fill='#182B3A')
        thumbs.append(label)
for batch,start in enumerate(range(0,len(thumbs),9),1):
    group=thumbs[start:start+9]
    cellw=max(x.width for x in group)+12; cellh=max(x.height for x in group)+12
    sheet=Image.new('RGB',(cellw*3,cellh*3),'#dbe5ea')
    for i,im in enumerate(group): sheet.paste(im,((i%3)*cellw+6,(i//3)*cellh+6))
    sheet.save(qa/f'contato-{batch}.jpg',quality=88)
print('pages',len(thumbs),'sheets',len(list(qa.glob('contato-*.jpg'))))
