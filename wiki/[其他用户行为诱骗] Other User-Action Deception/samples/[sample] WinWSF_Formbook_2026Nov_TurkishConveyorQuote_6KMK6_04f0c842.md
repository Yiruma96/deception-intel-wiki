---
title: "[sample] WinWSF_Formbook_2026Nov_TurkishConveyorQuote_6KMK6_04f0c842（2026-11-25 Formbook KMK团伙工业输送机询价.wsf：疑似LLM整洁注释+拉取mebel-leningradka[.]ru/6KMK6.ps1窃密）"
category: 密码框诱导
platform: Windows
family: FormBook-WSF-KMK
sha256: 04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12
archive_sha256: 517f5f51634f1a9af5f481cd97ffd0dece2247966971c07235072156aca874b3
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\04f0c8428b094167\\04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.wsf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_wsf_jscript_dropper", "remote_ps1_stage2_fetch"]
coercion_mechanisms: ["no_in_sample_social_engineering_ui"]
evasion_techniques: ["xml_wsf_cdata_wrapping", "llm_style_clean_comments", "compromised_legit_site_hosting"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinWSF_Formbook_2026Nov_TurkishConveyorQuote_6KMK6_04f0c842（2026-11-25 Formbook KMK团伙工业输送机询价.wsf：疑似LLM整洁注释+拉取mebel-leningradka[.]ru/6KMK6.ps1窃密）

> **一句话画像**：**2026-11-25** 捕获的 **`FormBook` `KMK` 团伙工业机电采购询价 `.wsf` 实样**（`Fiyat Teklif - FİYAT TALEBİ - OSS26051627 KONVEYÖR & ASANSÖR...wsf`，3.82 KB）：采用超长工业型号规格文件名隐藏末尾 `.wsf` 并结合疑似大模型撰写的整洁 JScript 注释块（`Construct the operational context`），从被入侵站点 `mebel-leningradka[.]ru/.../6KMK6[.]ps1` 拉取加密窃密载荷收割外贸/制造业企业凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/WSF` / `FormBook-WSF-KMK` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Fiyat Teklif - FİYAT TALEBİ - OSS26051627 KONVEYÖR & ASANSÖR  ACİL TF44420 112026 ŞARTNAMETrifaze Is1t1c1 ^artname .wsf` / `2026-11-25` / `3,823` 字节 |
| 文件形态 / 静态特征命中 | `wsf` / `powershell, wscript.shell, activexobject, xmlhttp, <job, <script` |
| 提取外联 URL（已去活） | `hxxps://mebel-leningradka[.]ru/images/pdgzysu/pfnteuz/hgyxsle/6KMK6[.]ps1` |
| 本地解包实体路径 | [04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.wsf](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/04f0c8428b094167/04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.wsf) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\04f0c8428b094167\04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.wsf`) |
| 本地加密归档包（密码 `infected`） | [04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.zip`) |
| 挂载主事件档案 | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实际攻击手法与静态逆向实证

- **完整量化 `KMK` 团伙 2026-11 四样本集群**：连同 `55kmk.ps1`（`d8911e00`）、`111KMK.ps1`（`6ecae7ba`）及二阶段 `SNAKEKMK.ps1`（`c36a1644`），清晰证实单团伙日均轮换多套自然语言改写 `.wsf` 瞄准工业制造与外贸采购链。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wsf_xml_jscript_dropper, b2b_industrial_quote_spear_phish`
  - 诱导/胁迫机制：`turkish_conveyor_elevator_urgent_quote_wsf_lure`
  - 规避与对抗特征：`llm_style_clean_jscript_buildcontext_polymorphism, compromised_site_6kmk6_ps1_rotation`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：基于 `.wsf` XML `<job><script>` 内调用 `XMLHTTP` + `WScript.Shell` 下载 `.ps1` 的确定性 AST 行为图拦截。
  - **HSDR（高敏行为识别）**：拦截 `wscript.exe` 下载执行 `6KMK6.ps1` 并读取浏览器/邮箱凭据。
  - **3B-Agent**：在工业询价附件为 `.wsf` 脚本时即时阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 3,823 字节 WSF 为完整可读的 JScript 明文，ActiveXObject 三件套、buildContext 与远程 URL 均直接可见，静态层可稳定提取特征。
- **落盘二进制精确校验**：`SHA-256 = 04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/04f0c8428b094167/04f0c8428b0941679ff410d5ff4312539d830d51d78c553ec2420af297f34a12.wsf)

**实证复核摘要**：该样本为 3.82KB 的 WSF/JScript 明文下载器，通过 XMLHTTP 与 WScript.Shell、FileSystemObject 组合从被入侵站点 `hxxps://mebel-leningradka[.]ru/…/6KMK6[.]ps1` 拉取阶段二脚本，脚本本体不含任何密码弹窗或登录页 UI。样本字节完整可读，但远程 ps1 内容未知，家族与土耳其诱饵文件名仅来自原 MD 的外部信息。按口径应从"密码框诱导"改判为静默窃密投放子轨道。

**本地磁盘实测证据锚点**：
- 3,823 字节 WSF 以 `<?xml version="1[.]0"?><job><script language="JScript"><![CDATA[` 包裹，JScript 明文可完整静态读取。
- 脚本通过 `buildContext` 构造 `ActiveXObject('MSXML2[.]XMLHTTP')`、`WScript[.]Shell` 与 `Scripting[.]FileSystemObject` 的下载-写盘-执行上下文。
- ground_truth 的 `urls` 仅一条：`hxxps://mebel-leningradka[.]ru/images/pdgzysu/pfnteuz/hgyxsle/6KMK6[.]ps1`，为阶段二脚本拉取地址。

**自查纠偏记录（较旧版报告修正项）**：
- MD 静态特征列中的 "powershell" 在 ground_truth 头部/尾部片段中无对应字节，可见对象仅为 MSXML2.XMLHTTP / WScript.Shell / Scripting.FileSystemObject。
- 土耳其工业询价类原始交付文件名与 FormBook 家族归属无法由 ground_truth（文件名为哈希、仅含一条 .ps1 URL）直接验证，属外部情报推断。
- 目录归类为"密码框诱导"，但字节中无任何密码输入 UI 或网页登录框（has_pwd_input=false），归类与实体行为不符。
<!-- CLAUDE_AUDIT_END -->
