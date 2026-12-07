---
title: "Windows 2026-11 Mispadu（首次入库拉美桌面银行覆盖木马）DOC-9CQC87.vbs（伪造 Microsoft Windows Update Service Helper 版权头实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "Mispadu-LATAM-Banker"
sha256: e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192
first_seen: "2026-11-21"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e683253477ca1b9b\\e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-scriptlet-loader", "banker-dropper"]
coercion_mechanisms: ["forged-microsoft-update-lure"]
evasion_techniques: ["string-reversal-obfuscation", "noop-loop-filler"]
solvable_layers: ["SG", "HSDR"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 Mispadu（首次入库拉美桌面银行覆盖木马）DOC-9CQC87.vbs（伪造 Microsoft Windows Update Service Helper 版权头实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192` |
| **归档 SHA-256（MalwareBazaar）** | `e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192` |
| **原始文件名 / 类型** | `DOC-9CQC87.vbs` / `vbs`（`3,653` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `Mispadu-LATAM-Banker` |
| **首次捕获日期 / 情报标签** | `2026-11-21` / `Mispadu, vbs` |
| **本地解包实样路径** | [e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e683253477ca1b9b/e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e683253477ca1b9b\e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.vbs`) |
| **本地原始加密归档路径** | [e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.zip`) |
| **挂载父页面** | [[[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马]] |

## 2. 实样深度逆向摘要

2026-11-21 实时捕获的 **全库首例拉美及西班牙桌面银行全屏覆盖木马 `Mispadu`（URSA）** 实样 `DOC-9CQC87.vbs`（3,653 字节）。脚本顶部公然伪造微软官方注释 **`' Windows Update Service Helper / Version 16.0.396 / (c) Microsoft Corporation. All rights reserved.`** 混淆静态审查，激活后专门监测浏览器窗口标题，一旦受害者登录拉美/西班牙网银即弹出全屏伪造银行安全升级/二次验证窗口窃取网银口令、安全令牌与信用卡 CVV。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `3,653` 字节
- **文件头魔数**：`0x27203d3d`
- 伪造微软更新助手头 + 典型拉美银行木马触发架构：`DOC-9CQC87.vbs` 结合 `' (c) Microsoft Corporation` 伪注释与随机变量初始化部署 `Mispadu`。

## 4. 真实诱导与攻击链还原

以税务/发票单号 `DOC-9CQC87.vbs` 诱导双击 -> 下载部署 Delphi 编写的 `Mispadu` 驻留桌面 -> 实时监听网银窗口弹出高仿银行全屏密码/令牌遮罩框实施实时盗刷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对未签名外部 `.vbs` 伪造 `(c) Microsoft Corporation` 注释配随机变量混淆静态标黑；`page-tagger` 与 `3B-Agent` 针对桌面端非浏览器进程覆盖在网银窗口之上的高仿密码/令牌模态窗直接阻断！

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 伪造的微软版权头、字符串反转函数以及 WScript.Shell 执行链都是明文，SG 可以稳定命中。
- **落盘二进制精确校验**：`SHA-256 = e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e683253477ca1b9b/e683253477ca1b9b22c285cbc854a50284256b4d246b151e63dc171830bf7192.vbs)

**实证复核摘要**：该样本是仿冒 Windows Update 帮助程序的明文 VBS scriptlet 加载器，负责拉起 scrobj.dll 式远程脚本；在静态可见范围内没有密码框或银行覆盖层，因此按无 UI 密码框的投递器重分类。

**本地磁盘实测证据锚点**：
- 实测样本为 3,653 字节明文 VBS；头部伪造了 'Microsoft Corporation Windows Update Service Helper' 版权注释，并夹杂空循环混淆
- 尾部确认存在 WScript.Shell.Run 调用；反转字符串 'lld.jborcs ' 可还原为 ' scrobj.dll'，构成典型的 regsvr32/scriptlet 下载执行链

**自查纠偏记录（较旧版报告修正项）**：
- MD 将该样本归入[密码框诱导]，并称其为拉美桌面银行覆盖木马；但实测的 3,653 字节脚本中 urls=[]、has_pwd_input=false，没有任何登录框或覆盖层代码
- MD 的 solvable_layers 包含 page-tagger；但该样本没有任何页面或 HTML 资产，所以该层并不适用
<!-- CLAUDE_AUDIT_END -->
