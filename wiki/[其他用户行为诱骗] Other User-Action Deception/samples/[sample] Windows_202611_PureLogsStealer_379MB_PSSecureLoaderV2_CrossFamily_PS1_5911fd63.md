---
title: "Windows 2026-11 PureLogsStealer 3.79 MB secured_stub.ps1（跨家族复用 PS Secure Loader v2 加壳引擎铁证）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "PureLogsStealer-PSSecureLoaderV2"
sha256: 5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219
first_seen: "2026-11-25"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5911fd63541c3032\\5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["PowerShell encrypted loader stub", "in-memory script execution"]
coercion_mechanisms: ["script loader stub execution"]
evasion_techniques: ["3.79MB herestring encrypted payload", "Invoke-Expression memory execution", "cross-family crypter engine reuse"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 PureLogsStealer 3.79 MB secured_stub.ps1（跨家族复用 PS Secure Loader v2 加壳引擎铁证）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219` |
| **归档 SHA-256（MalwareBazaar）** | `5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219` |
| **原始文件名 / 类型** | `secured_stub.ps1` / `ps1`（`3,798,663` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `PureLogsStealer-PSSecureLoaderV2` |
| **首次捕获日期 / 情报标签** | `2026-11-25` / `ps1, PureLogsStealer` |
| **本地解包实样路径** | [5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5911fd63541c3032/5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5911fd63541c3032\5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.ps1`) |
| **本地原始加密归档路径** | [5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip`) |
| **挂载父页面** | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实样深度逆向摘要

2026-11-25 实时捕获的 3.79 MB **`PureLogsStealer` PowerShell 加载器 `secured_stub.ps1`**。样本顶部横幅 **`# PS Secure Loader - Advanced Decryption Engine v2`** 与尾部的 `Invoke-Expression $decryptedScript` / `Verify the embedded key, IV, and payload integrity.` 与第 42 波 **`AveMariaRAT`（`3e1a9d84`）** 一字不差！继“塞尔维亚数学花体 JS CaaS（`Remcos`/`VIPKeylogger`/`XWorm` 三大家族复用）”之后，本样本再次提供了 **PowerShell 商业加壳引擎横跨 `AveMariaRAT` 与 `PureLogsStealer` 两大不同家族的铁证**。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `3,798,663` 字节
- **文件头魔数**：`0x0d0a233d`
- 跨家族 PowerShell Crypter 同源实证：`# PS Secure Loader - Advanced Decryption Engine v2` + `$encryptedPayload = @' ... '@`（3,798,663 字节）+ `Invoke-Expression $decryptedScript`。

## 4. 真实诱导与攻击链还原

由钓鱼脚本/LNK/ClickFix 拉起 3.79 MB `secured_stub.ps1` -> 解密巨型 AES Here-String 并在内存中 `Invoke-Expression` -> 部署 `PureLogsStealer` 席卷浏览器、钱包与邮件凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 一条规则覆盖 `# PS Secure Loader` / MB 级 Here-String 解密传入 `Invoke-Expression`，同步通杀 `AveMariaRAT` 与 `PureLogsStealer` 等多家族下游载荷；`HSDR` 阻断内存解密窃密。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 明文 loader stub（herestring 容器 + Invoke-Expression）可被 SG 静态层识别为 PowerShell 加密加载器模式，但 3.79MB 加密载荷内的真实窃密行为在静态字节层不可见，SG 仅能覆盖 stub 层特征。
- **落盘二进制精确校验**：`SHA-256 = 5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5911fd63541c3032/5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.ps1)

**实证复核摘要**：本样本为 3.79MB 的 PowerShell 加密加载器 stub，明文层仅暴露 herestring 加密载荷容器与 Invoke-Expression 内存执行框架，属典型静默窃密木马投递器，无任何密码框诱导 UI 组件，应自「密码框诱导」赛道重分类为 silent_infostealer_dropper。真实窃密行为完全封装于 base64 加密块内，静态分析仅能确认 loader 引擎层（PS Secure Loader v2）与跨家族复用特征，无法字节级验证 PureLogsStealer 家族归属及具体浏览器凭据窃取实现，后续需动态执行解密后方可确证行为边界。

**本地磁盘实测证据锚点**：
- 文件头 magic 为 `0d0a233d3d3d3d3d`（CRLF + `#=====`），明文声明 "PS Secure Loader - Advanced Decryption Engine v2" 加密引擎。
- 主体为 `$encryptedPayload = @'...'@` 超长 base64 herestring 加密容器，尾部明文含 `Invoke-Expression $decryptedScript` 内存执行逻辑。
- 实测 `urls: []`、`has_pwd_input: false`，无任何假密码框或外联明文 IOC。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 家族标注为 PureLogsStealer 并列入 Browser-Credential-Theft 攻击面，但 ground_truth 仅见 base64 加密 herestring，无任何明文窃密函数或目标 URL 字符串，家族归属与凭据窃取行为均无法字节级验证，仅 loader 引擎声明可证。
- 文件名标注 379MB 与实际 3,798,663 字节（约 3.79MB）相差两个数量级，标题已修正为 3.79 MB，但文件名残留错误。
- 目录归类为[密码框诱导]，但 ground_truth 明确 has_pwd_input=false 且 urls 为空数组，无假密码弹窗/网页登录框组件，系赛道误归。
<!-- CLAUDE_AUDIT_END -->
