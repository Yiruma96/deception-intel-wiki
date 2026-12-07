---
title: "[sample] AtomicStealer (99410c62) 2026-10 链接Security与CoreGraphics框架的1.23MB双架构Ad-Hoc窃密Mach-O逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "AtomicStealer"
platform: macOS
sha256: 99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e
package: "845136acb46d43332706772525e0addc00c97533"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\99410c62ffbaf607\\\\99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.zip"
sample_on_disk: true
attack_surface: ["macos_stealer_binary", "security_framework_keychain"]
coercion_mechanisms: ["silent_credential_harvest"]
evasion_techniques: ["macho_fat_universal", "base64_encrypted_string_table"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 密码框诱导
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI CustomDialog 假系统密码框（伪造 UserIAM 认证宿主，标题仿「系统偏好设置」）；另可加演黑2B·ohos.permission.ACCESS_USER_FULL_DISK 全盘访问过权索取与黑3·冷启动假报错跳 openPermissionOnSetting（pt_dossier 映射行为1A/2/3）"
---
# [sample] AtomicStealer (`99410c62`) 2026-10 链接 `Security` 与 `CoreGraphics` 框架的 1.23 MB 双架构 Ad-Hoc 窃密 Mach-O 逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **AtomicStealer (2026-10-09)** → [AMOS 搜索广告与死循环假系统密码框案](../[事件]%20Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md) |
| 完整 SHA-256 | `99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e` |
| 二进制架构与体积 | **Mach-O Universal Fat (2 架构)** / `1,232,160` 字节 ｜ Ad-Hoc 签名（`flags=0x2`），Identifier 为 40 位随机哈希 `845136acb46d43332706772525e0addc00c97533` |
| 显式链接系统框架 | `Security.framework`, `CoreGraphics.framework`, `CoreServices.framework`, `CoreFoundation.framework`, `libc++.1.dylib`（含 `@rpath/../PrivateFrameworks`） |
| 本地落盘样本路径 | [99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/99410c62ffbaf607/99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\99410c62ffbaf607\99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho`) |
| 本地加密归档包 | [99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.zip)（密码 `infected`） |

## 2. 原生框架直连特征与字符串全量密文化剖析

与仅链接 `libc++`、纯靠外部 `osascript` 的轻量变体（如 `Banshee f3309b78`、`Odyssey 873bbc32`）不同，本 2026-10 AtomicStealer 变体在 Mach-O Load Command 中直接动态链接 **`Security.framework`**（钥匙串与认证接口）、**`CoreGraphics.framework`**（屏幕截图/图形界面感知）与 **`CoreServices.framework`**，说明其已具备不完全依赖命令行子进程的进程内原生凭据/屏幕采集能力，同时通过密集加密字符串块彻底隐藏静态 IOC。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（可稳检 ✅）**：SG 捕获“Ad-Hoc 哈希命名可执行文件 + 直连 `Security`/`CoreGraphics` 敏感框架 + 高密度密文字符串表”；运行时层结合窗口宿主认证校验与 `login.keychain-db`/浏览器凭据读取行为阻断即可完整覆盖。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 未实测到任何明文诱骗 UI 文案或假密码弹窗证据，字符串表为高熵加密且 urls 为空，SG 静态层不可取证，故不标 SG。
- **落盘二进制精确校验**：`SHA-256 = 99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//99410c62ffbaf607//99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho)

**实证复核摘要**：样本为 macOS AtomicStealer 系 FAT Mach-O，引用 Security[.]framework 并携带加密字符串表，行为面符合静默凭据窃取器；但二进制高度不透明，未实测到假密码弹窗等 UI 诱骗证据，按严苛口径重分类为 silent_infostealer_dropper。静态边界：opaque_binary_behavior_only，结论仅基于元数据与行为面推断。

**本地磁盘实测证据锚点**：
- Mach-O 通用二进制（magic cafebabe 双架构），大小 1,232,160 字节，printable_ratio 仅 0.001；8340 条字符串多为高熵 base64 串，仅见 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 等明文框架路径。
- 实测 urls 为空、has_pwd_input=false，ui_pwd_hits 仅 'cvv'，无任何可验证的假密码弹窗界面或 C2 地址。

**自查纠偏记录（较旧版报告修正项）**：
- MD 自述‘死循环系统密码框’并标注 macos_fake_password_dialog，但 ground_truth has_pwd_input=false、ui_pwd_hits 仅命中 'cvv'，无 UI 密码框实测证据，不满足 [密码框诱导] 严苛拆分口径。
- MD 声称 SG 与 page-tagger 可解；样本为 FAT Mach-O、printable_ratio=0.001、字符串表高熵加密且 urls 为空，SG 与 page-tagger 均无法取证。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI CustomDialog 假系统密码框（伪造 UserIAM 认证宿主，标题仿「系统偏好设置」）；另可加演黑2B·ohos.permission.ACCESS_USER_FULL_DISK 全盘访问过权索取与黑3·冷启动假报错跳 openPermissionOnSetting（pt_dossier 映射行为1A/2/3）
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] AppleScript「display dialog」系统级模态（NSAlert 风格）；标题伪装「System Preferences」；正文大意为「为继续打开应用需更新系统设置，请输入登录密码」；Secure 输入框 + 确定/取消按钮，密码错误循环重弹；[实测字节] 仅能证实 Security/CoreGraphics/CoreServices 框架链接与 ad-hoc 签名，静态无可读逐字文案。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 单文件 fat Mach-O（x86_64+arm64，1,232,160 B），deep_gt 中 dmg/xar_pkg 均为 null，无安装包外壳；MD 记录归档名 AtomicStealer.zip，以「安全软件/安全框架」主题诱使双击运行。
- Step 2 (身份伪装/绕过): CodeDirectory 为 ad-hoc（signing_id=845136acb46d43332706772525e0addc00c97533），certs 与 entitlements 全空，无 Apple 公证；无 ObjC 类，链接 Security/CoreGraphics/CoreServices 伪装为系统安全组件并规避传统签名检测。
- Step 3 (诱骗界面与交互): [同族参考] 运行后弹高仿系统密码框（AppleScript display dialog），标题仿系统偏好设置，要求输入登录密码，输错循环重弹；本样本因字符串加密无法静态取到逐字文案。
- Step 4 (关键系统API/命令调用): [同族参考] 以 osascript 弹框、dscl -authonly 校验密码、Security.framework 枚举钥匙串；[实测字节] LC_SYMTAB 链接 Security 与 CoreServices 框架，具备钥匙串访问与系统信息能力。
- Step 5 (窃密/持久化/外传): [同族参考] 校验通过后窃取 login.keychain-db、浏览器 Cookie 与加密钱包并打包外传；api_symbols/high_value_strings/urls 全空，外传端点与持久化细节不可静态证实。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O fat 双架构：x86_64 + arm64，1,232,160 B，ncmds=21，LC_SYMTAB 符号数 39
- 链接框架：CoreFoundation / CoreGraphics / CoreServices / Security（Security 直指钥匙串访问面）
- CodeDirectory：signing_id=845136acb46d43332706772525e0addc00c97533，adhoc=true，entitlements=[]，certs=[]
- objc_classes=[]、objc_methods=[]、api_symbols=[]、high_value_strings=[]、urls=[]（符号与明文字符串面近乎为空）

> **静态 vs 动态边界诚实声明**：架构、框架链接、ad-hoc CodeDirectory 由 Mach-O 字节直接证实；但 api_symbols 与 high_value_strings/urls 全为空，符号导入面近乎剥空，假密码框逐字文案、AppleScript 载荷与外传端点无法纯静态还原，均按 pt_dossier（match_type=family_reference_only）与 Atomic 家族动态行为标注为同族参考。
<!-- HARMONYOS_REPRO_END -->
