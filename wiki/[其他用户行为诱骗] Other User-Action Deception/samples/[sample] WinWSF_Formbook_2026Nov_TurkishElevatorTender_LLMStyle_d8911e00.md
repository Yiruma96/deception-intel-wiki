---
title: "[sample] WinWSF_Formbook_2026Nov_TurkishElevatorTender_LLMStyle_d8911e00（2026-11-26 Formbook外贸招标双扩展名.pdf.wsf：土耳其电梯维保标书诱饵+疑似LLM风格整洁工程注释buildContext拉取55kmk.ps1）"
category: 密码框诱导
platform: Windows
family: FormBook-WSF-KMK
sha256: d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd
archive_sha256: 5da4d6727f27027a4ad659feda6508325ea30a6b1b7e861ac75b1aca43874fcf
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d8911e00ee875acf\\d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.wsf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_wsf_jscript_dropper", "temp_dir_payload_staging"]
coercion_mechanisms: ["no_in_sample_social_engineering_ui"]
evasion_techniques: ["xml_wsf_cdata_wrapping", "llm_style_clean_comments", "temp_dir_staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
# [sample] WinWSF_Formbook_2026Nov_TurkishElevatorTender_LLMStyle_d8911e00（2026-11-26 Formbook外贸招标双扩展名.pdf.wsf：土耳其电梯维保标书诱饵+疑似LLM风格整洁工程注释buildContext拉取55kmk.ps1）

> **一句话画像**：**2026-11-26** 最新捕获的 **`FormBook` 凭据窃密器 `.pdf.wsf` 实样**（`2026 264 ASANSÖR TAMİRİ TEKNİK ŞARTNAMESİ ...pdf.wsf`，3.72 KB）：采用冷门 XML 容器 **`.wsf`（Windows Script File）** 包裹 `<script language="JScript"><![CDATA[`，源码竟呈现极度工整的疑似 **LLM 生成风格工程注释与严格模式**（`'use strict'; // ---- Execution context builder ---- function buildContext(url, folder, attempts)`），通过 `ActiveXObject/XMLHTTP/WScript.Shell` 从被入侵网站 `mebel-leningradka[.]ru/.../55kmk[.]ps1` 拉取加密窃密载荷收割浏览器/邮箱凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/WSF` / `FormBook-WSF-KMK` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `2026 264 ASANSÖR TAMİRİ TEKNİK ŞARTNAMESİ 7014708175_AWB_KIX_KOB_432_20261120.pdf.wsf` / `2026-11-26` / `3,721` 字节 |
| 文件形态 / 静态特征命中 | `wsf` / `powershell, wscript.shell, activexobject, xmlhttp, <job, <script` |
| 外联与阶段 URL（已去活） | `hxxps://mebel-leningradka[.]ru/images/pdgzysu/pfnteuz/hgyxsle/55kmk[.]ps1` |
| 本地解包实体路径 | [d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.wsf](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d8911e00ee875acf/d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.wsf) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d8911e00ee875acf\d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.wsf`) |
| 本地加密归档包（密码 `infected`） | [d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.zip`) |
| 挂载主事件档案 | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实际攻击手法与静态逆向实证

- **2026-11 “整洁 AI 工程代码风格”恶意 `.wsf` 新范式**：与传统高熵乱码混淆完全相反，该 `KMK` 团伙（连同 `04f0c842`、`6ecae7ba` 与二阶段 `SNAKEKMK.ps1` `c36a1644`）刻意编写低熵、注释规范、模块清晰的 JScript 规避熵值与混淆度检测器。
- **双扩展名 `.pdf.wsf` 绕过常见脚本封禁**：利用超长土耳其语电梯维修技术标书文件名隐藏末尾 `.wsf`，诱骗企业采购人员双击。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wsf_xml_jscript_dropper, b2b_tender_document_spear_phish`
  - 诱导/胁迫机制：`turkish_elevator_repair_spec_double_ext_pdf_wsf_lure`
  - 规避与对抗特征：`llm_style_clean_commented_jscript_buildcontext, compromised_russian_retail_site_ps1_hosting, xml_wsf_cdata_wrapper_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在离线静态分析中将 `.wsf` XML 容器内 `<job><script>` 结合 `ActiveXObject`/`XMLHTTP`/`WScript.Shell` 下载 `.ps1` 列为确定性高危特征，不受低熵整洁代码风格欺骗。
  - **HSDR（高敏行为识别）**：实时阻断 `wscript.exe` 解析 `.pdf.wsf` 发起外部 `.ps1` 下载与内存注入 `FormBook`。
  - **3B-Agent**：针对标书/采购单双扩展名 `.pdf.wsf` 给出高置信度阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 3,721 字节 WSF 为完整可读 JScript 明文，`<job><script language="JScript">` CDATA 结构与下载执行逻辑直接可见，静态层可稳定识别。
- **落盘二进制精确校验**：`SHA-256 = d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d8911e00ee875acf/d8911e00ee875acf893d83b7d54c5212fc04d0aeb36a58bbe0aa6e8132b176dd.wsf)

**实证复核摘要**：该样本为 3.72KB 的 WSF/JScript 明文下载器，硬编码从与 idx=1 同一被入侵站点路径拉取 `55kmk[.]ps1` 并将载荷暂存至 `C:\Temp\`，脚本体内无任何假密码弹窗或网页登录框。样本字节完整可读，但远程 ps1 内容不透明，家族归属与土耳其电梯标书诱饵名无法由 ground_truth 证伪或证实。依据口径应自"密码框诱导"改判为静默窃密投放子轨道。

**本地磁盘实测证据锚点**：
- 3,721 字节 WSF 采用 `<job><script language="JScript"><![CDATA[` 的 XML 脚本容器明文结构。
- `freshContext` 函数硬编码远程地址 `hxxps://mebel-leningradka[.]ru/images/pdgzysu/pfnteuz/hgyxsle/55kmk[.]ps1` 与落地目录 `C:\Temp\`。
- 同样以 `Scripting[.]FileSystemObject`、`WScript[.]Shell`、`MSXML2[.]XMLHTTP` 三件套构建下载执行上下文，`urls` 仅此一条。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题所述 `.pdf.wsf` 双扩展名原始交付名无法由 ground_truth 验证（磁盘文件名即为哈希 `.wsf`）。
- "powershell" 特征未在 ground_truth 片段中出现，脚本实际可见对象为 MSXML2.XMLHTTP / WScript.Shell / Scripting.FileSystemObject。
- 目录归类"密码框诱导"无字节支撑（has_pwd_input=false），应改判至静默投放子轨道。
<!-- CLAUDE_AUDIT_END -->
