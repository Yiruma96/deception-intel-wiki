---
title: "[sample] Android_SpyNote_2026Nov_WeChatPkgBlankLabel_800870d6（2026-11-19 SpyNote仿冒微信官方包名com.tencent.mm：空白应用名+99项全量高危权限+印度地下证书）"
category: 高危权限诱导
platform: Android/APK
family: SpyNote
sha256: 800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79
archive_sha256: 5330bbe0c37c50c1c7d094ec4989d9fb7ba941e284d5eee78f4e59f04521734f
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\800870d676328641\800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_accessibility_hijack
  - official_superapp_package_impersonation_wechat
coercion_mechanisms:
  - blank_empty_app_label_hiding
  - wechat_package_trust_impersonation
evasion_techniques:
  - empty_app_name_launcher_stealth
  - 99_permission_maximalist_request
  - underground_indian_self_signed_cert
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] Android_SpyNote_2026Nov_WeChatPkgBlankLabel_800870d6（2026-11-19 SpyNote仿冒微信官方包名com.tencent.mm：空白应用名+99项全量高危权限+印度地下证书）

> **一句话画像**：**2026-11-19** 捕获的 `SpyNote` 远控实样（3.10 MB）：直接盗用微信官方包名 **`com.tencent.mm`** 并将应用显示名称置空（`app_name=`），一次性声明 **99 项权限**（覆盖后台定位、录音输出、NFC、全盘存储、通话接管与无障碍服务 `genoms.filter.mega.ClassGen12`），签名证书暴露印度拉贾斯坦邦地下自签身份（`CN=Astra sig, O=Sms I think, L=Jaipur, IN`）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `SpyNote` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `33adf4fbef55a950720aa96a757a816d.apk` / `2026-11-19` / `3,101,291` 字节 |
| 包名 / 显示名 / TargetSDK | `com.tencent.mm` / `''` / `SDK 25` |
| 权限数 / 无障碍 / 设备管理 / VPN | `99` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: Astra sig, Organizational Unit: Hello , Organization: Sms I think , Locality: Jaipur, State/Province: Rajeshthan, Country: IN` |
| 本地解包实体路径 | [800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/800870d676328641/800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\800870d676328641\800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.apk`) |
| 本地加密归档包（密码 `infected`） | [800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip`) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **国民级超级应用包名直接仿冒（`com.tencent.mm`）**：与正版微信官方签名完全背离，采用明显手工填写的地下测试证书（`O=Sms I think, OU=Hello, L=Jaipur, ST=Rajeshthan`），且 `targetSdk=25` 刻意降级规避新版 Android 运行时限制。
- **空应用名视觉隐匿 + 99 项权限极限声明**：安装后桌面与已下载无障碍服务列表中几乎不可见文字标题，大幅增加普通用户排查卸载难度；实测与本库 3–4 权限极简木马（`TrickMo`/`Brata`）形成强烈两极对比。
- **无障碍入口绑定**：清单声明无障碍组件 `genoms.filter.mega.ClassGen12`，结合 `MANAGE_EXTERNAL_STORAGE`、`CAPTURE_AUDIO_OUTPUT`、`ANSWER_PHONE_CALLS` 实现全链路远控窃密。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, official_superapp_package_impersonation_wechat`
  - 诱导/胁迫机制：`blank_empty_app_label_hiding, wechat_package_trust_impersonation`
  - 规避与对抗特征：`empty_app_name_launcher_stealth, 99_permission_maximalist_request, underground_indian_self_signed_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：端侧头部应用「包名—官方签名指纹」强绑定库可在安装前瞬间检出 `com.tencent.mm` 与 `CN=Astra sig` 签名失配，并叠加 `app_name` 为空 + `targetSdk=25` + 99 项高危权限直接定性阻断。
  - **HSDR（高敏行为识别）**：拦截无合法签名的空标题组件申请 `BIND_ACCESSIBILITY_SERVICE` 及通话/录音接管。
  - **page-tagger / 3B-Agent**：在系统无障碍列表识别异常空白服务项并向用户高亮真实包名与非官方签名风险。
