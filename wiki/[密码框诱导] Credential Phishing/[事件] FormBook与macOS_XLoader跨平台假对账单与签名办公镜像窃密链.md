# [事件] FormBook 与 macOS XLoader 跨平台假对账单及签名办公镜像窃密链

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2025 · 全球 Windows 与 macOS 办公终端（ESET 2025 H2 报告 GuLoader 投递量激增近 30 倍）
* **涉事软件与样本**：Windows `FormBook`（`AprilSAO2025.xls` `33A1696D69874AD86501F739A0186F0E4C0301B5A45D73DA903F91539C0DB427`、解密载荷 `3843F96588773E2E463A4DA492C875B3241A4842D0C087A19C948E2BE0898364`）与 macOS `XLoader`（伪装签名镜像 `OfficeNote.dmg`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | Windows 端群发伪装采购订单与对账单的 Word/Excel 钓鱼邮件；macOS 端分发伪装正版办公笔记应用的苹果开发者签名镜像 `OfficeNote.dmg`。 | **【假对账单与伪装正版办公应用】**<br>（一手报告未逐字摘录邮件正文） |
| **2. 诱导进入/下载** | 诱骗用户打开文档触发 Office 漏洞（`CVE-2017-11882` / `CVE-2017-0199`）或在 macOS 端拖入应用程序运行。 | — |
| **3. 端内强迫交互** | 建立自启动持久化并通过进程注入隐藏自身，全面钩取浏览器表单、邮件客户端与系统剪贴板。 | — |
| **4. 盗刷/收割** | 持续捕获键盘击键与明文表单凭据，经加密信道批量回传 C2。 | — |

### 汇聚信源与样本
* [FortiGuard Labs: How a Malicious Excel File (CVE-2017-0199) Delivers FormBook (2025)](https://www.fortinet.com/de/blog/threat-research/how-a-malicious-excel-file-cve-2017-0199-delivers-the-formbook-payload)
* [SentinelOne: XLoader's Latest Trick — New macOS Variant Disguised as Signed OfficeNote App](https://www.sentinelone.com/blog/xloaders-latest-trick-new-macos-variant-disguised-as-signed-officenote-app/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202402_Pikabot_PictetSwissBank_ZeroJS_MetaRefreshSMB_HTML_f9cb5a9e|Web 2024-02 Pikabot 仿瑞士百达私人银行 pictet.com 零脚本 HTML VOLUPTAS0M.html（纯 meta refresh 跳转裸 IP file:// SMB 实样）]]（`f9cb5a9eedc3` · `Web` · 本地实样已落盘）
