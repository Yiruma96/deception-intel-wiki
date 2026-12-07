---
title: "[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密"
category: "APT攻击"
hop: "Hop 27B"
active_period: "2023–2025"
region: "东欧、欧洲、非洲与南美政府及国防机构"
target_os: "Webmail（Roundcube / Horde / MDaemon / Zimbra）"
actor_type: "APT"
incubation_mechanism: "零点击与1-Click漏洞利用链"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - APT档案
  - APT攻击
  - "Hop 27B"
---

# [APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：零点击与1-Click漏洞利用链） ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：东欧、欧洲、非洲与南美政府及国防机构 ｜ **目标端侧**：Webmail（Roundcube / Horde / MDaemon / Zimbra） ｜ **关联组织/家族**：APT28 / Forest Blizzard / Sednit（俄 GRU）

## 一、事件核心摘要

ESET 披露俄 GRU 关联组织 APT28 发起的 Operation RoundPress 行动：向使用自建 Webmail（Roundcube、Horde、MDaemon、Zimbra）的政府与国防人员投递新闻/政务主题 HTML 鱼叉邮件，受害者仅需打开阅读正文即触发 XSS 漏洞静默注入 SpyPress 恶意 JS 窃取邮箱与绕过 2FA。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 定制时政鱼叉投递：向自建 Webmail 的高价值政军目标发送新闻或政务主题 HTML 邮件。
- 2. 仅阅读正文无需下载：目标在浏览器 Webmail 中正常打开查看邮件，无需点击附件或外链。
- 3. XSS 注入 SpyPress 脚本：利用 Webmail XSS 漏洞在页面上下文中静默执行 SpyPress JavaScript。
- 4. 窃取凭据与绕过 2FA：窃取邮件正文、联系人与凭据，在 MDaemon 下甚至配置 2FA 绕过规则。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 受影响 Webmail：Roundcube、Horde、MDaemon、Zimbra；JS 载荷家族：SpyPress。

## 四、一手权威报告逐字原话

> In Operation RoundPress, the compromise vector is a spearphishing email leveraging an XSS vulnerability to inject malicious JavaScript code into the victim's webmail page.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/page-tagger: 监控 Webmail 域内异常脚本外发邮箱正文、联系人或修改 2FA/转发规则请求。

## 六、一手权威信源

- [Operation RoundPress targeting high-value webmail servers - ESET](https://www.eset.com/blog/en/research/operation-roundpress/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202610_APT28_rmDOC_DownloadsA56CommandLoop_AutoSubmitHTMLCovertC2_66780499|Windows 2026-10 俄罗斯 GRU APT28 双向隐蔽浏览器 C2 宏文档 rm.doc（监控 Downloads\*.a56 取指令 + 拼接 .htm/.xhtml 经浏览器自动表单回传 + 清理下载痕迹实样）]]（`2026-10-20` | `Windows` | `6678049918dd`）
- [[samples/[sample] Windows_202610_APT28_0032DOC_DualWebhook_ZeroClickIncludePicture_PT61MSystemTask_49e27649|Windows 2026-10 俄罗斯 GRU APT28 双 Webhook 间谍文档 0032.doc（零点击 INCLUDEPICTURE 已读回执 + Enable Content 宏建 61 分钟 SYSTEM 任务 + HTML 表单自动回传实样）]]（`2026-10-20` | `Windows` | `49e276498fc4`）
- [[samples/[sample] APT_202601_Russia_Sandworm_GRU_FakeWindowsKB284726_InlineCSharpWiper_PS1_033cb31c|APT 2026-01 俄 GRU Sandworm（首次入库组织）假微软补丁 KB284726.ps1（内联 C# RandomByteWriter 覆写擦除器 + 自删重启实样）]]（`033cb31c081f` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_202312_Russia_Turla_OLE2Macro_AutoOpen_WSyShell_Doc_2299ff9c|APT 2023-12 俄 FSB Turla 伪装 .docx 的 OLE2 宏文档（AutoOpen + WScript.Shell/WSy.Shell 实样）]]（`2299ff9c7e59` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_202610_Russia_APT28_DesignDocm_AutoSubmitHTMLFormExfil_SYSTEMTask_a3b44405|APT 2026-10 俄 GRU APT28 宏文档 design.docm（伪 SYSTEM 计划任务 XML + 自动提交 HTML 表单隐蔽外传实样）]]（`a3b44405112e` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_UNC4057_202611_Euro50ConceptNote_OctalURI_PDF_30f70aff|UNC4057 APT 2026-11 欧洲政策简报 Euro50_Compact_Concept_Note_Revised_2026.pdf（首例 PDF 八进制转义 /URI 规避实样）]]（`30f70aff08c8`，`Windows`，永久落盘验证）
