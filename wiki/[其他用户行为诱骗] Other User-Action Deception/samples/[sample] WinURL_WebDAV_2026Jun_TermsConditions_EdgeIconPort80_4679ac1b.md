---
title: "[sample] WinURL_WebDAV_2026Jun_TermsConditions_EdgeIconPort80_4679ac1b（2026-06-09 法务条款Terms_Conditions.pdf.url实样：伪装Edge PDF第11号图标+裸IP@80端口WebDAV共享绕过SMB封禁）"
category: 高危权限诱导
platform: Windows
family: Port80-WebDAV-URL
sha256: 4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d
archive_sha256: fe7ee99bae89378163b340223bf85d62ff8675798937918e290ae3ccf81e90a0
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4679ac1b5a2767b3\\4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.url"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["internet_shortcut_url", "webdav_remote_share", "raw_ip_port80"]
coercion_mechanisms: ["legal_terms_document_lure", "msedge_icon_spoof"]
evasion_techniques: ["port80_webdav_smb_bypass", "raw_ip_no_domain", "trusted_binary_icon_index_spoof"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WinURL_WebDAV_2026Jun_TermsConditions_EdgeIconPort80_4679ac1b（2026-06-09 法务条款Terms_Conditions.pdf.url实样：伪装Edge PDF第11号图标+裸IP@80端口WebDAV共享绕过SMB封禁）

> **一句话画像**：**2026-06-09** 捕获的法务主题 `.pdf.url` 实样 **`Terms_Conditions.pdf.url`**（255 字节）：与 3 周后同生成器产物 `NetSupport RELEASE FORM.pdf.url`（`f141db13`）共享完全一致的非常规 CLSID **`{001261A0-0000-0000-A000-000000001213}`** 与 **`msedge.exe` `IconIndex=11`** Edge PDF 图标欺骗，指向裸 IP 80 端口 WebDAV 共享 **`file://\\2[.]27[.]160[.]147@80\share\New_Terms_Condi...`**，实证该团伙持续以法务/合同 PDF 外衣实施零本地载荷 WebDAV 投毒。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/URL` / `Port80-WebDAV-URL` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Terms_Conditions.pdf.url` / `2026-06-09` / `255` 字节 |
| 文件形态 / 静态特征命中 | `url` / `url` |
| 本地解包实体路径 | [4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.url](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4679ac1b5a2767b3/4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.url) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4679ac1b5a2767b3\4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.url`) |
| 本地加密归档包（密码 `infected`） | [4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **跨月同一非常规 CLSID（`001261A0-...-1213`）生成器铁证**：直接验证同一黑产工具链在 2026 年 6 月持续更换裸 IP 肉鸡服务器（`2[.]27[.]160[.]147` -> `85[.]11[.]161[.]22`）投递远控。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_url_internet_shortcut_webdav, port80_raw_ip_smb_bypass`
  - 诱导/胁迫机制：`legal_terms_conditions_pdf_double_ext_lure, msedge_pdf_iconindex11_visual_spoof`
  - 规避与对抗特征：`raw_ip_at_80_webdav_share_2_27_160_147, shared_nonstandard_clsid_001261A0_template`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：精准拦截 `.url` 中 `msedge.exe IconIndex=11` + 裸 IP `@80`/`@SSL` WebDAV 共享及异常 CLSID `{001261A0-...}`。
  - **HSDR（高敏行为识别）**：阻断 WebClient 挂载公网裸 IP 共享并执行远程文件。
  - **3B-Agent**：针对假法务条款 `.pdf.url` 双扩展名快捷方式即时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本是 255 字节的全明文 InternetShortcut（.url），URL、IconFile 与 IconIndex 均可由静态规则直接解析，不存在加密或不透明边界，因此 SG 静态层完全能够分析。
- **落盘二进制精确校验**：`SHA-256 = 4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4679ac1b5a2767b3/4679ac1b5a2767b37c2631ebdb6a9e2c54439029ec3464984ba452b06e1da49d.url)

**实证复核摘要**：该样本是 255 字节的全明文 Windows InternetShortcut（.url），磁盘 SHA-256 与文件名一致，静态字节直接证明 URL 指向裸 IP `2[.]27[.]160[.]147` 的 80 端口 WebDAV 共享，并最终指向 `New_Terms_Conditions_agrm_confirm_Jun8[.]exe`。文件通过 msedge[.]exe 的 IconIndex=11 借用可信程序图标，并以法务条款/PDF 外衣命名，构成零本地载荷的远程可执行体投递诱饵，但远端 .exe 的真实家族未经执行验证。全部字节可静态解析，SG 规则层可直接命中 URL 与图标字段，不存在加密或不透明边界，因此如实保留 SG/HSDR/3B-Agent。须注意，'IconIndex=11 即 PDF 图形'、原始交付名、archive_sha256 及与姊妹样本 f141db13 的同源关系均无法由本样本 ground_truth 证实，应降级为推断；且 `has_pwd_input=false` 排除密码框/登录框子类。

**本地磁盘实测证据锚点**：
- 磁盘实测为 255 字节 .url，actual_sha256 与文件名完全一致（4679ac1b…da49d），text_head 全为明文，其中包含 `URL=file://\\2[.]27[.]160[.]147@80\share\New_Terms_Conditions_agrm_confirm_Jun8[.]exe`，即通过 80 端口的裸 IP WebDAV 共享拉取远程可执行体。
- 实测 `IconFile=C:\Program Files (x86)\Microsoft\Edge\Application\msedge[.]exe` 且 `IconIndex=11`，确证它借用了 Edge 可执行文件的图标进行视觉伪装。
- 文件头实测出现非常规 CLSID `{001261A0-0000-0000-A000-000000001213}` 与 `Prop3=19,2`，且 `has_pwd_input=false`，全文不含任何密码输入框或网页登录要素。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 报告将 IconIndex=11 定为 'Edge PDF 图标'，但 ground_truth 只能确认 IconFile 指向 msedge[.]exe 且 IconIndex=11，具体图标图形无法由字节验证，属推断性表述。
- 原 MD 报告的 platform 写为 `Windows/URL`，不在规范枚举内（自动化标记 E8-PLATFORM-NONSTANDARD），应按规范平台 Windows 统一，URL 仅为文件形态。
- 原 MD 报告记载的原始交付名 `Terms_Conditions.pdf.url` 与 archive_sha256 在 ground_truth 中无对应字段，无法核验；与姊妹样本 f141db13 的同源关联也超出本样本字节证据范围。
- 标题中 '绕过 SMB 封禁' 是基于 `@80` 端口 WebDAV 语法的合理推断，ground_truth 仅直接证明 80 端口裸 IP 共享，未直接证明封禁规避行为。
<!-- CLAUDE_AUDIT_END -->
