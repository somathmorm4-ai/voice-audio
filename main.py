from gtts import gTTS

text = "你好， 我的名字叫 Som Ath!"

tts = gTTS(text=text, lang ="zh-CN")

tts.save("voice.mp3")
print("audio saved successfully")