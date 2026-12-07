---
title: "[sample] WinURL_TryCloudflare_2026Jun_InvoicePdfWshWebDAV_8b35a9b2（2026-06-15 财务发票Invoice.PDF.url：TryCloudflare UNC WebDAV三重伪装直指Scan_*.pdf.wsh脚本控制文件）"
category: 高危权限诱导
platform: Windows
family: TryCloudflare-WSH-URL
sha256: 8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063
archive_sha256: 1a2b9ea767b4d8a28485f7e7f32b34009927f234cf99d4bbee2ad441d6b2dedb
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8b35a9b27ff43732\\8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.url"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_internet_shortcut", "webdav_unc_delivery", "remote_wsh_payload"]
coercion_mechanisms: ["invoice_pdf_finance_lure", "one_click_script_execution"]
evasion_techniques: ["trycloudflare_webdav_tunnel", "pdf_wsh_double_extension", "non_http_unc_url_field"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WinURL_TryCloudflare_2026Jun_InvoicePdfWshWebDAV_8b35a9b2（2026-06-15 财务发票Invoice.PDF.url：TryCloudflare UNC WebDAV三重伪装直指Scan_*.pdf.wsh脚本控制文件）

> **一句话画像**：**2026-06-15** 捕获的财务发票诱饵 `Invoice.PDF.url`（200 字节）：未用 `file://` 前缀而是直接使用原生 UNC 路径 `\\bath-physics-satisfaction-congress[.]trycloudflare[.]com@SSL\DavWWWRoot\\u54830564\\Scan_04803785693[.]pdf[.]wsh\`，罕见结合冷门可执行扩展名 **`.wsh`**（Windows Script Host 设置文件）绕过仅封禁 `.vbs`/`.js`/`.exe` 的静态策略。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `TryCloudflare-WSH-URL` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Invoice.PDF.url` / `2026-06-15` / `200` 字节 |
| 文件形态 / 静态特征标记 | `url` / `url` |
| 本地解包实体路径 | [8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8b35a9b27ff43732/8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8b35a9b27ff43732\8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.url`) |
| 本地加密归档包（密码 `infected`） | [8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **三重扩展名 + 冷门 `.wsh` 链条**：外层以大写 `Invoice.PDF.url` 欺骗财务人员，远端目标再叠加 `Scan_04803785693.pdf.wsh` 双扩展名，利用系统默认关联 `wscript.exe` 执行 `.wsh` 指定的脚本配置。
- **双反斜杠 UNC 变体**：静态规则若仅检测 `URL=file://` 将漏报本样本，必须同时覆盖 `URL=\\...` UNC 形式与 `@SSL\DavWWWRoot` 路径特征。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, windows_wsh_script_control_file`
  - 诱导/胁迫机制：`invoice_pdf_finance_lure, triple_extension_deception_url_to_pdf_wsh`
  - 规避与对抗特征：`unc_trycloudflare_davwwwroot_path, rare_dot_wsh_extension_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：扩展 `.url` 解析规则同时覆盖 `URL=file://` 与 `URL=\\` 指向公网 WebDAV 及 `.wsh/.wsf/.vbs/.js/.hta` 的全部 WSH 家族扩展名。
  - **HSDR（高敏行为识别）**：阻断 `wscript.exe` 从 `DavWWWRoot` 网络路径加载 `.wsh` 控制文件。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 本地实体仅为 200 字节的纯文本 .url 快捷方式，没有可供 SG 静态解析的页面、脚本或文档结构，且远端 .wsh 未落盘，因此剔除 SG，仅保留从主机侧可观测的 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8b35a9b27ff43732/8b35a9b27ff43732ea29eb17924747a3ca478bdaf51f2c2b532182ddead3e063.url)

**实证复核摘要**：本地落盘实样为 200 字节的 [InternetShortcut] 文本，SHA-256 与报告一致；其 URL 字段以原生 UNC 形式指向经 @SSL/DavWWWRoot 挂载的 trycloudflare 主机，远端目标为 Scan_04803785693[.]pdf[.]wsh，构成发票主题的 .pdf.wsh 双扩展名诱导。ground_truth 中 has_pwd_input 为 false 且未解析出标准 http(s) URL，不存在假密码弹窗、网页登录框或银行覆盖层，应归为无 UI 的后台投递/加载链。远端 .wsh 未在本地落盘，其真实执行行为、载荷类型（窃密或远控）与所谓扩展名绕过策略均无法由这 200 字节验证，静态结论须止于快捷方式指向层面。

**本地磁盘实测证据锚点**：
- 实样为 200 字节纯文本，文件头为 `[InternetShortcut]`，SHA-256 `8b35a9b2…dead3e063` 与 MD 记录一致。
- URL 字段为 UNC 形式 `\\bath-physics-satisfaction-congress[.]trycloudflare[.]com@SSL\DavWWWRoot\u54830564\Scan_04803785693[.]pdf[.]wsh`，未使用 file:// 前缀，目标为 `.pdf.wsh` 双扩展名。
- `has_pwd_input: false` 且 `urls: []`，未发现任何密码输入元素，解析器也未提取到标准 http(s) URL。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将 SG 列为可解层，但本地实体仅为 200 字节纯文本 .url，没有页面或脚本可供 SG 静态解析，远端 .wsh 未落盘，因此 SG 主张缺乏字节支撑。
- MD 关于 .wsh 执行链以及“绕过仅封禁 .vbs/.js/.exe 的静态策略”的结论属于推断；ground_truth 只提供路径字符串，无法验证其可执行性、载荷内容与绕过效果。
- ground_truth 的 URL 提取器返回空数组（urls: []），说明非 http(s) 的 UNC 字段存在解析盲点，MD 未提示；路径中 `u54830564` 的层级片段（疑为转义残留）MD 亦未说明。
<!-- CLAUDE_AUDIT_END -->
