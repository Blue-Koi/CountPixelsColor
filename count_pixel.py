from PIL import Image
import numpy as np
from matplotlib import pyplot as plt

img = Image.open('data_pic/example_1.png')#перед этим нужно перейти в файл кода
accuracy = 100#0 Влияет на точность определения цветов. Чем меньше это значение,тем меньше разница между обнаруженными цветами (вплоть до неразличимости на глаз)

pic_arr = np.array(img)
H = len(pic_arr)
W = len(pic_arr[0])

plt.figure(figsize=(W, H))

x = [i for i in range(0,W,5)]
y = [i for i in range(0,H,5)]

plt.xticks(x)
plt.yticks(y)
plt.gca().yaxis.tick_right()

def diff(a,b):
    dif = 0
    for i in range(len(a)):
        dif += np.int64(max(a[i],b[i]))-np.int64(min(a[i],b[i]))
    return dif

colors = np.array(np.array([pic_arr[0][0]]))

for h in range(H):
    count = np.array([[]])
    a = 1
    for w in range(1,W):
    #####################count colors#######################
        R = np.array(pic_arr[h][w-1])
        new = True
        for i in range(len(colors)):
            if (diff(R,colors[i])<accuracy):
                new = False                
        
        if (new):
            colors = np.append(colors,np.array([R]),0)
        
    ###################################################
        if (diff(pic_arr[h][w-1],pic_arr[h][w])<accuracy):
            a += 1
        else:
            count = np.append(count,a)
            a = 1

    count = np.append(count,a)
    l = " ".join(map(lambda x:str(round(x)),count))
    plt.text(-1, h, l, ha='right',va='center', fontsize = 45)

def make_hex(A):
    mi = "#"
    for i in range(3):
        c = str(hex(A[i]))[2::]
        mi += "0"*(2-len(c))+c
    return(mi)

mi = []
col = []
for i in range(3):
    sum = 0
    for j in range(len(colors)):
        c = np.int64(colors[j][i])
        sum+=c
        
    a = int(255-sum/len(colors))
    mi.append(a)

col.append(make_hex(mi))
for i in range(len(colors)):
    col.append(make_hex(colors[i]))

for i in range(W):
    plt.axvline(x=i+0.5,color= col[0])

for i in range(H):
    plt.axhline(y=i+0.5,color= col[0])

plt.text(0, H+1, "Colors:", ha='left',va='center', fontsize = 45)
for i in range(len(col)-1):
    plt.text(i*1.5,H+2,i,ha='left',va='center', fontsize = 40,bbox=dict(facecolor=col[i+1], pad=10.0))    
plt.tick_params(labelsize = 45)
plt.imshow(img)
plt.tight_layout()
#plt.subplots_adjust(left = 0.2)#39282
plt.savefig('data_pic/result.png')
#plt.show()