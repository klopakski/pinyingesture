import pyttsx3
engine = pyttsx3.init()
engine.say("你好，这是最简单的TTS语音播报示例！")
engine.runAndWait()
# 保存为文件
engine.save_to_file("你好，这是保存的语音", "output.wav")
engine.runAndWait()