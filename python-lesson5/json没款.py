import json
ren ={"name":"张三",
      "age":18,
      "hobby":["看电影","看小说"]
      }
with open("resource/name.json","w",encoding="utf-8") as f:
    json.dump(ren,f,ensure_ascii=False,indent=2)
with open("resource/name.json","r",encoding="utf-8") as f:
    ren1= json.load(f)
    print(ren1)