# 使用 Windows 内置 .NET TTS 引擎生成中文语音 WAV 文件
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$outDir = Join-Path $PSScriptRoot ".." "static" "sounds"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

Add-Type -AssemblyName System.Speech

$speech = New-Object System.Speech.Synthesis.SpeechSynthesizer

# 列出可用的中文语音
Write-Host "=== 可用的中文语音 ==="
$speech.GetInstalledVoices() | ForEach-Object {
    $voice = $_.VoiceInfo
    if ($voice.Culture.Name -like "zh*") {
        Write-Host "  [$($voice.Culture.Name)] $($voice.Name)"
    }
}

# 选第一个中文语音，没有则用默认
$zhVoice = $speech.GetInstalledVoices() |
    Where-Object { $_.VoiceInfo.Culture.Name -like "zh*" } |
    Select-Object -First 1
if ($zhVoice) {
    $speech.SelectVoice($zhVoice.VoiceInfo.Name)
    Write-Host "`n使用语音: $($zhVoice.VoiceInfo.Name)"
} else {
    Write-Host "`n警告: 未找到中文语音包，使用默认语音"
}

# 语速和音量
$speech.Rate = 0     # -10 到 10，0 是正常
$speech.Volume = 100  # 0 到 100

# 要生成的语音列表
$voices = @(
    @{ File = "voice_train.wav"; Text = "开火车啦" },
    @{ File = "voice_big3.wav"; Text = "大三元" },
    @{ File = "voice_big4.wav"; Text = "大四喜" },
    @{ File = "voice_small3.wav"; Text = "小三元" },
    @{ File = "voice_flush.wav"; Text = "同花大顺" },
    @{ File = "voice_gift.wav"; Text = "送彩金" },
    @{ File = "voice_lotus.wav"; Text = "九莲宝灯" },
    @{ File = "voice_slam.wav"; Text = "大满贯" },
    @{ File = "voice_kitten.wav"; Text = "小猫变身" },
    @{ File = "voice_spotlight.wav"; Text = "射灯" }
)

Write-Host "`n=== 开始生成语音 ==="
foreach ($v in $voices) {
    $path = Join-Path $outDir $v.File
    $speech.SetOutputToWaveFile($path)
    $speech.Speak($v.Text)
    Write-Host "  已生成: $($v.File)  ->  $($v.Text)"
}

$speech.Dispose()
Write-Host "`n全部完成!"
