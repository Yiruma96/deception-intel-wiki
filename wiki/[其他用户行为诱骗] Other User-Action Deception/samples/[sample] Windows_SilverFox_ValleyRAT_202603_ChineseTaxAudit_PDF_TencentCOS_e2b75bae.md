---
title: "国内银狐 SilverFox / ValleyRAT 2026-03 税务抽查涉税企业名单 PDF（直链腾讯云广州 COS 桶下载 7z 与木马实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "ValleyRAT (SilverFox)"
sha256: e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc
first_seen: "2026-03-13"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e2b75baeb7ed21fb\\e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.pdf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.zip"
attack_surface: ["PDF-URI-Link-Lure", "Cloud-Bucket-Payload-Hosting"]
coercion_mechanisms: ["chinese-tax-audit-company-list-lure"]
evasion_techniques: ["tencent-cos-whitelist-hosting", "multi-variant-payload-links"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 国内银狐 SilverFox / ValleyRAT 2026-03 税务抽查涉税企业名单 PDF（直链腾讯云广州 COS 桶下载 7z 与木马实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc` |
| **原始交付文件名 / 归档** | `Shui Wu Chou Cha She Shui Qi Ye Ming Dan .pdf` |
| **归属家族 / 赛道** | `ValleyRAT (SilverFox)` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-03-13`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `158,441` 字节 |
| **本地落盘路径（永久留存）** | [e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e2b75baeb7ed21fb/e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.pdf) |
| **本地归档路径** | [e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.zip) |
| **父级事件档案** | [[[事件] 银狐Silver Fox与ValleyRAT冒充税务稽查与电子发票结合BYOVD强杀安全软件]] |

## 2. 核心发现摘要

2026-03-13 捕获的国内高发黑产团伙 **银狐（SilverFox / `ValleyRAT`）** 真实中文税务抽查 PDF 诱饵 `Shui Wu Chou Cha She Shui Qi Ye Ming Dan .pdf`（“税务抽查涉税企业名单”，154 KB，关联仿 360 域标签 `9010-360sdgg-com`）。PDF 内嵌多条直接指向 **腾讯云广州对象存储 COS（`00-1321729461[.]cos[.]ap-guangzhou[.]myqcloud[.]com`）** 的 `/URI` 下载链，URL 解码后清晰暴露 **`2024年12月份税务抽查名单公示.7z`**、`2024.7z`、`24-12-13uninstall.exe` 与 `uninstall.exe`，精准呈现国内企业微信/邮箱高频遭遇的“假税务稽查 + 国内公有云 COS 托管”完整投递链。

## 3. 逆向与静态结构实证

- 中文原生税务抽查 URL 铁证：PDF `/URI` 实测提取 `hxxps://00-1321729461[.]cos[.]ap-guangzhou[.]myqcloud[.]com/2024%E5%B9%B412%E6%9C%88%E4%BB%BD%E7%A8%8E%E5%8A%A1%E6%8A%BD%E6%9F%A5%E5%90%8D%E5%8D%95%E5%85%AC%E7%A4%BA[.]7z`（即 `2024年12月份税务抽查名单公示.7z`）及多个伪装卸载程序的 `uninstall.exe` 载荷，并附带 `www[.]baidu[.]com` 干扰链。
- 国内公有云白域寄生：借 `myqcloud[.]com` 腾讯云官方 COS 域名绕过企业防火墙域名白名单，对国内政企财务极具杀伤力。

## 4. 完整诱导与攻击链还原

经微信/企业微信/邮件向财务发送“税务抽查涉税企业名单”PDF -> 受害者点击 PDF 内“点击下载完整公示名单”超链接 -> 从腾讯云 COS 下载 `2024年12月份税务抽查名单公示.7z` -> 解压双击内嵌伪装程序植入 `ValleyRAT` 实施强杀安全软件与网银 U 盾盗刷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-PDF-URI-Link-Phishing`, `Web-TencentCloud-COS-Abuse`, `Windows-Tax-SpearPhishing-RAT`
- **诱导心理机制**：`chinese-tax-audit-enterprise-list-lure`
- **对抗逃逸特征**：`tencent-cloud-cos-whitelist-hosting`, `multi-variant-uninstall-exe-links`, `url-encoded-chinese-7z-payload`
- **分层落地判定**：`SG` 针对含中文“税务抽查/稽查/公示”语义的 PDF 内嵌 `*.myqcloud.com/*.7z` 或 `*.exe` 下载链设立国内专属高危规则；`page-tagger` 识别假公文下载按钮；`HSDR` 与 `3B-Agent` 在财务终端拦截解压自云存储压缩包的未知白加黑/BYOVD 载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — PDF 内明文嵌入指向腾讯云 COS 桶的 .msi/.exe/.7z 直链与税务抽查诱饵，属 SG 可静态提取的诱骗投递特征。
- **落盘二进制精确校验**：`SHA-256 = e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e2b75baeb7ed21fb/e2b75baeb7ed21fb8f27984f941286770d1c3c0b60fce8d7fa5b167bd24ba6dc.pdf)

**实证复核摘要**：该 PDF 为钓鱼载体本身，正文链接直接指向腾讯云广州 COS 桶上的 MSI、EXE 与中文命名 7z 载荷，形成税务抽查诱饵到云端分发的完整链条。静态边界为字节级可读（printable_ratio=0.55），但下游 MSI/EXE 的实际行为不在本样本字节范围内。

**本地磁盘实测证据锚点**：
- PDF 内实测 URI 动作指向 hxxps://6-1321729461[.]cos[.]ap-guangzhou[.]myqcloud[.]com/lnstaller[.]msi 及 hxxps://00-1321729461[.]cos[.]ap-guangzhou[.]myqcloud[.]com/24-12-13uninstall[.]exe 等多个载荷直链
- 另含 URL 编码中文名的 2024 年 12 月份税…7z 直链与 2024[.]7z、uninstall[.]exe 多版本变体链接

**自查纠偏记录（较旧版报告修正项）**：
- urls 字段混入 Adobe/W3C 命名空间与 hxxp://www[.]baidu[.]com 等良性串，出手证据需剔除噪声仅保留 COS 载荷直链
<!-- CLAUDE_AUDIT_END -->
