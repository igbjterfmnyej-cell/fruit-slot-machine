"""Generate Chinese TTS voice WAV files using Windows built-in SAPI engine."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "static" / "sounds"


def generate_voices():
    import win32com.client

    speech = win32com.client.Dispatch("SAPI.SpVoice")

    # List available Chinese voices
    print("=== 可用的中文语音 ===")
    for voice in speech.GetVoices():
        lang = voice.GetAttribute("Language")
        name = voice.GetAttribute("Name")
        if lang.startswith("804") or lang.startswith("404") or lang.startswith("c04"):
            print(f"  [{lang}] {name}")

    # Select first Chinese voice
    zh_voice = None
    for voice in speech.GetVoices():
        lang = voice.GetAttribute("Language")
        if lang.startswith("804") or lang.startswith("404") or lang.startswith("c04"):
            zh_voice = voice
            break

    if zh_voice:
        speech.Voice = zh_voice
        print(f"\n使用语音: {zh_voice.GetAttribute('Name')}")
    else:
        print("\n警告: 未找到中文语音包，使用默认语音")

    speech.Rate = 0
    speech.Volume = 100

    voices_list = [
        ("voice_train.wav", "开火车啦"),
        ("voice_big3.wav", "大三元"),
        ("voice_big4.wav", "大四喜"),
        ("voice_small3.wav", "小三元"),
        ("voice_flush.wav", "同花大顺"),
        ("voice_gift.wav", "送彩金"),
        ("voice_lotus.wav", "九莲宝灯"),
        ("voice_slam.wav", "大满贯"),
        ("voice_kitten.wav", "小猫变身"),
        ("voice_spotlight.wav", "射灯"),
    ]

    os.makedirs(OUT, exist_ok=True)

    print("\n=== 开始生成语音 ===")
    for filename, text in voices_list:
        path = str(OUT / filename)
        # Save to WAV file using SpFileStream
        stream = win32com.client.Dispatch("SAPI.SpFileStream")
        stream.Open(path, 3)  # 3 = SSFMCreateForWrite
        speech.AudioOutputStream = stream
        speech.Speak(text)
        stream.Close()
        print(f"  已生成: {filename}  ->  {text}")

    print("\n全部完成!")


if __name__ == "__main__":
    generate_voices()
