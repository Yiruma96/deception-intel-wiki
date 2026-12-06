---
title: "[事件] Crocodilus安卓银行木马借无障碍与黑屏遮罩诱导备份助记词"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "西班牙/土耳其/欧美"
date: "2025-03"
tactics: ["Privilege Escalation", "Collection"]
tags:
  - "Hop-37A"
  - "RealWorldCase"
---

# [事件] Crocodilus安卓银行木马借无障碍与黑屏遮罩诱导备份助记词

## 1. 事件摘要与核心载体
ThreatFabric 2025 年 3 月披露的 Crocodilus 借助专有释放器绕过 Android 13+ 受限设置并诱导开启无障碍服务，针对加密钱包弹出“12 小时内不备份助记词将重置应用”的恐吓覆盖层，趁受害者查看助记词时全量截获，并叠加黑屏遮罩与静音窃取 Google Authenticator 验证码。

## 2. 端侧交互行为链（4 阶段）
1. 经恶意广告或钓鱼站点投递专有释放器绕过受限设置并诱导开启无障碍 → 2. 监听银行与加密钱包前台启动并弹出高仿覆盖层窃取密码/PIN → 3. 弹出限期 12 小时备份助记词恐吓文案，诱使受害者打开设置展示助记词被无障碍全量录屏/抓取 → 4. 启动黑屏遮罩与静音远程清空账户。

## 3. 权威披露原话与诱骗信号
> Back up your wallet key in the settings within 12 hours. Otherwise, the app will be reset, and you may lose access to your wallet.

## 4. 3B Agent 端侧防御与检测要点
任何钱包绝不会以弹窗倒计时逼迫在屏幕明文展示助记词；端侧 Agent 识别“加密钱包前台 + 无障碍读取屏幕文本 + 黑屏遮罩”高危链并立即终止。

## 5. 权威一手信源
- [ThreatFabric: Exposing Crocodilus Android Device Takeover Malware](https://www.threatfabric.com/blogs/exposing-crocodilus-new-device-takeover-malware-targeting-android-devices)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Crocodilus_2025Magicstyle33Class_b9ddc7c5|[sample] Android_Crocodilus_2025Magicstyle33Class_b9ddc7c5（2025 Android 15 Crocodilus 33类极简投放壳Magicstyle：AES解密encroc*.enc+十余随机别名）]]（`sha256:b9ddc7c5f9ad` · 本地APK与审计目录已落盘）
