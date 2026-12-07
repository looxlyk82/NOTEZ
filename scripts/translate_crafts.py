#!/usr/bin/env python3
"""Translate labels on the nine craft sheets without regenerating cutout shapes.
Coordinates are in original image pixels. Requires Pillow, NumPy and OpenCV.
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import numpy as np
import cv2

FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
# Source, output, rectangles: left, top, right, bottom, replacement, size, colour
jobs = [
('assets/uploads/grinch-felt-template-molde-pt.jpg','felt-grinch.png',[
(384,99,452,149,'Hat\nRed\n1x',11,'#222'),(628,147,687,195,'Pompom\nWhite\n1x',11,'#222'),(370,216,465,265,'Hat trim\nWhite\n1x',11,'#222'),(385,309,438,358,'Head\nGreen\n1x',11,'#222'),
(315,336,365,380,'Brow\nBlack\n2x',8,'#222'),(296,395,336,437,'Eye\nYellow\n2x',9,'#222'),(340,409,362,436,'Pupil\nBlack\n2x',7,'#222'),(454,409,476,436,'Pupil\nBlack\n2x',7,'#222'),(482,395,520,437,'Eye\nYellow\n2x',9,'#222'),(395,453,420,493,'Nose\nBlack\n1x',8,'#222'),(418,530,444,568,'Mouth\nBlack\n1x',8,'#222'),(395,643,435,687,'Collar\nWhite\n1x',10,'#222'),
(183,659,236,705,'Arm\nRed\n2x',10,'#222'),(585,659,637,705,'Arm\nRed\n2x',10,'#222'),(146,732,187,775,'Cuff\nWhite\n2x',9,'#222'),(626,732,669,775,'Cuff\nWhite\n2x',9,'#222'),(129,798,166,843,'Hand\nGreen\n2x',9,'#222'),(653,798,687,843,'Hand\nGreen\n2x',9,'#222'),(361,739,447,791,'Body\nRed\n1x',11,'#222'),(357,846,455,897,'Clothing trim\nWhite\n1x',10,'#222'),(289,924,352,974,'Leg / foot\nGreen\n2x',10,'#222'),(455,924,522,974,'Leg / foot\nGreen\n2x',10,'#222'),(175,1011,631,1030,'Tip: cut out the pieces and assemble using the reference image.',11,'#333')]),
('assets/uploads/grinch-aplique-patron-es.jpg','applique-grinchina.png',[
(60,46,242,91,'CHRISTMAS GIRL\nAPPLIQUÉ PATTERN',15,'#111'),(70,96,238,130,'ASSEMBLED\nEXAMPLE',11,'#111'),(348,160,410,211,'HEAD\nx1',12,'#111'),(531,176,581,210,'HAT\nx2',12,'#111'),(484,281,581,318,'HAT TRIM\nx1',12,'#111'),(594,333,651,370,'POMPOM\nx1',11,'#111'),(351,349,413,384,'COLLAR\nx1',12,'#111'),(346,477,416,529,'DRESS\nx1',12,'#111'),(579,457,651,493,'LEFT ARM\nx1',11,'#111'),(498,606,575,644,'RIGHT ARM\nx1',11,'#111'),(344,671,431,707,'SKIRT TRIM\nx1',11,'#111'),(141,774,206,825,'ORNAMENT\nx2',10,'#111'),(144,842,196,879,'NOSE\nx1',12,'#111'),(143,892,194,929,'EYES\nx2',12,'#111'),(141,944,195,984,'PUPILS\nx2',12,'#111'),(146,989,192,1029,'BROWS\nx2',12,'#111'),(111,1105,152,1140,'MOUTH\nx1',11,'#111'),(291,936,371,972,'LEFT LEG\nx1',11,'#111'),(392,936,466,972,'RIGHT LEG\nx1',11,'#111'),(538,780,612,816,'LEFT HAND\nx1',10,'#111'),(532,903,613,940,'RIGHT HAND\nx1',10,'#111'),(268,1098,349,1136,'LEFT SHOE\nx1',11,'#111'),(419,1098,507,1136,'RIGHT SHOE\nx1',11,'#111')]),
('assets/generated/molde-feltro-max.png','felt-max.png',[
(83,43,827,95,'Felt Pattern — Max the Dog',38,'#680b0b'),(494,222,583,294,'Head\nBrown\n1x',19,'#680b0b'),(729,282,821,351,'Ear\nBrown\n2x',19,'#680b0b'),(211,404,298,473,'Body\nBrown\n2x',19,'#680b0b'),(485,421,572,491,'Belly\nBeige\n1x',19,'#680b0b'),(645,474,706,541,'Nose\nBlack\n1x',18,'#680b0b'),(758,474,819,541,'Eye\nBlack\n2x',18,'#680b0b'),(481,540,573,609,'Muzzle\nBeige\n1x',18,'#680b0b'),(722,640,806,707,'Antler\nBeige\n1x',18,'#680b0b'),(171,855,281,906,'Ear\nBrown 2x',18,'#680b0b'),(443,733,550,805,'Hat\nRed\n1x',19,'#680b0b'),(420,822,577,867,'Hat trim\nWhite',17,'#680b0b'),(478,878,512,904,'1x',18,'#680b0b'),(733,830,830,898,'Pompom\nWhite\n1x',18,'#680b0b'),(168,950,264,1017,'Tail\nBrown\n1x',18,'#680b0b'),(399,952,581,984,'Red collar',17,'#680b0b'),(404,1072,574,1103,'Gold bell 1x',17,'#680b0b'),(668,1072,837,1103,'Brown paws 2x',17,'#680b0b'),(152,1129,765,1155,'Tip: Cut out all pieces and assemble using the reference.',16,'#555')]),
('assets/generated/patron-aplique-cindy.png','applique-cindy.png',[
(37,48,732,109,'CINDY CHRISTMAS APPLIQUÉ PATTERN',32,'#111'),(57,155,350,220,'ASSEMBLED EXAMPLE',22,'#111'),(423,198,550,230,'HEAD x1',22,'#111'),(614,198,709,230,'HAIR x1',22,'#111'),(420,296,548,332,'HEAD x1',22,'#111'),(618,350,718,385,'HAIR x1',22,'#111'),(433,470,547,510,'BOW x1',22,'#111'),(604,564,730,628,'COLLAR x1\nCOLLAR x2',20,'#111'),(430,599,557,637,'DRESS x1',22,'#111'),(425,719,561,757,'DRESS x1',22,'#111'),(602,682,731,719,'PUPILS x2',21,'#111'),(616,754,715,792,'MOUTH x1',22,'#111'),(402,864,559,903,'LEFT ARM x1',21,'#111'),(581,864,744,903,'RIGHT ARM x1',21,'#111'),(408,980,555,1019,'LEFT HAND x1',20,'#111'),(584,980,746,1019,'RIGHT HAND x1',20,'#111'),(404,1163,570,1201,'LEFT LEG x1',21,'#111'),(579,1163,747,1201,'RIGHT LEG x1',21,'#111'),(404,1270,568,1310,'LEFT SHOE x1',20,'#111'),(579,1270,747,1310,'RIGHT SHOE x1',20,'#111')]),
('assets/generated/molde-bandeirinhas.png','bunting.png',[(135,37,1239,128,'Merry Grinchmas Bunting Pattern',55,'#14752c')]),
('assets/generated/mascaras-festa.png','party-masks.png',[(95,96,676,290,'Christmas Party Masks',46,'#b72025'),(120,737,359,771,'Mask 1 — the green one',20,'#680b0b'),(404,1168,684,1204,'Mask 2 — the dog',20,'#680b0b'),(171,1297,602,1329,'Print, cut out and attach elastic.',19,'#555')]),
('assets/generated/molde-feltro-arvore.png','felt-tree.png',[(58,42,710,94,'Felt Pattern — Christmas Tree',34,'#680b0b'),(314,306,425,390,'Layer\nGreen\n3x',21,'#680b0b'),(590,212,692,293,'Trunk\nBrown\n1x',20,'#680b0b'),(546,333,733,389,'Trunk Brown\n1x',20,'#680b0b'),(542,550,738,604,'Gold star\n1x',20,'#680b0b'),(528,704,725,761,'Coloured baubles\n6x',20,'#680b0b'),(110,839,311,873,'Green garland',20,'#680b0b'),(454,849,680,885,'Green garland 1x',20,'#680b0b'),(111,954,310,989,'Red ribbon 1x',20,'#680b0b'),(479,960,681,995,'Red ribbon 1x',20,'#680b0b'),(50,1243,286,1303,'Red gift\n1x',20,'#680b0b'),(328,1243,515,1280,'White candle 2x',18,'#680b0b'),(537,1243,735,1280,'Gold bell 1x',19,'#680b0b'),(84,1316,686,1345,'Tip: Cut out the pieces and assemble using the reference.',16,'#555')]),
('assets/generated/patron-aplique-perrito.png','applique-dog.png',[(108,45,659,172,'CHRISTMAS DOG\nAPPLIQUÉ PATTERN',42,'#111'),(72,178,701,213,'ASSEMBLED EXAMPLE',23,'#111'),(479,308,641,346,'BODY x1',25,'#111'),(437,543,562,610,'HEAD\nx1',23,'#111'),(431,651,569,688,'EAR x2',23,'#111'),(591,613,682,648,'TAIL',23,'#111'),(119,703,271,740,'BODY x1',23,'#111'),(405,777,560,813,'MUZZLE x1',23,'#111'),(609,758,720,794,'EYE x2',23,'#111'),(417,880,555,917,'NOSE x1',23,'#111'),(579,883,736,920,'ANTLER x1',21,'#111'),(406,1001,558,1042,'COLLAR x1',22,'#111'),(565,1001,748,1042,'BELL x1',22,'#111'),(590,1121,726,1158,'BOW x1',23,'#111'),(108,1268,266,1306,'GIFT x1',23,'#111'),(585,1287,729,1325,'PAWS x2',23,'#111')]),
('assets/generated/cartao-dobravel.png','folding-card.png',[(86,252,682,307,'Foldable Card — Merry Grinchmas',32,'#16762f'),(351,376,416,399,'FOLD',11,'#111'),(436,552,660,722,'May your heart\ngrow three sizes\nthis Christmas!',27,'#5b0d14'),(426,783,483,816,'To:',20,'#5b0d14'),(426,829,472,862,'From:',18,'#5b0d14'),(372,950,396,1036,'',10,'#111'),(357,960,413,1024,'FOLD',12,'#111')])]

def make(src, output, blocks):
    im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
    original=np.array(im)
    # Find dark connected linework. Components extending outside a label's
    # rectangle are outlines, not the isolated text to be replaced.
    dark=(np.max(original,axis=2)<140).astype('uint8')
    _, components=cv2.connectedComponents(dark,connectivity=8)
    for x1,y1,x2,y2,text,size,color in blocks:
        # These label rectangles are deliberately confined to white paper, not cut lines.
        labels=components[y1:y2+1,x1:x2+1]
        perimeter=np.concatenate((components[max(0,y1-2):y1,x1:x2+1].ravel(), components[y2+1:y2+3,x1:x2+1].ravel(), components[y1:y2+1,max(0,x1-2):x1].ravel(), components[y1:y2+1,x2+1:x2+3].ravel()))
        keep=np.isin(labels,np.unique(perimeter[perimeter!=0])).astype('uint8')
        # Keep anti-aliased pixels around outlines as well.
        keep=cv2.dilate(keep,np.ones((3,3),np.uint8))
        crop=Image.fromarray(original[y1:y2+1,x1:x2+1])
        d.rectangle((x1,y1,x2,y2), fill=(253,253,253))
        im.paste(crop,(x1,y1),Image.fromarray(keep*255))
        if not text: continue
        while size>5:
            f=ImageFont.truetype(BOLD if color!='#555' else FONT,size)
            bbox=d.multiline_textbbox((0,0),text,font=f,spacing=2,align='center')
            if bbox[2]-bbox[0] <= x2-x1-2 and bbox[3]-bbox[1] <= y2-y1-2: break
            size-=1
        w,h=bbox[2]-bbox[0],bbox[3]-bbox[1]
        d.multiline_text((x1+(x2-x1-w)/2-bbox[0],y1+(y2-y1-h)/2-bbox[1]),text,font=f,fill=color,spacing=2,align='center')
    out=Path('assets/english')/output; out.parent.mkdir(exist_ok=True,parents=True); im.save(out,optimize=True)
    print(out)
for src,out,blocks in jobs: make(src,out,blocks)
