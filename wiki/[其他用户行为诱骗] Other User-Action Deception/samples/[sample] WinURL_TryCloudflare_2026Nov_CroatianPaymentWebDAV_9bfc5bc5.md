---
title: "[sample] WinURL_TryCloudflare_2026Nov_CroatianPaymentWebDAV_9bfc5bc5（2026-11-30 克罗地亚语付款通知双扩展名Obavijest_o_placanju.pdf.url：滥用TryCloudflare云隧道WebDAV远程执行document.vbs）"
category: 高危权限诱导
platform: Windows
family: TryCloudflare-WebDAV-URL
sha256: 9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62
archive_sha256: 611c6c93775ca24343f78fceab6011295ed4fc9692128b4f95eee948ef115f53
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9bfc5bc539ab0b9a\\9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.url"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["internet_shortcut_file", "webdav_remote_share", "vbs_script_execution"]
coercion_mechanisms: ["double_extension_file_lure", "trusted_system_icon_disguise"]
evasion_techniques: ["file_protocol_ssl_webdav_mount", "ephemeral_trycloudflare_tunnel_domain", "fileless_remote_script_chain"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinURL_TryCloudflare_2026Nov_CroatianPaymentWebDAV_9bfc5bc5（2026-11-30 克罗地亚语付款通知双扩展名Obavijest_o_placanju.pdf.url：滥用TryCloudflare云隧道WebDAV远程执行document.vbs）

> **一句话画像**：**2026-11-30** 最新捕获的 Windows `.url` 快捷方式实样 `Obavijest_o_placanju.pdf.url`（克罗地亚语“付款通知”，242 字节）：利用 Windows 默认隐藏 `.url` 后缀呈现“PDF 付款回单”假象，双击后通过 `file://` 协议自动挂载临时 Cloudflare 隧道 WebDAV 目录（`treasurer-dietary-designed-conversation[.]trycloudflare[.]com@SSL/DavWWWRoot/document[.]vbs`）直接拉起远程 VBS 脚本。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `TryCloudflare-WebDAV-URL` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Obavijest_o_placanju.pdf.url` / `2026-11-30` / `242` 字节 |
| 文件形态 / 静态特征标记 | `url` / `url` |
| 本地解包实体路径 | [9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9bfc5bc539ab0b9a/9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9bfc5bc539ab0b9a\9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.url`) |
| 本地加密归档包（密码 `infected`） | [9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **零本地载荷落地规避网关查杀**：附件主体仅 242 字节纯文本 `[InternetShortcut]`，不含任何恶意二进制或脚本内容，规避传统邮件内容查杀。
- **`@SSL/DavWWWRoot` WebDAV 透明远程执行**：利用 Windows WebClient 服务自动将 `trycloudflare[.]com@SSL/DavWWWRoot` 映射为类本地 UNC 路径并调用 `wscript.exe` 执行远端 `document.vbs`，且免费临时域名随用随弃。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, trycloudflare_quick_tunnel_abuse`
  - 诱导/胁迫机制：`croatian_payment_notification_double_ext_pdf_url, windows_hidden_url_extension_deception`
  - 规避与对抗特征：`file_proto_ssl_davwwwroot_remote_vbs, ephemeral_trycloudflare_domain_rotation`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：极简确定性静态规则即可 100% 检出 `.url` 文件中 `URL=file://` 或 UNC 路径指向 `trycloudflare.com` / `@SSL/DavWWWRoot` 且以 `.vbs/.js/.wsh/.lnk` 结尾的高危模式。
  - **HSDR（高敏行为识别）**：拦截由 Explorer 通过 WebClient（`DavWWWRoot`）挂载外部未知公网主机并拉起脚本解释器的行为链。
  - **3B-Agent**：结合“付款通知 `.pdf.url`”双扩展名诱饵语义向用户提示远程 WebDAV 执行风险。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 242 字节全文为明文 ASCII InternetShortcut 文本，CLSID、URL、IconFile 字段逐字节可读，SG 静态层完全可解，无需降级为不透明二进制口径。
- **落盘二进制精确校验**：`SHA-256 = 9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9bfc5bc539ab0b9a/9bfc5bc539ab0b9ac055f73b8b02cbecf7ee3ad2a336053868e0607f2fe5dc62.url)

**实证复核摘要**：该样本为 242 字节的 Windows InternetShortcut（`.url`）明文文本，头部 `[{000214A0-…}]` 与 `[InternetShortcut]` 段完整可见，SHA-256 与落盘字节一致。其 `URL=file://treasurer-dietary-designed-conversation[.]trycloudflare[.]com@SSL/DavWWWRoot/document[.]vbs` 利用 WebDAV 重定向器在双击时挂载远端 trycloudflare 临时隧道共享并执行 `document[.]vbs`，本地无载荷落地，属远程脚本投递链。文件中 `has_pwd_input=false`、无任何权限请求或登录界面，故不应计入「高危权限诱导」或密码框诱导，应重新归类为无 UI 的后台投递子赛道。原始「付款通知」文件名不在本地取证事实内，静态结论仅限该 242 字节明文可证部分。

**本地磁盘实测证据锚点**：
- `magic=5b7b303030323134`，text_head 以 `[{000214A0-0000-0000-C000-000000000046}] Prop3=19,9 [InternetShortcut]` 开头，确证为 242 字节 Windows InternetShortcut（`.url`）文件，SHA-256 与落盘字节一致。
- `URL=file://treasurer-dietary-designed-conversation[.]trycloudflare[.]com@SSL/DavWWWRoot/document[.]vbs`，经 WebDAV 重定向器以 `file://` 协议挂载远端 trycloudflare 隧道共享并执行 `document[.]vbs`，本地无载荷落地。
- `IconFile=C:\Windows\system32\url[.]dll`、`IconIndex=0`、`HotKey=0`；同时 `has_pwd_input=false`、`urls=[]`，证明文件既无密码输入控件也无权限请求界面，属后台投递而非凭据钓鱼 UI。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与正文称原始交付文件名为 `Obavijest_o_placanju.pdf.url`（克罗地亚语“付款通知”），但 ground_truth 的 file_name 仅为哈希名 `9bfc5bc5….url`，归档内文件名与「付款通知」诱饵主题无法由本地字节/解包事实验证，属未经验证的元数据。
- 原 MD 将样本归入「高危权限诱导」赛道，但字节层面不存在任何 UAC/权限请求/授权诱导界面或提示文本，实为无 UI 的远程脚本投递链，赛道标签与实测行为不符。
- ground_truth 的 `urls` 字段为空数组，说明采集管线未捕获 `file://` 形式的 WebDAV URL（仅匹配 http(s)），原 MD 对此 IOC 提取盲区未作披露。
<!-- CLAUDE_AUDIT_END -->
