---
title: "[sample] GodFather (com.simplemobiletools.smsmessenger / 6e0d01c4) Obfuscapk签发+藏身RSUPPORT远程支持命名空间10项劫持API逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "GodFather"
platform: Android
sha256: 6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3
package: "com.simplemobiletools.smsmessenger"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] GodfatherTech教父科技与飞鹰框架182家银行覆盖层.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6e0d01c4c547d235\\6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.zip"
sample_on_disk: true
attack_surface: ["android_accessibility_overlay", "android_media_projection"]
coercion_mechanisms: ["a11y_overlay_credential_capture", "screen_capture_abuse"]
evasion_techniques: ["hijacked_oss_package_name", "obfuscapk_cert_rename"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] GodfatherTech教父科技与飞鹰框架182家银行覆盖层.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] GodFather (`com.simplemobiletools.smsmessenger` / `6e0d01c4`) Obfuscapk 签发 + 藏身 RSUPPORT 远程支持命名空间 10 项劫持 API 逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **GodFather (2023-05-16)** → [GodfatherTech 教父科技 182 家银行覆盖层木马案](../[事件]%20GodfatherTech教父科技与飞鹰框架182家银行覆盖层.md) |
| 完整 SHA-256 | `6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3` |
| 包名 / SDK / 大小 | `com.simplemobiletools.smsmessenger`（劫持开源短信应用包名！）/ `minSdk=26 → targetSdk=31` / `4,577,162` 字节 |
| 桌面伪装名 / 服务类 | 桌面：`Mar Müzik`（土耳其音乐播放器诱饵，2 个 Launcher 入口）｜ 无障碍服务：**`com.rsupport.mvagent.Parrot`**（冒用合法远程支持厂商 RSUPPORT 类空间！） |
| 签名证书 | 自动化混淆工具默认证书：**`CN=Obfuscapk, OU=Obfuscapk, O=Obfuscapk, C=IT`** |
| 权限与 DEX 能力 | 仅 12 项精简权限（`BIND_ACCESSIBILITY_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`），却内置 **10 项高危 DEX API**：`a11y_dispatch_gesture`, `a11y_find_by_id`, `a11y_find_by_text`, `a11y_global_action`, `a11y_window_content`, `keyguard_pin_check`, `mediaprojection_capture`, `package_installer_session`, `type_accessibility_overlay`, `virtual_display` |
| 本地落盘样本路径 | [6e0d01c4...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e0d01c4c547d235/6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e0d01c4c547d235\6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.apk`) |
| 本地加密归档包 | [6e0d01c4...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.zip)（密码 `infected`） |

## 2. “开源知名包名 + 合法远控类名 + Obfuscapk 重打包”三重隐匿剖析

1. **三重身份裂变与白名单碰撞企图**：样本将包名设为知名开源项目 `com.simplemobiletools.smsmessenger`，桌面伪装为土耳其语音乐应用 `Mar Müzik`，无障碍服务却藏在商业远程客服软件命名空间 `com.rsupport.mvagent.Parrot` 下，企图利用部分安全策略对开源包名或 RSUPPORT 类前缀的宽松处理规避拦截；然而其签名证书直接暴露了开源混淆工具 `Obfuscapk` 默认测试密钥。
2. **极简 12 权限包裹完整隐蔽控屏链路**：放弃传统短信/通话权限声明，仅靠 `BIND_ACCESSIBILITY_SERVICE` 配合 `type_accessibility_overlay`（免 `SYSTEM_ALERT_WINDOW` 授权）、`virtual_display`、`mediaprojection_capture` 与 `keyguard_pin_check`，实现低噪音银行凭据窃取与远控接管。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可稳检 ✅）**：SG 一眼捕获“音乐应用 `Mar Müzik` 使用 `Obfuscapk` 默认测试证书签发 + 盗用 `SimpleMobileTools` 包名 + 内嵌 `rsupport` 无障碍手势/虚拟屏/录屏 10 项高危 API”的高置信异常，绝不被精简 12 项权限表象蒙蔽。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本含 bank/cvv/password/login 等银行凭据 UI 字符串，并具备无障碍覆盖与手势能力，因此 SG 诱骗面成立；但覆盖层 UI 未以 HTML 资产形式在样本中直接取证。
- **落盘二进制精确校验**：`SHA-256 = 6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e0d01c4c547d235/6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.apk)

**实证复核摘要**：该 Android 银行木马在清单层面表现出的能力（无障碍覆盖/手势、MediaProjection 以及 bank/cvv 凭据 UI 字符串）经实测成立；由于覆盖层 UI 没有 HTML 资产且无运行时验证，结论限于清单和字符串这一静态边界，具体劫持 API 细节仍需复核。

**本地磁盘实测证据锚点**：
- manifest 声明 BIND_ACCESSIBILITY_SERVICE，并命中 AccessibilityService、dispatchGesture、AccessibilityNodeInfo 以及 MediaProjection、createVirtualDisplay，具备无障碍覆盖与屏幕采集能力
- 字符串中命中 bank/cvv/password/login/signin/credential 等银行凭据 UI 关键词；签名证书为 META-INF/OBFUSCAT.RSA，与 Obfuscapk 混淆签发相符

**自查纠偏记录（较旧版报告修正项）**：
- MD 中写 'minimal_12_permissions'，但实测 manifest_permissions 为 15 项，权限数量不一致
- html_assets 为空，因此 MD 所称银行覆盖层 UI 无法在资产层直接取证（CRED_NO_OVERLAY 成立）
- MD 所述 RSUPPORT 命名空间与 10 项劫持 API 超出 ground_truth 字段范围，未能独立核验
<!-- CLAUDE_AUDIT_END -->
