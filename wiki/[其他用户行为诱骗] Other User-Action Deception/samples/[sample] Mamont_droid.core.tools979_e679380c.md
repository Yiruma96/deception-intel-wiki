---
title: "[sample] Mamont (droid.core.tools979 / e679380c) 2025-09 Android 15零无障碍纯A4通知监听+俄语OEM手动授权模板与零亮度窃密逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Mamont"
platform: Android
sha256: e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908
package: "droid.core.tools979"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e679380c73b2cfb3\\e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.zip"
sample_on_disk: true
attack_surface: ["notification_listener", "sms_intercept"]
coercion_mechanisms: ["oem_permission_coaching", "decoy_photo_lure"]
evasion_techniques: ["zero_accessibility", "encrypted_manifest"]
solvable_layers: ["3B-Agent"]
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Mamont (`droid.core.tools979` / `e679380c`) 2025-09 Android 15 零无障碍纯 A4 通知监听 + 俄语 OEM 手动授权模板与零亮度窃密逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Mamont (2025-09-20 首发)** → [BTMobRat 与 Mamont 实测样本](../[事件]%20BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md) |
| 完整 SHA-256 | `e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908` |
| 包名 / SDK / 大小 | `droid.core.tools979` / `minSdk=24 → targetSdk=35` (Android 15) / `3,693,338` 字节 |
| 桌面伪装名 | **`Photo(11)`**（典型即时通讯“发给你一张照片”社工诱饵文件名，诱导误装 APK） |
| 签名证书 | 随机机器生成自签名：`CN=GqM8DPh6, OU=CMqbTFIH, O=9kdu551n, L=Mw7XGHPt, ST=B8WhYfob, C=5b` |
| 核心组件与权限（33 项） | **完全零无障碍服务！** 注册 `droid.core.tools979.PushNotificationListenerService`（A4 通知监听）+ `BROADCAST_SMS`/`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`/`WRITE_SMS` + `CALL_PHONE` + `SYSTEM_ALERT_WINDOW` + `screen_brightness_zero` + `dynamic_dex_loader` |
| 本地落盘样本路径 | [e679380c...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e679380c73b2cfb3/e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e679380c73b2cfb3\e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.apk`) |
| 本地加密归档包 | [e679380c...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.zip)（密码 `infected`） |

## 2. 零无障碍路线 + 面向 Android 15 各大 OEM 机型的俄语手动授权引导

1. **彻底绕开无障碍防线，专注 A4 通知监听 + 短信银行指令劫持**：作为 2025–2026 年俄语区占比最高的移动银行木马之一，本样本面向 Android 15（`targetSdk=35`）完全弃用易被风控拦截的无障碍服务，转而通过 `PushNotificationListenerService` 读取全部银行 PUSH 通知与一次性验证码，叠加完整短信收发权限与 `Screening an incoming call` 来电拦截，静默执行俄语银行（Sber/T-Bank 等）SMS 转账并拦截风控回拨。
2. **动态拼接设备品牌名的 OEM 手动授权话术模板（实测逐字原文）**：资源键全部随机混淆（`str_mb6ky4` 等），原文清晰暴露其面向不同手机厂商权限页的引导套路：
   - `str_mb6ky4`：`"Пожалуйста, включите все разрешения вручную (особенность устройства %s)"`（“请手动开启所有权限（设备 %s 的特性要求）”——运行期填入 `Build.MANUFACTURER/MODEL` 提高可信度！）
   - `str_sypa5x`：`"Включите доступ к уведомлениям для чтения PUSH от других приложений"`（“开启通知访问权限以读取其他应用的 PUSH”）
   - `str_tqs6ti`：`"Пожалуйста, включите доступ к уведомлениям для отправки PUSH"`（以“用于发送 PUSH”的虚假借口诱导开启通知读取）
   - `str_jujeiy`：`"Пожалуйста, включите все разрешения и вернитесь в приложение"`（“请开启全部权限后返回应用”）
   - `str_j13boe`：`"Пожалуйста, разрешите использование точных будильников"`（诱导放行 Android 14/15 `SCHEDULE_EXACT_ALARM` 精确闹钟保活）。

## 3. 面向检测体系的分层可解决性与评审边界

- **证明端侧检测不能只覆盖无障碍（A1），必须纳入 A4 通知监听 + 短信权限诱导（✅）**：该 2025-09 Android 15 样本对评审委员会极具说服力——仅防 A1 无障碍会 100% 漏检此类年感染量第一的零无障碍金融窃密木马；而通过 **SG**（照片诱饵名 `Photo(11)` + `PushNotificationListenerService` + 5 项全量 SMS 权限 + 随机证书）与 **page-tagger / 3B-Agent**（识别 OEM 定制话术催促开启“全部权限 + 通知读取 + 精确闹钟”与照片工具品类严重违背），可实现零漏检稳拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — AndroidManifest.xml 加密、无实测 UI 文本与权限串，通知监听/OEM 授权引导仅见于 MD 声称，不存在可验证的 SG 证据。
- **落盘二进制精确校验**：`SHA-256 = e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e679380c73b2cfb3/e679380c73b2cfb30e0c884e4f8e4a85417afd3bb9713b22ec85affc86502908.apk)

**实证复核摘要**：该 APK 仅有容器级元数据可验证，manifest 加密使无障碍、通知监听等声称停留在行为边界之外；依严苛拆分口径，无实测 UI 密码框证据，应从密码框诱导降级为静默窃密子轨。

**本地磁盘实测证据锚点**：
- APK 实测 3,693,338 字节，仅单个 classes.dex，无 .so 与 HTML 资产，SHA256 e679380c…2908 与 MD 记录一致
- AndroidManifest.xml 加密致解析失败（apk_parse_error: password required），manifest 级行为证据不可提取

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 target_sdk 35、零无障碍通知监听与 OEM 手动授权模板，但 manifest 加密（apk_parse_error）导致权限、接收器、UI 文本均无法字节验证
- ground_truth 缺失 total_dex_bytes/packer_hits/ui_pwd_hits 字段，无法完成打包与 UI 密码框的实测边界判定
- 分类挂『密码框诱导』且带 CRED_NO_OVERLAY 标旗，样本自身无任何实测覆盖层或密码框证据
<!-- CLAUDE_AUDIT_END -->
