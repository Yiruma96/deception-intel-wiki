---
title: "[sample] WinJS_AsyncRAT_2026Dec_BanorteBank_FakeGodotLicense_e9ffa7f6（2026-12-04 墨西哥Banorte银行诱饵BANORTE.js：120KB JScript伪造Godot游戏引擎MIT开源代码头掩护分块拼接与AsyncRAT投递）"
category: 高危权限诱导
platform: Windows
family: AsyncRAT
sha256: e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776
archive_sha256: 9272abc6c9c9366676f55665a8f1246c80c469b401f2f1c62c87b1e5ce01f7d8
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e9ffa7f653e257d2\\e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_wscript_jscript_execution", "embedded_encoded_payload", "fake_oss_header"]
coercion_mechanisms: ["fake_godot_mit_license_camouflage"]
evasion_techniques: ["fake_oss_source_header", "96char_chunked_string_assembly", "numeric_array_tier_decoder"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinJS_AsyncRAT_2026Dec_BanorteBank_FakeGodotLicense_e9ffa7f6（2026-12-04 墨西哥Banorte银行诱饵BANORTE.js：120KB JScript伪造Godot游戏引擎MIT开源代码头掩护分块拼接与AsyncRAT投递）

> **一句话画像**：**2026-12-04** 捕获的拉美银行业主题 `AsyncRAT` JScript 实样 **`BANORTE.js`**（119.6 KB，瞄准墨西哥大型商业银行 Banorte 客户）：代码头部刻意伪造知名开源游戏引擎注释 **`// godot gdscript bridge // MIT license, see LICENSE // 4.2-stable.489`** 企图误导人工初筛与文本分类器，实际内置 96 字符分段拼接函数 `bufBlock()` 重组隐藏载荷并经系统脚本宿主释放远控木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/JS` / `AsyncRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `BANORTE.js` / `2026-12-04` / `119,596` 字节 |
| 文件形态 / 静态特征命中 | `js` / `curl, iex` |
| 本地解包实体路径 | [e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e9ffa7f653e257d2/e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e9ffa7f653e257d2\e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.js`) |
| 本地加密归档包（密码 `infected`） | [e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.zip`) |
| 挂载主事件档案 | [[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **伪造知名开源项目 MIT 许可头对抗 ML 分类器**：与 Wave 32 `fe77b6b0`（英文散文注释）和 Wave 33 `15cb8b3b`（伪 CI/CD 发布头）共同形成 2026 年末“良性工程/开源文本伪装恶意脚本头”的显著跨平台趋势。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_wscript_jscript_dropper, banking_document_social_lure`
  - 诱导/胁迫机制：`mexican_banorte_bank_attachment_lure`
  - 规避与对抗特征：`fake_godot_gdscript_mit_license_source_header, 96char_chunked_string_assembly_120kb`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在剥离伪造开源注释头后，识别“银行主题名 `.js` + 120 KB 级长数组分块拼接 + WSH 执行原语”。
  - **HSDR（高敏行为识别）**：拦截 `wscript.exe` 从下载/附件目录运行 `BANORTE.js` 并调起 `curl`/内存执行。
  - **3B-Agent**：针对墨西哥 Banorte 银行主题邮件携带可执行 `.js` 脚本的异常附件形态即时阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 119,596 字节 JScript 为明文文本，伪造 MIT 许可头、bufBlock() 拼接函数与数值数组解码骨架均可静态提取，SG 有命中面。
- **落盘二进制精确校验**：`SHA-256 = e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e9ffa7f653e257d2/e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.js)

**实证复核摘要**：该 119,596 字节 JScript 经字节核验以伪造的 // godot gdscript bridge // MIT license // 4[.]2-stable[.]489 注释头起始，内置 bufBlock() 96 字符分块拼接与基于数值数组的 tier280() 解码例程，text_tail 显示其执行末段为纯数值数组循环解码，最终载荷以编码态内嵌、未显明文；实测 urls 为空、has_pwd_input=false，无银行页面、登录框或密码输入界面，原报告 Banorte 银行诱饵与 AsyncRAT 家族归属无法由提供字节直接证实。就静态可见层而言，其本质是伪造开源出处掩护的脚本型 RAT 加载/投递器，缺乏“权限诱导”所需的 UI 欺骗要素。

**本地磁盘实测证据锚点**：
- 实测 119,596 字节 JS，text_head 以 // godot gdscript bridge // MIT license, see LICENSE // 4[.]2-stable[.]489 伪造开源头起始。
- 内置 bufBlock() 96 字符分块拼接与 tier280() 数值数组解码例程，text_tail 显示执行末段为 [23,21,64,...] 数组循环解码，最终载荷未显明文。
- urls 数组为空、has_pwd_input=false，未发现任何明文域名/URL 或密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称静态命中 'curl, iex'，但 ground_truth 的 urls 为空且头部/尾部均无 curl、iex 或 PowerShell 明文，仅有数值数组与拼接函数。
- Banorte 银行诱饵文案与 AsyncRAT 家族归属在取证片段中无直接字节证据，无法验证。
- 伪造 Godot MIT 头与 96 字符分块拼接机制则与实测字节一致。
<!-- CLAUDE_AUDIT_END -->
