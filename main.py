meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "YT": "YouTube",
            "MC": "Minecraft",
            "PAÇA": "Patates asla çöpe atılmaz "
            }
word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("öyle bir kelime yok")
