---
title: "Windows TA577 / Pikabot 伪造数字签名块脚本 Noteac.js（// SIG // 假签 + 四座失陷站点 curl/rundll32 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "TA577 (Pikabot)"
sha256: 74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9
first_seen: "2023-12-22"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\74b1ea0f99dac356\\74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.zip"
attack_surface: ["windows-jscript-loader", "remote-payload-fetch"]
coercion_mechanisms: ["email-thread-hijack-lure"]
evasion_techniques: ["forged-authenticode-sig-block", "hex-array-obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows TA577 / Pikabot 伪造数字签名块脚本 Noteac.js（// SIG // 假签 + 四座失陷站点 curl/rundll32 实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9` |
| **原始交付文件名 / 归档** | `Noteac.js` |
| **归属家族 / 赛道** | `TA577 (Pikabot)` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2023-12-22`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `66,245` 字节 |
| **本地落盘路径（永久留存）** | [74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/74b1ea0f99dac356/74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.js) |
| **本地归档路径** | [74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.zip) |
| **父级事件档案** | [[[事件] Latrodectus借企业官网联系表单发版权侵权投诉链接诱运行JS脚本]] |

## 2. 核心发现摘要

`TA577` 投递 **`Pikabot`** 的 64 KB JScript 实样 `Noteac.js`（`74b1ea0f`）。文件尾部同样附加伪造的 Windows Script Authenticode 签名块 **`// SIG // ... // End signature block`**（与 Wave 39 `GuLoader` `.vbs` `'' SIG ''` 跨语言呼应），内部以 `_0x23fe` 混淆数组隐藏 4 个被黑土耳其/墨西哥中小企业站点作为冗余下载点（`adanacamasiryikama[.]com`、`adanacigkoftesiparis[.]com`、`kartvizitfiyatlari[.]com`、`mexicopostalcode[.]com`），通过 `curl` 下载恶意 DLL 并用 `rundll32` 激活 `Pikabot`。

## 3. 逆向与静态结构实证

- JScript 伪签名对抗：尾部含完整 Base64 `// SIG //` 块企图骗过仅检查签名标记而未调 `WinVerifyTrust` 的解析器。
- 四重失陷网站冗余投递：同时硬编码 4 个高信誉中小企业被黑站点下载路径，配合 `ActiveXObject` + `WScript.Shell` + `curl` + `rundll32` 确保任一站点被清理后仍可成功感染。

## 4. 完整诱导与攻击链还原

会话劫持邮件附带 `Noteac.js` -> 双击由 `wscript.exe` 依次轮询 4 个失陷站用 `curl` 下载 `Pikabot` DLL -> 调用 `rundll32.exe` 驻留并窃取企业凭证接入勒索团伙。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-JScript-Curl-Rundll32-Loader`, `Windows-Forged-Script-Signature`
- **诱导心理机制**：`email-thread-hijack-attachment-lure`
- **对抗逃逸特征**：`forged-js-authenticode-sig-block`, `four-redundant-compromised-site-c2s`, `hex-array-obfuscated-jscript`
- **分层落地判定**：`SG` 针对 `.js` 出现验签失败的 `// SIG //` 块 + `_0x` 混淆数组 + `curl` + `rundll32` 直接秒杀；`HSDR` 在 `wscript.exe` 派生 `curl` 下载 DLL 再立即调用 `rundll32` 时阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：该 JScript 为完全可打印的明文（printable_ratio=1.0），其中的十六进制数组混淆、远程载荷 URL 和 `// SIG //` 伪签名注释块，都是静态规则可以直接识别的特征。
- **落盘二进制精确校验**：`SHA-256 = 74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/74b1ea0f99dac356/74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.js)

**实证复核摘要**：样本为完全可打印（printable_ratio=1.0）的混淆 JScript，字节级 SHA-256 与 MD 一致；静态可见十六进制数组混淆、多站远程载荷地址及 `// SIG //` 伪签名注释块，其形态属加载/投递器而非权限诱导，应从[高危权限诱导]改归加载器子轨。静态边界：未执行、未拉取远程载荷，curl/rundll32 与邮件投递仅为 MD 自述，未在所给 ground_truth 节选中直接验证。

**本地磁盘实测证据锚点**：
- SHA-256 `74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9` 与 MD 一致；文件头为 `var _0x23fe = [` 的十六进制/字符串数组混淆 JScript，数组内嵌 `hxxps://kartvizitfiyatlari[.]com/rLhb/`、`hxxps://mexicopostalcode[.]com/51h6Kn/` 等多座站点 URL。
- 文件尾部为 `// SIG //` 注释形式的伪签名块，含 `SSL.com Timestamping Issuing RSA CA R1` 证书串与 `End signature block` 结束标记，模仿 Authenticode 签名材料。

**自查纠偏记录（较旧版报告修正项）**：
- 目录归为[高危权限诱导]，但样本实际是 Windows JScript 加载器，未见任何权限诱导或密码框 UI，轨道标签与手法不符（批次 REM_NON_APK 也提示它并非 APK）。
- MD 所述的 curl/rundll32 执行链与邮件线程劫持投递方式，在 ground_truth 节选中并未直接体现；节选仅见数组混淆文件头与 `// SIG //` 伪签名文件尾。
<!-- CLAUDE_AUDIT_END -->
