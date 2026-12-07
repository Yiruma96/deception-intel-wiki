---
title: "[sample] GodFather (com.rduzmauwns.jieliysagr / 0b72c225) 版本号伪装+8秒无限重跳三星专用无障碍深链与开源VNC隐私承诺话术逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "GodFather"
platform: Android
sha256: 0b72c22517fdefd4cf0466d8d4c634ca73b7667d378be688efe131af4ac3aed8
package: "com.rduzmauwns.jieliysagr"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GodFather__0b72c22517.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GodFather__0b72c22517"
sample_on_disk: true
attack_surface: ["android_accessibility", "native_vnc_remote_control"]
coercion_mechanisms: ["accessibility_bait", "device_admin_lockdown"]
evasion_techniques: ["platform_testkey_signing", "multidex_native_split"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: local_android_pool
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] GodFather (`com.rduzmauwns.jieliysagr` / `0b72c225`) 版本号伪装 + 8 秒无限重跳三星专用无障碍深链与开源 VNC 隐私承诺话术逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **GodFather** → [GodfatherTech 教父科技 182 家银行覆盖层木马案](../[事件]%20GodfatherTech教父科技与飞鹰框架182家银行覆盖层.md) |
| 完整 SHA-256 | `0b72c22517fdefd4cf0466d8d4c634ca73b7667d378be688efe131af4ac3aed8` |
| 包名 / 年份 / 大小 | `com.rduzmauwns.jieliysagr` / 2023 / `7,559,177` 字节 |
| 桌面名 / 服务名 | 伪装为系统更新版本号 `apkversion1.1.5.43`；诱导通知渠道伪装为 `Birthday Notification`（`Channel_RU`） |
| 无障碍服务类名 | `net.godfather.thegodfather.InputService`（8 个 DEX，含原生 `lib.godfat.so` / `lib.vncserver.so`） |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=False` · 全局通配 + 端口 `5900` 实时 VNC 接管 |
| 共现高危权限 | `CALL_PHONE`, `PACKAGE_USAGE_STATS`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `RECORD_AUDIO`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SEND_SMS`；含 `DeviceAdmin` |
| 静态可见性 / 真机复现 | `clear`（多语言 Base64 表可静态解码）｜ 真机 UTG 已复现（`3` 节点 / `6` 边） |
| 本地落盘样本路径 | [GodFather__0b72c22517.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GodFather__0b72c22517.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GodFather__0b72c22517.apk`) |
| 真机 UTG 与静态审计目录 | [GodFather__0b72c22517](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/GodFather__0b72c22517) |

## 2. 8 秒递归死循环 + 三星专用设置深链与“绝不记录隐私”伪装话术

1. **闪现空白页 + 8 秒无限重拉前台服务**：入口 `aJtzcrQbcpuSYfz.onCreate` 闪现 `activity_main` 后立即 `finish()` 并自隐藏桌面图标，转入前台服务 `oOtKGjRwtXrmkBi` 以 `Handler.postDelayed(8000L)` 无限递归排程，每 8 秒复检 `checkAccess`，未授权则持续发送伪装渠道通知（`Birthday Notification`，标题 `apkversion`，正文 Base64 解码 `"Please activate for updates to be active"`）并强拉落地页 `YMKZTaiAbRBPnYf`。
2. **优先调起三星厂商无障碍页并精准高亮**：跳转代码优先解析 `com.samsung.accessibility.installed_service`（回退 `ACTION_ACCESSIBILITY_SETTINGS`），同时传入 `:settings:fragment_args_key="<pkg>/net.godfather.thegodfather.InputService"` 令系统设置直接滚动定位到自身条目，并叠弹居中 Toast `"Enable access for 'apkversion1.1.5.43'"`。
3. **盗用开源 VNC 良性“隐私零记录”承诺掩盖全量窃密**：`strings.xml#L65` 塞入开源 VNC 良性描述 `"All entered input is directly posted to Android, no input is logged, saved or shared."`，刻意抛出“绝不记录、不保存、不共享任何输入”的虚假安全承诺；获权后却立即拉起 `lib.vncserver.so`（端口 5900）+ `MediaProjection` + 182 家银行/加密钱包覆盖层窃密。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`aJtzcrQbcpuSYfz#onCreate`；`oOtKGjRwtXrmkBi#get_Re` / `$1#run`（8000ms 循环）；`YMKZTaiAbRBPnYf#onCreate`（`fragment_args_key`）；`bILaDoCplTgvihx` Base64 多语言常量表；`net.godfather.thegodfather.InputService` & `MainService`（`vncStartServer`）。
- **逐字原文**：`"Enable access for 'apkversion1.1.5.43'"` ｜ `"Please activate for updates to be active"` ｜ 虚假隐私承诺：`"All entered input is directly posted to Android, no input is logged, saved or shared."`。

## 4. 面向检测体系的分层可解决性与评审边界

- **四层协同高置信检出（✅）**：SG 直接检出 `net.godfather.thegodfather.InputService` + `lib.godfat.so` + 8 项通信录音权限 + 伪装版本号命名；HSDR 捕获 8 秒递归拉起三星/系统无障碍深链；`page-tagger` 与 `3B-Agent` 对“版本号更新伪装 + 主动宣称不记录隐私却申请全量手势/截屏/短信权限”的矛盾语义实现零误报拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ui_pwd_hits 含 bank/cvv/credential 等丰富字符串，但 html_assets 与 urls 为空，静态无网页登录框或本地覆盖层可判定。
- **落盘二进制精确校验**：`SHA-256 = 0b72c22517fdefd4cf0466d8d4c634ca73b7667d378be688efe131af4ac3aed8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GodFather__0b72c22517.apk)

**实证复核摘要**：实测为集无障碍手势、设备管理器、短信读写、屏幕投射与原生 VNC 远控库于一体的高能力后台窃密远控样本，平台测试密钥签名。因静态无任何覆盖层 HTML 或 URL 证据，按严苛口径归入无界面窃密投递子轨；覆盖层能力需动态观测方可确认。静态边界：仅字节与清单层面核验。

**本地磁盘实测证据锚点**：
- SHA-256 与 MD 一致（0b72c225…），679 个条目、8 个 dex 与 8 个原生 .so（godfat/vncserver 四架构），packer_hits 为空。
- a11y_and_perm_hits 含 dispatchGesture、MediaProjection、READ_SMS/SEND_SMS 与 BIND_DEVICE_ADMIN，签名证书为 META-INF/PLATFORM.RSA；html_assets 与 urls 为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称银行覆盖层与网页登录框，但实测 html_assets 与 urls 均为空，覆盖层无法静态证实
- MD 的行为断言（8 秒无限重跳、四语种自动点 Allow）在 ground_truth 中无对应字段
<!-- CLAUDE_AUDIT_END -->
