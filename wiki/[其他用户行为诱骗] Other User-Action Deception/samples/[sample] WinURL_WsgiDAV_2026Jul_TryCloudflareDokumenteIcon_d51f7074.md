---
title: "[sample] WinURL_WsgiDAV_2026Jul_TryCloudflareDokumenteIcon_d51f7074（2026-07-29 德语DOKUMENTE WsgiDAV云隧道.url：shell32.dll图标伪装+TryCloudflare远程目录挂载）"
category: 高危权限诱导
platform: Windows
family: WsgiDAV-TryCloudflare
sha256: d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee
archive_sha256: b8a640f2bb93dfc6be8e1760a5b81030ea727461472bf54e6eb73a8ab152f27d
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d51f7074611b7384\\d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.url"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["internet_shortcut_webdav_mount", "trycloudflare_quick_tunnel", "remote_share_payload_staging"]
coercion_mechanisms: ["german_dokumente_folder_lure", "generic_document_icon_disguise"]
evasion_techniques: ["shell32_dll_icon_spoof", "davwwwroot_path_masquerade", "ephemeral_cloudflare_hostname"]
solvable_layers: ["SG", "HSDR"]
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
# [sample] WinURL_WsgiDAV_2026Jul_TryCloudflareDokumenteIcon_d51f7074（2026-07-29 德语DOKUMENTE WsgiDAV云隧道.url：shell32.dll图标伪装+TryCloudflare远程目录挂载）

> **一句话画像**：**2026-07-29** 捕获的德语主题 `WsgiDAV` `.url` 快捷方式实样（207 字节）：指定 `IconFile=shell32.dll,1` 伪装为常规文档图标，点击后借 `file://junction-equation-kodak-counseling[.]trycloudflare[.]com@SSL/DavWWWRoot/DOKUMENTE` 在资源管理器中透明打开远程伪造文档目录，诱导用户双击其中的恶意可执行或脚本文件。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `WsgiDAV-TryCloudflare` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee` / `2026-07-29` / `207` 字节 |
| 文件形态 / 静态特征标记 | `url` / `url` |
| 本地解包实体路径 | [d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d51f7074611b7384/d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d51f7074611b7384\d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.url`) |
| 本地加密归档包（密码 `infected`） | [d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **模拟本地文件夹诱导二次点击**：不同于直接指向单文件 `.vbs`，该样本将目标设为远端 `DOKUMENTE` 目录，使资源管理器呈现酷似本地下载目录的视觉体验，消解受害者对远端互联网文件的戒备。
- **与同期多语种 TryCloudflare 样本同源**：共用标准 `{000214A0-0000-0000-C000-000000000046}` 属性头与 `@SSL/DavWWWRoot` WebDAV 投递框架。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, trycloudflare_quick_tunnel_abuse`
  - 诱导/胁迫机制：`german_dokumente_folder_shell32_icon_spoof`
  - 规避与对抗特征：`wsgidav_trycloudflare_davwwwroot_mount, shell32_dll_index1_document_icon`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 `.url` 指向公网 `trycloudflare.com@SSL/DavWWWRoot` 且自定义 `shell32.dll` 图标的特征。
  - **HSDR（高敏行为识别）**：对非内网白名单域名的 WebClient WebDAV 挂载会话施加执行阻断与安全隔离。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 样本为 207 字节纯文本 InternetShortcut（.url），URL、IconFile、CLSID 等字段均以明文字节完整可读可验证，不存在加密或加壳边界，故保留 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d51f7074611b7384/d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee.url)

**实证复核摘要**：该样本为 207 字节纯文本 InternetShortcut（.url），SHA-256 与本地落盘完全一致，全部字段静态可读。其 URL 指向经 TryCloudflare 快速隧道暴露的 WsgiDAV WebDAV 目录（@SSL + DavWWWRoot/DOKUMENTE），并借 IconFile=shell32.dll,1 的系统通用图标与德语「文档」路径名，诱导用户挂载远程共享后双击其中载荷。字节层面可确证 URL、图标与快捷方式结构完整，但挂载后的目录内容与最终载荷未在本次取证中留存，实际执行链属于基于同类手法的推断而非本地实证。样本语义为快捷方式图标伪装投递，并非诱导授予权限，建议归入诱骗投递子赛道重分类归档。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 为 `d51f7074611b7384b6405179826b559f0b0682d6034750eae21f81085007e3ee`，与磁盘字节一致，体积 207 字节，文件头十六进制 `5b496e7465726e65` 对应 `[Interne`，确证为明文 InternetShortcut 文本文件。
- text_head 明文包含 `URL=file://junction-equation-kodak-counseling[.]trycloudflare[.]com@SSL/DavWWWRoot/DOKUMENTE`，即以 `@SSL` 语法启用 WebDAV-over-HTTPS 的远程共享挂载地址，主机为 TryCloudflare 快速隧道临时域名，路径名 DOKUMENTE 为德语「文档」。
- 同一 text_head 中 `IconFile=shell32[.]dll,1` 使该网络快捷方式在资源管理器呈现为 Windows 通用文件/文档图标，掩盖其指向远程网络位置的真实属性；`has_pwd_input: false` 表明不含任何密码输入框或登录界面元素。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的自动解析 `urls` 数组为空，而 text_head 明文含 `URL=file://…`，说明 .url 解析器未提取 InternetShortcut 的 URL 字段，MD 引用的地址只能由 text_head 佐证。
- 父事件名与 MD 标题称「假PDF快捷方式」，但实测 `IconFile=shell32[.]dll,1` 为 Windows 通用文件/文档图标，并非 PDF 关联图标，「假PDF」表述缺乏字节支撑，应改为「通用文档图标伪装」。
- MD 称点击后在资源管理器打开远程目录并诱导双击其中恶意程序，此系 WebDAV 投递手法的合理推断；ground_truth 仅含快捷方式本体，未留存挂载后目录内容或最终载荷，该段应标注为推断而非本地实证。
- `platform: Windows/URL` 不符合规范平台枚举（应为 Windows），触发 E8-PLATFORM-NONSTANDARD；且样本行为属「快捷方式图标伪装 + WebDAV 远程投递」的诱骗点击链，与「高危权限诱导」（诱导授予敏感权限）分类语义不符，应重分类至诱骗投递子赛道。
<!-- CLAUDE_AUDIT_END -->
