---
title: "[sample] WinLNK_DarkGate_Hungary_IntegrationPdfSkype_50ab6b83（DarkGate匈牙利企业定向LNK实样Integration.pdf www.skype.com.lnk：复用PDF Viewer图标与154.216.16.83基础设施部署窃密载荷）"
category: 密码框诱导
platform: Windows
family: DarkGate
sha256: 50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711
archive_sha256: 448a02fb291905ccb5365fefdfbfe73e53679e8c60639b48b451e234e691a65a
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\50ab6b830ae08cd9\\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_lnk_powershell_dropper", "autoit_loader_execution", "http_payload_staging"]
coercion_mechanisms: ["fake_pdf_document_lure"]
evasion_techniques: ["base64_encoded_powershell", "hidden_powershell_window", "pdf_viewer_icon_spoof"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinLNK_DarkGate_Hungary_IntegrationPdfSkype_50ab6b83（DarkGate匈牙利企业定向LNK实样Integration.pdf www.skype.com.lnk：复用PDF Viewer图标与154.216.16.83基础设施部署窃密载荷）

> **一句话画像**：瞄准匈牙利（`HUN`）企业研发与 IT 集成团队的 **`DarkGate`** 定向 LNK 实样 **`Integration.pdf www.skype.com.lnk`**（14.9 KB）：与 `API.pdf` 变体（`d72062ec`）同属 `154[.]216[.]16[.]83` 行动集群，借助“系统集成技术文档”主题消除研发人员对 PDF 附件的警惕，以 `ShowCommand=7` 最小化触发 `cmd.exe` + `PowerShell` 完成企业终端凭据窃密与横向渗透植入。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/LNK` / `DarkGate` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Integration.pdf www.skype.com.lnk` / `2024-11-19` / `14,931` 字节 |
| 文件形态 / 静态特征命中 | `lnk` / `powershell, cmd.exe` |
| 本地解包实体路径 | [50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/50ab6b830ae08cd9/50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\50ab6b830ae08cd9\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk`) |
| 本地加密归档包（密码 `infected`） | [50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.zip`) |
| 挂载主事件档案 | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实际攻击手法与静态逆向实证

- **跨月持续活跃的模板化企业 IM 鱼叉**：从 2024-11（`50ab6b83`）持续至 2024-12（`d72062ec` / `b8a1bbd6`），单一基础设施与模板持续收割不同区域企业协作账号凭据。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_im_chat_thread_hijack, windows_lolbin_cmd_powershell`
  - 诱导/胁迫机制：`enterprise_integration_spec_pdf_skype_lure`
  - 规避与对抗特征：`sw_showminnoactive_7_minimized_window, 15kb_padded_lnk_cmd_powershell`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准识别 14–15 KB 膨胀 `.lnk` + `PDF Viewer` 伪装图标 + `ShowCommand=7` + `cmd.exe/powershell`。
  - **HSDR（高敏行为识别）**：阻断即时通讯下载目录内快捷方式触发系统脚本链与外联下载。
  - **3B-Agent**：结合研发集成文档语境提示 `.lnk` 双扩展名风险。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 载荷经隐藏窗口 PowerShell 全程后台执行，不存在可供 SG 判定的页面或弹窗文本，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/50ab6b830ae08cd9/50ab6b830ae08cd98703d057bf79e16b4fff71c4cc1a1a9c74ab3fa528c20711.lnk)

**实证复核摘要**：该 14,931 字节 LNK 以隐藏窗口 cmd[.]exe 拉起 PowerShell，Base64 解码后从 hxxp://2[.]58[.]56[.]243/vmapi[.]pdf 下载展示诱饵 PDF，并从同主机 /kghtyed[.]zip 拉取压缩包解压后执行 AutoIt3[.]exe + script[.]a3x 加载链。全部行为均为无 UI 的后台投递，不存在假密码框或网页登录框，应重归 silent_infostealer_dropper 子轨。原报告宣称的 154[.]216[.]16[.]83 基础设施与实测 2[.]58[.]56[.]243 矛盾，DarkGate 家族与 Skype 对话劫持叙事亦无法由本地字节直接证实。

**本地磁盘实测证据锚点**：
- LNK 指向 `C:\Windows\System32\cmd[.]exe`，参数以 `/c powershell -WindowStyle Hidden -Command` 携带 Base64 字符串并 `Invoke-Expression` 执行。
- 解码脚本从 hxxp://2[.]58[.]56[.]243/vmapi[.]pdf 下载诱饵 PDF 至 `%APPDATA%` 并 `Start-Process` 打开，再从同主机 /kghtyed[.]zip 下载压缩包。
- 脚本以 `System.IO.Compression.ZipFile` 解压后执行 `Start-Process "$appdata\AutoIt3[.]exe" "$appdata\script[.]a3x"`，构成 AutoIt 加载器投递链。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称与 154[.]216[.]16[.]83 同属行动集群，实测 Base64 解码后 C2 为 hxxp://2[.]58[.]56[.]243（/vmapi.pdf、/kghtyed.zip），基础设施归属与 ground_truth 直接矛盾。
- MD 称匈牙利（HUN）企业定向，内嵌脚本注释标签实为 `# PORTUGAL`、`# PORTUGAL FRANCE`、`# PORTUGAL BRABUS`，地理叙事无字节支持。
- ShowCommand=7、原始文件名 `Integration.pdf www.skype.com.lnk` 及 2024-11-19 捕获日期在 ground_truth 中均无对应字段（文件仅以哈希命名，无时间戳）。
<!-- CLAUDE_AUDIT_END -->
