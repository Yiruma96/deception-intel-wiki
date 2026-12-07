---
title: "[sample] SpyAgent (yps.eton.application / 0277b538) 阿拉伯语来电识别零文案串联设备管理员与无障碍全量键盘记录逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "SpyAgent"
platform: Android
sha256: 0277b5385bcc033e01966990d356dc643814828e23c4a51be3bc7d1629545c5c
package: "yps.eton.application"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyAgent伪装政务银行与流媒体应用诱授相册权限并用OCR窃助记词.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyAgent__0277b5385b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyAgent__0277b5385b"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyAgent伪装政务银行与流媒体应用诱授相册权限并用OCR窃助记词.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] SpyAgent (`yps.eton.application` / `0277b538`) 阿拉伯语来电识别零文案串联设备管理员与无障碍全量键盘记录逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **SpyAgent** → [SpyAgent 伪装实用工具窃密案](../[事件]%20SpyAgent伪装政务银行与流媒体应用诱授相册权限并用OCR窃助记词.md) |
| 完整 SHA-256 | `0277b5385bcc033e01966990d356dc643814828e23c4a51be3bc7d1629545c5c` |
| 包名 / 年份 / 大小 | `yps.eton.application` / 2018 / `2,493,422` 字节 |
| 桌面名 / 服务名 | 阿拉伯语 `كشف رقم واسم المتصل المجهول`（意为“识别未知来电号码与姓名”） |
| 无障碍服务类名 | `yps.eton.application.k`（**完全不声明 accessibility-service XML 与 description**） |
| 静态能力位 | `canRetrieveWindowContent=False` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听全量键盘/界面输入并按 `key_logger` 格式回传 |
| 共现高危权限 | `CALL_PHONE`, `CAMERA`, `PROCESS_OUTGOING_CALLS`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `RECORD_AUDIO`, `SEND_SMS`, `SYSTEM_ALERT_WINDOW`, `WRITE_SETTINGS` |
| 静态可见性 / 真机复现 | `clear`（含 `res/raw` 内嵌二阶段合法诱饵 APK）｜ 真机 UTG 已复现（`5` 节点 / `4` 边，拒权结果：`RELAUNCHED_A11Y_SETTINGS`） |
| 本地落盘样本路径 | [SpyAgent__0277b5385b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyAgent__0277b5385b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyAgent__0277b5385b.apk`) |
| 真机 UTG 与静态审计目录 | [SpyAgent__0277b5385b](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/SpyAgent__0277b5385b) |

## 2. 零文案透明直跳链与真机拒权再拉起实证

1. **透明空 Activity + 嵌包安装诱饵**：入口 `yps.eton.application.M` 使用 `Theme.Translucent.NoTitleBar` 且完全不调用 `setContentView()`（全包无 Dialog/WebView/悬浮指引），冷启动先在后台线程 `M$1` 尝试从 `res/raw` 释放并拉起安装内嵌的二阶段诱饵 APK（`كشف المتصل المجهول_8.0_apk-dl.com`）转移受害者注意力。
2. **设备管理员 → 无障碍“拒绝无效”强串联（UTG Step 2–4）**：`M.onCreate` 直接拉起系统 `ADD_DEVICE_ADMIN`（`ADD_EXPLANATION=""` 留空，索取清除全部数据与锁屏能力）；在 `M.onActivityResult` 中，`if (resultCode == -1) a(); else a();` 两个分支完全等价——无论用户同意还是点 `Cancel` 拒绝设备管理器，都会立刻由 `M#a()` 禁用自身桌面图标并直跳 `ACTION_ACCESSIBILITY_SETTINGS`！真机测试实证：在无障碍列表拒权后 +2.0s 仍触发 `RELAUNCHED_A11Y_SETTINGS`。
3. **无 `canRetrieveWindowContent` 亦实现全量键盘窃密**：服务 `k` 未在 XML 中开启 `canRetrieveWindowContent`，但通过 `onAccessibilityEvent` 直接采集每个应用的控件文本与时间戳，按 `Package Name:= %s ... Text:= %s ... ###--- End ---###` 及 `key_logger` 标记外传至 `samire[.]ddns[.]net:2020`。

## 3. 代码锚点与逐字证据

- **关键代码锚点**：`yps.eton.application.M#onCreate` / `M#b` / `M#onActivityResult` / `M#a`；`yps.eton.application.k#onAccessibilityEvent`；`res/values/strings.xml`（`host=samire[.]ddns[.]net,2020`、`group_properties=11111110`）。
- **逐字证据**：阿拉伯语伪装名 `"كشف رقم واسم المتصل المجهول"`；系统设备管理页实测 `"Erase all data / Lock the screen"`；内部硬编码上报格式 `"key_loggerfxf0x4x4x0fxfonlinec0c1c3a2c0c1c"`。

## 4. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可稳检 ✅；纯单页文本检测易失效 ⚠️）**：因为应用内**没有任何一句话的引导文案（Zero-Text Jump）**，单纯对应用内界面做文本 NLP 分类无法触发；但 **HSDR** 在动作时序上可直接捕获“透明空 Activity 0 步链式拉起 `DeviceAdmin` → 拒绝后立即无条件跳 `ACCESSIBILITY_SETTINGS` + 自禁用桌面入口”，叠加 **SG** 的 10 项全量隐私权限与 `res/raw` 嵌包 APK 特征可 100% 检出。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 651,600 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 0277b5385bcc033e01966990d356dc643814828e23c4a51be3bc7d1629545c5c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyAgent__0277b5385b.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 651,600 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 651,600 字节），packer_hits 为空，AndroidManifest 声明 33 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
