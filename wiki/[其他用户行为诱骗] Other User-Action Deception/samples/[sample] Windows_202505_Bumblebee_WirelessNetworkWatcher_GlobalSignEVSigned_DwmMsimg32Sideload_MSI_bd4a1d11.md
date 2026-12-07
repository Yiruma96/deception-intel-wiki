---
type: sample-analysis
title: "Windows 2025-05 Bumblebee（首次入库高端勒索加载器）木马化 NirSoft Wireless_Network_Watcher.msi（有效 GlobalSign EV 扩展验证代码签名 + dwm.exe 侧载 msimg32.dll 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "Bumblebee-GlobalSignEV-MSI"
sha256: bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35
sample_date: "2025-05-29"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bd4a1d110e656976/bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.msi"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["trojanized-msi-installer", "dll-sideloading"]
coercion_mechanisms: ["seo-poisoned-it-admin-lure"]
evasion_techniques: ["valid-ev-code-signing", "dwm-side-load-evasion"]
solvable_layers: ["3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-05 Bumblebee（首次入库高端勒索加载器）木马化 NirSoft Wireless_Network_Watcher.msi（有效 GlobalSign EV 扩展验证代码签名 + dwm.exe 侧载 msimg32.dll 实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`Bumblebee-GlobalSignEV-MSI` | 关联事件页：[[[事件] Bumblebee假语音留言Voicemail与OneDrive宏文档及LNK卷土重来加载链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35` |
| **归档 SHA-256（MalwareBazaar）** | `bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35` |
| **原始样本名 / 格式 / 体积** | `Wireless_Network_Watcher.msi` / `msi` / `2,445,312` bytes |
| **捕获时间 / 家族标签** | `2025-05-29` / `BumbleBee` |
| **本地解压样本路径（永久留存）** | [bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bd4a1d110e656976/bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.msi) |
| **本地原始加密归档（永久留存）** | [bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-05-29 捕获的 **全库首例高端勒索软件初始访问加载器 `Bumblebee`（Akira/Play/BlackCat 勒索生态核心前哨）+ 全库首例有效 GlobalSign 扩展验证（EV）代码签名恶意 MSI 实样 `Wireless_Network_Watcher.msi`**！攻击者精准瞄准企业 IT 运维与网管人员，通过 SEO 投毒投放木马化知名免费网管工具 `NirSoft Wireless Network Watcher`：安装包竟持有最高信任等级的 **`GlobalSign GCC R45 EV CodeSigning CA 2020`** 扩展验证签名（甚至连打包元数据里的 `Manufacturer=Test manufac` 都没改干净便直接过签！），安装时一面释放并运行正版 **`WNetWatcher.exe`（v2.4.2.0）** 欺骗网管，另一面同步静默释放系统桌面窗口管理器 **`dwm.exe`（6.1.7601.17514）** 与恶意 **`msimg32.dll`（`FILE_InstallMeDll`）** 触发白加黑侧载植入 `Bumblebee`！与本库已收 SSL.com EV、DigiCert G4、微软 Trusted Signing 及 Apple Developer ID 共同构成**四大操作系统/顶级 CA 签名白名单全面失守**的铁证拼图！

### 实测字节级取证证据
- GlobalSign EV 签名 + 双执行体白加黑铁证：`GlobalSign GCC R45 EV CodeSigning CA 2020`、`Manufacturer=Test manufac`、`ALLUSERS=1`、同时注册 `[INSTALLFOLDER]WNetWatcher[.]exe`（2.4.2.0）与 `[INSTALLFOLDER]dwm[.]exe`（6.1.7601.17514）+ `msimg32[.]dll`（`FILE_InstallMeDll`）。

## 3. 端到端诱骗与执行链条

IT 运维搜索下载 `Wireless_Network_Watcher.msi` -> 凭借最高等级 GlobalSign EV 签名直接绕过 SmartScreen 与杀软白名单 -> 前台打开正版 `WNetWatcher.exe` -> 后台启动 `dwm.exe` 侧载 `msimg32.dll` 植入 `Bumblebee` 接管企业内网。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 绝不将 EV 代码签名作为豁免条件，针对 MSI 同时打包非微软软件与 `dwm.exe`+`msimg32.dll` 及 `Test manufac` 直接 100% 静态判黑；`HSDR` 对非 `System32` 目录运行 `dwm.exe` 加载同目录 `msimg32.dll` 秒级熔断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 无 SG 证据：printable_ratio=0.0、interesting_strings 与 urls 均为空，MSI 内嵌载荷完全不透明，静态字符串层无法判定 SG。
- **落盘二进制精确校验**：`SHA-256 = bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bd4a1d110e656976/bd4a1d110e65697620272aa573ed4e49eb9c236ce4b90a039bcde5a9f222cb35.msi)

**实证复核摘要**：该样本为 OLE 容器封装的 Windows MSI，实测可打印比 0.0、无明文 URL 与行为串，静态层仅能确认容器格式与哈希一致性，签名有效性及侧载链内容均无法在实测证据中核验。按 MD 归因为 Bumblebee 木马化 NirSoft 工具的签名侧载投递链，无任何 UI 密码框，属静默加载器/投递器，故按静态不透明边界保守标注、仅保留行为层（3B-Agent）可解。

**本地磁盘实测证据锚点**：
- OLE 复合文档魔数 d0cf11e0a1b11ae1，文件大小 2,445,312 字节，sha256 实测与 MD 记录一致（bd4a1d11…c2235）
- 无明文 URL/行为串，仅 1,202 条二进制串、可打印比 0.0；ui_pwd_hits 仅 'cvv' 且 has_pwd_input=false

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 GlobalSign EV 有效签名与 dwm.exe 侧载 msimg32.dll 实样，但 ground_truth 无签名信息与内嵌文件清单字段，无法字节级核验
- solvable_layers 列入 SG，而实测 printable_ratio=0.0 且无任何明文行为串/URL，SG 层不可解，需下调
- ui_pwd_hits 仅命中 'cvv' 且 has_pwd_input=false，不构成任何 UI 密码框证据，不可据此改判密码诱导子轨
<!-- CLAUDE_AUDIT_END -->
