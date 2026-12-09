import os,shutil
D='../deliverables'
items=[('macless','Macless','macless-walkthrough.mp4','macless-poster.jpg','A 25-second walkthrough for macless.dev','16/9'),
('dialvo','Dialvo','dialvo-launch-film.mp4','dialvo-poster.jpg','A 30-second launch film for trydialvo.com','16/9'),
('anderson','Anderson Plumbing & Heating','anderson-winter-ad.mp4','anderson-poster.jpg','A 15-second winter ad for the $600 Anderson Bucks offer','1/1'),
('one-hot-yoga','One Hot Yoga & Pilates','onehot-offer-ad.mp4','onehot-poster.jpg','A 15-second vertical ad for the 28-day $169 membership','9/16'),
('richard-parsons','Richard Parsons Constructions','rpc-brand-film.mp4','rpc-poster.jpg','A 20-second brand film built from Summer View House','4/5'),
('bellamere','Bellamere Winery','bellamere-venue-ad.mp4','bellamere-poster.jpg','A 20-second pop-up invitation ad for wedding tours','9/16'),
('akka','Akka','akka-explainer.mp4','akka-poster.jpg','A 20-second hand-drawn explainer for akka.health','9/16'),
('groupfactor','GroupFactor','groupfactor-launch.mp4','groupfactor-poster.jpg','An 18-second launch film for groupfactor.io','16/9'),
('wisenest','WiseNest','wisenest-launch.mp4','wisenest-poster.jpg','A 20-second bilingual launch video for getwisenest.com','9/16'),
('ascripto','Ascripto','ascripto-launch.mp4','ascripto-poster.jpg','A 15-second launch video for ascripto.com','1/1'),
('vcxplore','VCXplore','vcxplore-launch.mp4','vcxplore-poster.jpg','An 18-second launch film for vcxplore.com','16/9'),
('norimate','Norimate','norimate-launch.mp4','norimate-poster.jpg','An 18-second animated promo starring Nori','1/1'),
('donemail','DoneMail','donemail-launch.mp4','donemail-poster.jpg','A 15-second launch video for donemail.app','9/16'),
('privatize','Privatize','privatize-launch.mp4','privatize-poster.jpg','A 15-second launch video for privatize.app','9/16'),
('walkthisplan','WalkThisPlan','walkthisplan-launch.mp4','walkthisplan-poster.jpg','A 20-second launch film for walkthisplan.com','16/9'),
('orka','Orka','orka-launch.mp4','orka-poster.jpg','An 18-second launch video for orka.chat','4/5')]
CSS="""*{box-sizing:border-box}body{margin:0;background:#111214;color:#EDEDEA;font-family:-apple-system,Helvetica,Arial,sans-serif;display:flex;flex-direction:column;align-items:center;padding:48px 20px}
h1{font-weight:600;font-size:28px;margin:0 0 6px;text-align:center}p{color:#9A9A94;margin:0 0 28px;text-align:center;font-size:16px}
video{width:100%;max-height:78vh;border-radius:14px;background:#000;box-shadow:0 20px 60px rgba(0,0,0,.5)}.wrap{width:min(960px,100%);display:flex;justify-content:center}
.note{margin-top:22px;font-size:13px;color:#6A6A66;max-width:640px;text-align:center}a{color:#9DB4FF}"""
os.makedirs('v',exist_ok=True)
for slug,name,mp4,poster,desc,ar in items:
    os.makedirs(slug,exist_ok=True)
    if os.path.exists(f'{D}/{mp4}'):
        shutil.copy(f'{D}/{mp4}',f'v/{mp4}'); shutil.copy(f'{D}/{poster}',f'v/{poster}')
    maxw='420px' if ar=='9/16' else ('560px' if ar=='4/5' else ('640px' if ar=='1/1' else '960px'))
    open(f'{slug}/index.html','w').write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>Video sample for {name}</title><meta property="og:title" content="Video sample for {name}"><meta property="og:image" content="../v/{poster}"><style>{CSS}</style></head><body>
<h1>A video sample for {name}</h1><p>{desc}</p>
<div class="wrap" style="max-width:{maxw}"><video src="../v/{mp4}" poster="../v/{poster}" controls playsinline preload="metadata"></video></div>
<div class="note">Concept sample made from your public website. Not an official {name} video, and not published anywhere else.</div>
</body></html>""")
open('index.html','w').write('<!doctype html><meta name="robots" content="noindex,nofollow"><title>Samples</title>')
open('robots.txt','w').write('User-agent: *\nDisallow: /\n')
print('ok')
