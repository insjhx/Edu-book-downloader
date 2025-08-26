import tkinter as tk
from tkinter.ttk import Progressbar
import requests
import json

log = '''本作品由逆天团队(INS)团长「有思想的不定积分」推出
欢迎团队成员，端点站成员和其他站点学员进行学习！
作者b站: https://space.bilibili.com/418073971
作者qq:  2947799742
欢迎三连、关注、充电、交流、提问！
感谢您使用我的教材下载工具！
希望您能够增长知识，祝您学习愉快，学业有成！

使用说明: 请打开 [https://basic.smartedu.cn/] 打开教材并将网址粘贴到输入框
具体用法将会在b站发布视频进行介绍'''

headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
    'x-nd-auth': 'MAC id="7F938B205F876FC39BD5FD64A3C821674E256FFB0CF5BB52A1E184BCF83ADABDD70CEF309F9B50251F17698215F20F8C9F8A139D6C7B96B0",nonce="1756183357211:1T6FZCF4",mac="DNiJSRHqHpin Z7DVthHHyMAvtKABCw3KkA5h4N QL4="'
}
link = ''
downloading = False

def get_link(url):
    try: response = requests.get(url, headers=headers)
    except: return False
    if response.status_code != 200: return False
    return json.loads(response.text)['ti_items'][2]['ti_storages'][0]

def download():
    global link, name, progressbar, progresstext, root, url, downloading
    downloading = True
    url['state'] = 'disabled'
    response = requests.get(link, headers=headers, stream=True, timeout=30)
    progressbar['maximum'] = int(response.headers.get('content-length', 0))
    progressbar['value'] = 0
    progresstext['text'] = '0%'
    with open(name['text'], 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                progressbar['value'] += len(chunk)
                progresstext['text'] = f'{progressbar['value'] * 100 / progressbar['maximum']: .2f}%'
            root.update()
        f.close()
    progressbar['value'] = 0
    progresstext['text'] = '-/'
    downloading = False
    url['state'] = 'normal'

def update():
    global url, name, link, btn
    text = url.get()
    token = text.split('contentId=')[1].split('&')[0] if 'https://' in text and 'contentId=' in text else text
    innerurl = f'https://s-file-1.ykt.cbern.com.cn/zxx/ndrv2/resources/tch_material/details/{token}.json'
    link = get_link(innerurl)
    if link:
        name['text'] = link.split('/')[-1]
        url['bg'] = 'lightgreen'
        btn['state'] = 'normal'
    else:
        name['text'] = '无资源/未输入/输入有误/版本过时'
        url['bg'] = 'lightyellow'
        btn['state'] = 'disabled'
    if downloading:
        btn['state'] = 'disabled'
    root.after(100, update)


BLACK = '#111111'

root = tk.Tk()
root.title('教材下载工具 (Edu Bookdown) by 有思想的不定积分 (bilibili uid 418073971)')
root.geometry('800x600')
root.config(background=BLACK)
root.attributes('-topmost', 1)

tk.Label(root, text='国家中小学智慧云平台教材下载\n\n', fg='white', bg=BLACK, font=('楷体', 20)).pack()
f = tk.Frame(root, bg=BLACK); f.pack()
tk.Label(f, text='课本链接', fg='white', bg=BLACK, font=('楷体', 16)).grid(row=0, column=0)
tk.Label(f, text='课本资源', fg='white', bg=BLACK, font=('楷体', 16)).grid(row=1, column=0)
url = tk.Entry(f, font=('楷体', 12), bg='lightyellow', width=40)
url.grid(row=0, column=1)
name = tk.Label(f, text='无资源/未输入/输入有误/版本过时', fg='red', bg=BLACK, font=('楷体', 16))
name.grid(row=1, column=1)
btn = tk.Button(f, text='课本下载', fg='lightgreen', bg=BLACK, bd=0, font=('楷体', 16), cursor='hand2', command=download)
btn.grid(row=2, column=0)
progressbar = Progressbar(f, length=500, mode='indeterminate')
progressbar.grid(row=2, column=1)
progresstext = tk.Label(f, text='-/', fg='white', bg=BLACK, font=('楷体', 16))
progresstext.grid(row=2, column=2)

tk.Label(root, text='\n'*5+log, fg='white', bg=BLACK, font=('楷体', 14)).pack()

root.after(100, update)
root.mainloop()