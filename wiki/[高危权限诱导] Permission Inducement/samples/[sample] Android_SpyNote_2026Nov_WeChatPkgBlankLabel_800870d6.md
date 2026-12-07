---
title: "[sample] Android_SpyNote_2026Nov_WeChatPkgBlankLabel_800870d6（2026-11-19 SpyNote仿冒微信官方包名com.tencent.mm：空白应用名+99项全量高危权限+印度地下证书）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79
archive_sha256: 5330bbe0c37c50c1c7d094ec4989d9fb7ba941e284d5eee78f4e59f04521734f
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\800870d676328641\\800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["accessibility_hijack", "superapp_impersonation"]
coercion_mechanisms: ["fake_wechat_identity", "blank_label_hiding"]
evasion_techniques: ["zero_dex_payload_staging", "maximal_permission_request"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — dex_count=0、无任何可执行代码，按边界铁律不标 SG；仅 manifest 级声明可读，不足以静态定性。
- **落盘二进制精确校验**：`SHA-256 = 800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/800870d676328641/800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.apk)

**实证复核摘要**：实测为 3.1 MB、714 条目但零 DEX 的 APK，manifest 级可见无障碍服务声明、悬浮窗与短信/安装包权限，与 SpyNote 仿冒微信画像吻合；但无可执行代码，MD 的 99 权限与运行时远控表述超出静态边界，保留样本并重写为 manifest 证据口径。

**本地磁盘实测证据锚点**：
- 实测 APK 3,101,291 字节、714 条目、dex_count=0（无 classes.dex），含 META-INF/CERT.RSA，按静态边界不能进入代码级判定。
- manifest/a11y 扫描命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、REQUEST_INSTALL_PACKAGES、READ/RECEIVE/SEND_SMS、QUERY_ALL_PACKAGES 及 login UI 字符串。

**自查纠偏记录（较旧版报告修正项）**：
- dex_count=0、无 classes.dex，MD 所述无障碍远控与 99 项全量权限的代码级实现不可复核，仅 manifest 级命中可见。
- manifest_permissions 实测列表被截断，无法核对「99 项」计数；PACKED_OR_ZERO_DEX 与 DUP_PKG_CLUSTER 标志与实测一致，提示需去重。
<!-- CLAUDE_AUDIT_END -->
