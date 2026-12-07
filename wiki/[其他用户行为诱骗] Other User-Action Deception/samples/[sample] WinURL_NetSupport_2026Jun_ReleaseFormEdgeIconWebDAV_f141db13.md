---
title: "[sample] WinURL_NetSupport_2026Jun_ReleaseFormEdgeIconWebDAV_f141db13（2026-06-30 NetSupport远控RELEASE FORM.pdf.url：伪装Edge PDF图标+裸IP@80端口WebDAV共享投放）"
category: 高危权限诱导
platform: Windows
family: NetSupport-WebDAV
sha256: f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621
archive_sha256: 78e10617962070b3a28fc401340a17a32d8d2882f49083aee90c74a196420058
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f141db13721b9f02\\f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.url"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["internet_shortcut_webdav", "remote_exe_delivery", "icon_spoof_lure"]
coercion_mechanisms: ["fake_pdf_icon_lure", "release_form_business_lure"]
evasion_techniques: ["raw_ip_port80_webdav", "msedge_iconindex_spoof", "nonstandard_clsid_header"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinURL_NetSupport_2026Jun_ReleaseFormEdgeIconWebDAV_f141db13（2026-06-30 NetSupport远控RELEASE FORM.pdf.url：伪装Edge PDF图标+裸IP@80端口WebDAV共享投放）

> **一句话画像**：**2026-06-30** 捕获的 `NetSupport` 远控投递样本 `RELEASE FORM.pdf.url`（229 字节）：精准指定 **`IconFile=...\msedge.exe` + `IconIndex=11`**（Edge 内置 PDF 图标索引）制造逼真 PDF 文件外观，并利用 **`file://\\85[.]11[.]161[.]22@80\share\Rate_RATE_AGR_...`** 裸 IP `@80` 语法强制走 HTTP 80 端口 WebDAV 绕过企业防火墙对 445/SMB 端口的封禁。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `NetSupport-WebDAV` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `RELEASE FORM.pdf.url` / `2026-06-30` / `229` 字节 |
| 文件形态 / 静态特征标记 | `url` / `url` |
| 本地解包实体路径 | [f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f141db13721b9f02/f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f141db13721b9f02\f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.url`) |
| 本地加密归档包（密码 `infected`） | [f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **像素级 Edge PDF 图标欺骗**：在 Windows 10/11 默认以 Edge 打开 PDF 的环境下，`msedge.exe` 第 11 号图标叠加隐藏 `.url` 扩展名，肉眼几乎无法与真实 `RELEASE FORM.pdf` 区分。
- **裸 IP `@80` 端口 WebDAV 绕过 SMB 封锁**：通过 `\\IP@80\share\...` 语法迫使系统经 80 端口拉取远端共享并落地 `NetSupport` 商用远控组件，同时在 Wave 30 同期 `Terms_Conditions.pdf.url`（`4679ac1b`）中复现同一套生成器模板（相同非常规 GUID `{001261A0-0000-0000-A000-000000001213}`）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, rmm_netsupport_rat_delivery`
  - 诱导/胁迫机制：`release_form_pdf_double_extension_lure, msedge_pdf_iconindex11_visual_spoof`
  - 规避与对抗特征：`raw_ip_at_80_webdav_port_syntax, nonstandard_clsid_header_url`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准拦截 `.url` 中同时出现 `msedge.exe`（`IconIndex=11`）图标伪装与裸 IP `@80`/`@SSL` UNC WebDAV 共享路径的高危组合。
  - **HSDR（高敏行为识别）**：拦截从外部公网 WebDAV 共享直接启动 `NetSupport`（`client32.exe`）或脚本解释器的执行链。
  - **3B-Agent**：针对法务/签署类 `RELEASE FORM.pdf` 双扩展名快捷方式提示真实指向为公网 IP 共享。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 .url 是 229 字节的全明文文本，其 URL、IconFile、CLSID 头都可被 SG 静态规则直接命中；但远端 WebDAV 共享上的 EXE 不在样本包内，因此 SG 层无法覆盖载荷判定。
- **落盘二进制精确校验**：`SHA-256 = f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f141db13721b9f02/f141db13721b9f0248e4eb482bd0462995c920595ed9e87e704f841543f63621.url)

**实证复核摘要**：本地实测字节证实，该样本是一个 229 字节的 InternetShortcut：它用 msedge[.]exe 的 IconIndex=11 把自身伪装成 PDF 文档图标，再通过 `file://\85[.]11[.]161[.]22@80\share\` 这样的 UNC 端口语法，从裸 IP 的 80 端口 WebDAV 共享中拉取 `Rate_RATE_AGR_Jun29[.]exe`，属于典型的快捷方式型远程载荷投递，并不属于权限诱导。上述全部静态构造在 SG 层即可完整命中，字节中没有出现任何权限弹窗、UAC 或系统设置跳转元素，因此应从 [高危权限诱导] 改归到加载器/远控投递子赛道。需要诚实说明的是：样本包内只有这一个 .url 文件，被拉取的 EXE 与 MD 所述的 NetSupport 家族归因都没有字节支撑，真实载荷能力必须依赖动态沙箱取证。

**本地磁盘实测证据锚点**：
- 样本实际是 229 字节的文本文件，magic 头为 `5b7b303031323631`，即 `[{001261`；其 SHA-256 与文件名一致（f141db13…），可证实它是带 CLSID 段的 InternetShortcut 文本，而不是 PDF。
- `IconFile=C:\Program Files (x86)\Microsoft\Edge\Application\msedge[.]exe` 配合 `IconIndex=11`，借用 Edge 内置图标索引伪装出文档的外观。
- `URL=file://\\85[.]11[.]161[.]22@80\share\Rate_RATE_AGR_Jun29[.]exe` 使用 UNC `@80` 端口语法，从裸 IP 的 80 端口 WebDAV 共享拉取 EXE；同时 `IDList=` 为空、`HotKey=0`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 报告把该样本的家族断言为 NetSupport 远控，但 ground_truth 中只能看到 .url 指向 Rate_RATE_AGR_Jun29[.]exe；包内没有被拉取载荷的字节，因此这一家族归因无法验证。
- 原 MD 报告称原始文件名为 `RELEASE FORM.pdf.url`、首次捕获时间为 2026-06-30，但本地落盘的实际文件名是哈希名 f141db13….url；原文件名与捕获时间在 ground_truth 中都无据可查。
- 原 MD 报告在 parent_event 标题中称其滥用 TryCloudflare 云隧道，但本样本 URL 实际是裸 IP 85[.]11[.]161[.]22@80，与父事件的叙事不一致。
- 原 MD 报告把该样本归入「高危权限诱导」目录，但字节内容中并不存在任何权限弹窗、UAC 或系统设置跳转诱导元素，其实质是图标伪装的 WebDAV EXE 加载器，子赛道归类有误。
<!-- CLAUDE_AUDIT_END -->
