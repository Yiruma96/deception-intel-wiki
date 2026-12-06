---
title: "[sample] WinJS_AsyncRAT_2026Dec_BanorteBank_FakeGodotLicense_e9ffa7f6（2026-12-04 墨西哥Banorte银行诱饵BANORTE.js：120KB JScript伪造Godot游戏引擎MIT开源代码头掩护分块拼接与AsyncRAT投递）"
category: 高危权限诱导
platform: Windows/JS
family: AsyncRAT
sha256: e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776
archive_sha256: 9272abc6c9c9366676f55665a8f1246c80c469b401f2f1c62c87b1e5ce01f7d8
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e9ffa7f653e257d2\e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e9ffa7f653e257d286f6ce2116d4fb9c2de32ed729884a3f112c8c7a37da0776.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_wscript_jscript_dropper
  - banking_document_social_lure
coercion_mechanisms:
  - mexican_banorte_bank_attachment_lure
evasion_techniques:
  - fake_godot_gdscript_mit_license_source_header
  - 96char_chunked_string_assembly_120kb
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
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
