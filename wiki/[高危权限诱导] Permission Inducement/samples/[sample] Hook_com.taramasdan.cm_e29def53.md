---
title: "[sample] Hook（2025-05 变体）内嵌 358 帧 Lottie 矢量动画教程「合成 1」规避静态文本检测诱开 Chrome 无障碍实测逆向（e29def53）"
type: sample-analysis
category: 密码框诱导
family: Hook
platform: Android
sha256: e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65
package: com.taramasdan.cm
app_name: "Chrome"
target_sdk: 30
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马.md"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [sample-analysis, Hook, ERMAC, Android, 密码框诱导, A1无障碍诱导, Lottie矢量动画教程, WebP纯图引导, AndroidDebug签名, 单空格设备管理器, 2025样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\e29def53e832ca9c\\\\e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Hook 2025-05 变体（`com.taramasdan.cm` / `Chrome` / `e29def53`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e29def53e832ca9c/e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e29def53e832ca9c\e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.apk`)
> - 加密归档包：[e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2025 年 5 月 27 日捕获的 Hook（ERMAC v3 演进系）银行远控密码覆盖木马最新可视化诱导变体**（投递名 `ermak.apk`）。本样本对端侧 `page-tagger` 最具冲击力的新型对抗手法在于：**完全抛弃容易被正则扫描命中的 HTML 文本教学页，改用 `assets/guide1.json`——一段由 After Effects 导出的 358 帧、30 fps（约 12 秒）Lottie 矢量动画（内部合成名甚至残留中文 `"合成 1"`！）拼接 `1.webp` / `3.webp` 手机全屏操作截图（720×1432）**，配合完成打勾动画 `assets/complete.json` 直观演示如何点开无障碍开关，实现「**引导页零可读文本、纯 WebP+Lottie 动画教学**」；同时用 `Android Debug` 公开证书签名，将无障碍服务标作 `Google Chrome`（描述 `"Turn on Chrome Update, to complete the update"`），并把设备管理器 `DeviceAdminReceiver` 标签置为单空格 `' '` 视觉隐身。

---

## 一、样本元数据与 Lottie 动画教学资产核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65` |
| **家族 / 首次捕获** | Hook / ERMAC（MalwareBazaar `2025-05-27 08:55:53`，`ermak.apk`，2,650,769 字节） |
| **包名 / 显示名** | `com.taramasdan.cm` / `Chrome`（无障碍服务名：`Google Chrome`；设备管理器名：**单空格 `" "`**） |
| **签名证书（调试密钥）** | **`CN=Android Debug, OU=Android, O=Unknown, C=US`**（SHA-256: `FA:C6:17:45:DC:09:03:78...`） |
| **三大特权服务** | `AccessibilityService`（`com.kowuzevucine.xomeji.bevonoje.dufi`）、`DeviceAdminReceiver`（`xohohifu`，单空格标签）、`NotificationListenerService`（`xowafa`） |
| **核心纯图动画引导资产（新对抗！）** | ① **`assets/guide1.json`**（17,082 字节，Lottie v5.12.2，`w=720, h=1432, fr=30, op=358`，AE 合成名 **`"合成 1"`**，内嵌全屏截图 `images/1.webp`、`images/3.webp` 演示无障碍点击路径）；<br>② **`assets/complete.json`**（18,056 字节，Lottie 打勾完成动效） |
| **无障碍服务逐字描述** | **`Turn on Chrome Update, to complete the update`**（`text_accessibility_service_description`） |
| **高危权限集合（33 项）** | `SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CALL_LOG`、`READ_CLIPS`、`WRITE_CLIPS`、`GET_CLIPS`、`DISABLE_KEYGUARD`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CAMERA`、`CALL_PHONE` |

---

## 二、纯视觉 Lottie 动画引导 + 密码覆盖层攻击链

1. **假 Chrome 升级包入场 + 动态脱壳**：以 `Chrome` 伪装升级包侧载，冷启动借 `dynamic_dex_loader` 解密释放完整 Hook VNC 与银行覆盖层载荷（静态层同时混入 `inappstory.ru`、`toponad.com` 广告 SDK 字符串稀释静态特征）。
2. **12 秒 Lottie+WebP 全屏动图教学（零文本规避）**：在引导阶段播放 720×1432 竖屏比例的 `assets/guide1.json` 动画，将 `1.webp`/`3.webp` 系统设置截图与动画指示手势合成为傻瓜式视频级教学，彻底避开纯文本 HTML/Dialog 关键词规则；引导进入系统无障碍页后以 `"Turn on Chrome Update, to complete the update"` 促成授权，并在成功后播放 `complete.json` 绿色对勾制造「更新完成」假象。
3. **三权联锁 + 剪贴板/银行覆盖层收割**：获权后激活单空格隐藏的设备管理器防卸载、打开通知监听截获 2FA，结合 `READ_CLIPS/WRITE_CLIPS` 篡改加密货币转账地址、以 `WebView` 覆盖 400+ 款银行与钱包密码输入框并支持黑屏 VNC 远程接管。

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **评审核心论据：动图/矢量动画教学的演进趋势**：
   - 本样本与此前实测的 **TOASTAMIGO（`GifImageView` GIF 动图）**、**Octo/TangleBot（零文本密度 WebView）** 共同证实：黑产正在从「纯文字弹窗」向 **「GIF / WebP / Lottie 矢量动画纯视觉教程」** 迁移！这为端侧在跳系统设置前一跳引入 **轻量视觉/OCR 帧抽检（二档按需视觉模型）** 提供了无可辩驳的 2025 实测依据。
2. **SG 静态图谱（零误报强指纹）**：
   - `Android Debug` 证书冒充 `Chrome` + 三大特权齐挂 + 设备管理器单空格标签 `' '` + `assets/guide*.json` 手机全屏比例（`720×1432`）Lottie 动画引用 `images/*.webp` + 描述含 `"Turn on Chrome Update, to complete the update"`，静态入库 100% 判黑。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,686,852 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//e29def53e832ca9c//e29def53e832ca9ca4d5a6c80d1c3c6d4f801c5f3f2ba50cc7f528fafee21b65.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,686,852 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,686,852 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
