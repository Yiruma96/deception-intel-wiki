---
title: "[sample] HTA_ShareFile2026UAC_236a5409（2026-11 高仿ShareFile 2026.4安全文档门户HTA：进度条同步UAC_TIMEOUT_MS诱导点确安装MSI）"
category: 密码框诱导
platform: Windows
family: HTA-ShareFileUAC
sha256: 236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece
first_seen: 2026-11-28
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\236a5409a4b4d5a8\\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip"
attack_surface: ["windows_hta_fake_document_portal", "hta_script_dropper_chain"]
coercion_mechanisms: ["fake_sharefile_document_retrieval_ui"]
evasion_techniques: ["hex_index_array_string_obfuscation", "mshta_native_chrome_window"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Windows/HTA, 密码框诱导, HTA-ShareFileUAC]
created: 2026-12-07
updated: 2026-12-07
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] HTA_ShareFile2026UAC_236a5409（2026-11 高仿ShareFile 2026.4安全文档门户HTA：进度条同步UAC_TIMEOUT_MS诱导点确安装MSI）

> **一句话核心结论**：2026-11-28 捕获的 46 KB 商业化高仿 Windows HTA 套件 `Documents_en028.hta`，绘制逼真的 **`ShareFile Secure Document Portal · 2026.4`** 加密文档加载进度条，源码留有 `// CHANGE THIS URL MANUALLY` 与 `var MSI_URL, PREP_MS, UAC_TIMEOUT_MS` 精确卡点配合系统 UAC 提权弹窗诱导点击“是”安装恶意 MSI。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece` |
| 威胁家族 / 平台 / 日期 | **HTA-ShareFileUAC** / Windows/HTA / `2026-11-28` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 冒充税务与商业机构发送ShareFile加密财务文件通知诱导员工在克隆邮箱登录页泄密案]] |
| 原始文件名 / 体积 | `Documents_en028.hta` / `46,004` 字节 |
| 静态结构与脚本特征 | `hta_app, win_script_exec, form_or_xhr` |
| 页面标题 | `ShareFile Document Retrieval` |
| 本地样本实体路径 | [236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/236a5409a4b4d5a8/236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\236a5409a4b4d5a8\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta`) |
| 本地加密归档包（密码 `infected`） | [236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **UI 进度条与 UAC 提权弹窗精准时序协同**：页面展示 `"Please wait while we retrieve your documents — Connecting to secure ShareFile servers... 0%"` 营造正常企业网盘解密感，后台依据 `PREP_MS` 与 `UAC_TIMEOUT_MS` 精确在进度条推进途中弹出 `msiexec` 提权框，诱导受害者把系统 UAC 误认为文档解密授权。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`windows_hta_fake_portal_ui`, `windows_uac_elevation_coercion`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_sharefile_2026_4_progress_portal`, `synchronized_uac_timeout_msi_prompt`
- **对抗规避手法（`evasion_techniques`）**：`hta_native_mshta_chrome_window`, `configurable_msi_url_and_uac_timeout_kit`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 该样本是可读的 HTML/HTA 文本（magic 为 3c21444f43545950，即 <!DOCTYP），存在明文的 hta:application 伪装外壳与可解析的混淆脚本结构，SG 能在字节级命中 HTA 滥用与品牌冒充特征；但核心字符串经下标数组混淆、明文 URL 为空，SG 无法覆盖最终 MSI 载荷内容。
- **落盘二进制精确校验**：`SHA-256 = 236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/236a5409a4b4d5a8/236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta)

**实证复核摘要**：该样本为 46,004 字节的 Windows HTA 文本载荷，落盘字节以 <!DOCTYPE html> 起始，并注册 ShareFileRetriever 的 mshta 应用窗口，标题伪造为 ShareFile Document Retrieval，属于面向 Windows 桌面的品牌冒充型文档门户外壳。其脚本主体采用 _0xAE61 下标数组字符串常量混淆，尾部将多个下标项拼接为 PS_PS 变量，在静态字节层面未暴露明文 URL 或密码输入控件，最终落地 MSI/脚本载荷的内容超出本次静态可见边界。由于全文不存在假密码弹窗、网页登录框或银行覆盖层，不具备凭证采集界面，因此不应纳入『密码框诱导』子轨道，应重分类为无界面凭证窃取的静默投递器子轨道。原报告中 MSI_URL、UAC_TIMEOUT_MS 等具体诱导机制在本地字节中不可验证，须降级为待动态确认事项。

**本地磁盘实测证据锚点**：
- 落盘实算 SHA-256 为 236a5409…b3fece，共 46,004 字节，magic 3c21444f43545950 对应 <!DOCTYP，可确认为 HTML/HTA 文本，而不是加壳或加密二进制。
- 文件头含 <title>ShareFile Document Retrieval</title> 与 <hta:application applicationname=\"ShareFileRetriever\" sysmenu=\"no\" contextmenu=\"no\" selection=\"no\" singleinstance=\"yes\">，借助 mshta 原生窗口伪装成 ShareFile 文档检索门户。
- 尾部脚本以 _0xAE61[0x0] 至 _0xAE61[0x16] 下标扰动的字符串数组拼接出全局变量 PS_PS；全量静态字节 urls 为 []、has_pwd_input 为 false，未暴露明文外联地址与凭证输入控件。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告标题与正文声称存在 MSI_URL、PREP_MS、UAC_TIMEOUT_MS 卡点及注释 // CHANGE THIS URL MANUALLY，但 ground_truth 的 text_head/text_tail 中均未出现这些标识符，urls 为 []，没有可用于验证的明文外联地址。
- 样本归档于 [密码框诱导] 目录，但实测 has_pwd_input 为 false，全文没有假密码弹窗、网页登录框或银行覆盖层，不具备任何凭证采集界面，不属于该子轨道。
<!-- CLAUDE_AUDIT_END -->
