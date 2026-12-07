---
title: "[sample] Banshee (Chrome_6.53 / f3309b78) 2026-12-03 仿冒Chrome Ad-Hoc双架构极简Mach-O全密文窃密器逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Banshee"
platform: macOS
sha256: f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff
package: "Chrome_6.53"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\f3309b78a408a62d\\\\f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip"
sample_on_disk: true
attack_surface: ["macos_macho_stealer", "opaque_credential_theft"]
coercion_mechanisms: ["no_verified_ui_lure"]
evasion_techniques: ["universal_fat_macho", "full_string_encryption"]
solvable_layers: ["HSDR"]
track: 密码框诱导
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI CustomDialog 假系统密码框，标题逐字还原「System Preferences」；投递侧以「Chrome 更新包」命名与签名标识仿冒 Chrome 品牌（黑5 轻量马甲质感可叠加）"
---
# [sample] Banshee (`Chrome_6.53` / `f3309b78`) 2026-12-03 仿冒 Chrome Ad-Hoc 双架构极简 Mach-O 全密文窃密器逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **Banshee Stealer (2026-12-03 首发)** → [Banshee 复用 XProtect 算法规避检测案](../[事件]%20Banshee%20macOS窃密器复用Apple%20XProtect加密算法规避检测.md) |
| 完整 SHA-256 | `f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff` |
| 伪装文件名与架构 | `Chrome_6.53` / **Mach-O Universal Fat (2 架构)** / `235,504` 字节 |
| 代码签名与静态特征 | 纯 Ad-Hoc 签名（`flags=0x2`，Identifier 伪造为 **`Chrome-55554944d75614fff18d3265bee868443f9285e3`**）；仅链接 `dyld`/`libSystem.B`/`libc++.1`，明文敏感字符串零暴露 |
| 本地落盘样本路径 | [f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f3309b78a408a62d/f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f3309b78a408a62d\f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho`) |
| 本地加密归档包 | [f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip)（密码 `infected`） |

## 2. 2026 年底精简双架构全密文浏览器伪装特征

样本将体积压缩至仅 235 KB 的通用双架构 C++ 二进制，把 CodeDirectory 标识伪装为 `Chrome-55554944...`（正版 Google Chrome 必由 `Developer ID Application: Google LLC` 签发且绝不会以 Ad-Hoc 形态发布），所有弹窗话术与目标浏览器路径均在内存按需解密，典型代表 2026 年主流 macOS 窃密器“极简静态面 + 运行时动态解密弹窗”范式。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（四层可稳检 ✅）**：SG 可秒级识别“非 Google 官方签名的 Ad-Hoc `Chrome-*` 二进制”；运行时由窗口归属与密码框语义校验双保险拦断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 二进制全密文、无可读 UI 文本，GT 无法证实假密码弹窗，不含可判定的 SG 证据
- **落盘二进制精确校验**：`SHA-256 = f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//f3309b78a408a62d//f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho)

**实证复核摘要**：该样本为全密文 Mach-O 二进制，静态仅能确认外层格式与极低可打印率，属不透明边界；按严苛口径无法证实 MD 所述假密码弹窗，应归入无 UI 的后台静默窃密/投递类别。

**本地磁盘实测证据锚点**：
- magic=cafebabe 表明为通用双架构 Mach-O，大小 235,504 字节；printable_ratio=0.001、binary_string_count=347 但无可读行为串
- GT 中 urls、ui_pwd_hits 均为空，has_pwd_input=false，无密码输入或登录界面痕迹

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 macos_fake_password_dialog 与 fake_system_password_prompt_chain，但 GT 的 ui_pwd_hits 与 urls 均为空且 has_pwd_input=false，无任何 UI 证据
- printable_ratio=0.001、interesting_strings 为空，MD 中全部行为描述无法做字节级验证
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI CustomDialog 假系统密码框，标题逐字还原「System Preferences」；投递侧以「Chrome 更新包」命名与签名标识仿冒 Chrome 品牌（黑5 轻量马甲质感可叠加）
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] AppleScript display dialog 高仿系统模态；标题「System Preferences」；正文逐字「To launch the application, you need to update the system settings. Please enter your password.」（Elastic 家族档案原话）；Secure 输入框 + 确认按钮，输错经 dscl 校验后重弹；[实测字节] 仅有 _popen 导入与「Chrome-」ad-hoc 签名标识可证。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 235,504 B 极简 fat Mach-O（x86_64+arm64），以「Chrome_6.53」更新/安装包名义分发，诱导用户直接运行。
- Step 2 (身份伪装/绕过): ad-hoc 签名标识「Chrome-55554944d75614fff18d3265bee868443f9285e3」冒充 Chrome 品牌；entitlements/certs 为空、frameworks 为空，绕过公证与 Gatekeeper 信任链。
- Step 3 (诱骗界面与交互): [同族参考] 弹出标题「System Preferences」的假系统密码框，正文「To launch the application, you need to update the system settings. Please enter your password.」，Secure 输入框，输错重弹。
- Step 4 (关键系统API/命令调用): [实测字节] 仅导入 _popen，经 popen 调 shell 执行外部命令（起 osascript 弹框、dscl 校验）；[同族参考] display dialog with hidden answer + dscl -authonly 本机验真。
- Step 5 (窃密/持久化/外传): [同族参考] 密码验真后复制 login.keychain-db、收集浏览器 Cookie 与钱包文件打包外传；明文端点因全字符串加密不可见。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- LC_SYMTAB 导入 _popen（sym_count=64）—— 唯一可见的命令执行锚点
- CodeDirectory：signing_id=Chrome-55554944d75614fff18d3265bee868443f9285e3，adhoc=true，entitlements=[]，certs=[]（身份仿冒 Chrome）
- fat Mach-O x86_64 + arm64，235,504 B，ncmds=19，frameworks=[]（无动态框架依赖的极简载荷）
- objc_classes=[]、high_value_strings=[]、urls=[]（无明文串表，佐证编译期字符串加密）

> **静态 vs 动态边界诚实声明**：仅 _popen 导入与「Chrome-」ad-hoc 签名标识由本地字节证实；这是 235 KB 全字符串加密的极简载荷，无任何弹窗/脚本明文，假密码框原话、dscl 校验与 login.keychain-db 窃取链均来自 pt_dossier（family_reference_only，Elastic 家族档案），已逐条标注同族参考。
<!-- HARMONYOS_REPRO_END -->
