from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageCms
import os,subprocess
from pathlib import Path
os.chdir(Path(__file__).parent)
dir=Path('../marketing')
P='#F8F6EF';W='#FFFFFF';T='#006D63';K='#142E2C';L='#D7F56B';M='#526662';Z='#E3F4EF'
srgb=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
def txt(x,y,s,size,c=K,b=1,anchor='lm',maxw=2100):
 while True:
  ft=ImageFont.truetype('/usr/share/fonts/truetype/artifacts/inter/Inter_'+('700Bold' if b else '400Regular')+'.ttf',size)
  if ft.getlength(s)<=maxw:break
  size-=1
 d.text((x,y),s,c,ft,anchor=anchor)
def brand(x,y,w):
 d.rectangle((x,y,x+w,y+w),fill=K)
 for a,c in [([(24,24),(96,24),(96,41),(52,79),(38,65),(65,42),(24,42)],P), ([(24,81),(38,69),(49,81),(96,81),(96,98),(24,98)],L)]:
  d.polygon([(x+(55+i*3.25)*w/500,y+(55+j*3.25)*w/500) for i,j in a],fill=c)
 txt(x+w*1.25,y+w//2,'ZushaTools',int(w*.61))
def shot(n,x,y,w,h,pad=28):
 pic=Image.open(n+'.png').convert('RGB')
 pic=ImageOps.contain(pic,(w-2*pad,h-2*pad),Image.Resampling.LANCZOS)
 x0=x+(w-pic.width)//2;y0=y+(h-pic.height)//2
 d.rounded_rectangle((x0-pad,y0-pad,x0+pic.width+pad,y0+pic.height+pad),pad,W,outline='#CBDAD6',width=2)
 im.paste(pic,(x0,y0))
def base(i,label):
 global im,d
 im=Image.new('RGB',(2400,2000),P);d=ImageDraw.Draw(im)
 brand(143,85,90)
 txt(2240,127,label,50,T,anchor='rm')
 d.line((143,227,2256,227),fill='#C9D8D0',width=3)
def save(i,alt):
 im.save(dir/f'{i:02d}.jpg',quality=93,subsampling=0,optimize=True,icc_profile=srgb)
 alts.append(f'{i:02d}.jpg\n{alt}')
def foot(s):
 d.rectangle((0,1785,2400,2000),fill=K)
 d.ellipse((160,1872,202,1914),fill=L)
 txt(248,1893,s,55,W,1,'lm',1970)
def listing(i,label,title,sub,pic,note,alt):
 base(i,label)
 txt(1200,367,title,130,K,1,'mm',2150)
 txt(1200,529,sub,64,T,0,'mm',2130)
 if i in (4,5):
  shot(pic,105,682,2190,665)
  for j,(caption,value) in enumerate(([("BILL ID","RENT01"),("PAID","100.00"),("STILL DUE","900.00")] if i==4 else [("DATE","09 Jan 2027"),("BILL ID","RENT01"),("ENTRY ID","TX04")])):
   x=140+j*715
   d.rounded_rectangle((x,1440,x+680,1670),28,L if j==2 else W)
   txt(x+340,1507,caption,38,T,1,"mm")
   txt(x+340,1602,value,74,K,1,"mm")
 else:shot(pic,105,633,2190,1060)
 foot(note)
 save(i,alt)
alts=[]
base(1,'GOOGLE SHEETS')
txt(1200,376,'Annual Budget Planner',173,K,1,'mm',2180)
txt(1200,565,'Plan the year. See what’s left until payday.',72,T,0,'mm')
shot('a1',75,668,2250,1060)
foot('12 months    /    Start any month    /    USD or GBP')
save(1,'Annual Budget Planner for Google Sheets showing the sample dashboard. Track twelve months from any starting month in USD or GBP.')
listing(2,'DASHBOARD','What’s left until payday?','See how bills and reserves affect your daily estimate.','b1','Example only    /    Update your entries as you go.','Dashboard preview with example cash, unpaid bills, savings, essentials and a buffer. The remaining amount is divided across the days until payday.')
listing(3,'START HERE','Set up your year','Enter your dates, starting balance and reserves.','a0','Mint cells are for typing. The notes explain each field.','Start Here tab with sample dates and opening cash. Mint input cells sit beside a short explanation for each setting.')
listing(4,'PLAN','Keep track of unpaid bills','Use a bill ID to connect a payment to its bill.','b3','Example    /    A $100 payment leaves $900 of $1,000 due.','Example bill tracker showing rent partly paid, electricity paid and insurance due later. Separate columns show due date, debit date and outstanding amount.')
listing(5,'TRANSACTIONS','One place to log spending','Record income, expenses and transfers in one journal.','a2','Add a unique entry ID to flag repeated IDs.','Transaction journal with sample pay, groceries, rent payment and savings transfer. Entry ID and status columns support duplicate checks.')
listing(6,'PLAN','Follow your year','Compare monthly targets with recorded income and spending.','a3','Start a fresh copy each year. Keep your old records.','A twelve-month plan compares entered targets with actual income, spending and cash balance. Future months are blank in the example.')
base(7,'DIGITAL DOWNLOAD')
txt(132,410,'From download to dashboard',132,maxw=2140)
txt(140,584,'You’ll need a Google account and a computer for setup.',63,T,0)
for i,(h,t) in enumerate([('Unzip your files','Read the PDF guide and open the filled demo first.'),('Open your own planner','Upload the blank workbook to Drive and open in Google Sheets.'),('Save as Google Sheets','Choose File → Save as Google Sheets. Begin on Start Here.')]):
 y=827+316*i
 d.rounded_rectangle((137,y-34,2255,y+234),36,W)
 d.ellipse((197,y+19,355,y+177),L);txt(275,y+93,str(i+1),77,K,1,'mm')
 txt(420,y+50,h,71)
 txt(420,y+152,t,52,M,0,maxw=1760)
foot('Manual entry    /    No bank connection    /    Digital only')
save(7,'Setup instructions for unzipping the download, reading the PDF, opening the demo and saving the blank workbook as a Google Sheet. A Google account is required.')
(dir/'alt-text.txt').write_text('\n\n'.join(alts))
frames=[
('SETUP','a0','Enter the mint cells on Start Here.','Choose your currency, dates and opening cash. Check that setup shows Ready.'),
('TARGETS','a3','Plan your income and spending.','Fill in the two target columns. The other columns update with your transactions.'),
('BILLS','b3','Give every bill its own ID.','Enter one row per bill. Use the same ID on payments, even if you only pay part.'),
('JOURNAL','a2','Log money in, out and between accounts.','Use positive amounts. Give each entry a unique ID and check its status.'),
('PAYDAY','b1','Review the amount left until payday.','Here, 2,500 minus bills and reserves leaves 600 for 15 days, or 40 per day.'),
('ROUTINE','a0','Update your planner as you go.','Refresh the as-of date, next payday and remaining reserves before checking totals.')]
for i,(label,shotname,title,subtitle) in enumerate(frames):
 im=Image.new('RGB',(1920,1080),P);d=ImageDraw.Draw(im);brand(64,44,64)
 txt(1845,76,f'{i+1}   /   6       {label}',38,T,1,'rm')
 txt(960,185,title,65,K,1,'mm',1750)
 shot(shotname,50,258,1820,657,15)
 d.rectangle((0,938,1920,1080),fill=K);d.rectangle((0,938,(i+1)*320,946),fill=L)
 txt(960,1012,subtitle,42,W,1,'mm',1820)
 im.save(f'v{i}.png')
subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','1/6','-i','v%d.png','-vf','fps=24,format=yuv420p','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17','-movflags','+faststart','../marketing/Walkthrough.mp4'],check=True)
