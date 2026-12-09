# [事件] MITRE ATT&CK 恶意文件用户执行规范（2026-05 更新）：跨端与 macOS 伪造安装包及加密压缩包诱导执行链

* **攻击类型**：执行（Execution）——用户执行（User Execution）：借助社会工程诱导受害者主动打开恶意文档、磁盘映像或加密归档文件
* **活跃时间与地区**：规范条目创建于 2020-03-11，于 2026-05-12 更新至版本 1.6 · 全球 Linux、Windows 与 macOS 企业终端环境 · 原规范未披露单一发案数、感染量或涉案金额
* **涉事软件与样本**：
  * **受利用文件载体**：Office 宏文档（`.doc`/`.xls`/`.rtf`）、PDF、Windows 快捷方式与脚本（`.lnk`/`.vbs`/`.hta`/`.msi`）、磁盘映像（`.iso`/`.img`）、压缩归档（`.zip`/`.rar`/`.cab`）及 macOS 磁盘映像与应用包（`.dmg`/`.app`/`.scpt`）
  * **代表性关联家族与活动**：macOS 与跨端代表包括 `OSX/Shlayer`、`Bundlore`、`BeaverTail`、`APT38`、`Sapphire Sleet`；跨平台典型家族与活动包括 `Gallmaker`、`Lokibot`、`OilRig`、`Lazarus Group`（`Operation Dream Job`）、`Contagious Interview`、`Mustang Panda`、`Kimsuky`、`Lumma Stealer`、`Water Curupira` 等（原规范未披露样本哈希，无本地样本归档）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉投递与主题伪装引流

* **行为序列与强迫交互**：
  1. 攻击者常紧随鱼叉式邮件附件、共享目录投放、云盘或社交媒体邀请发起投递，将恶意文件伪装为常规业务文档、软件更新或招聘测试材料（如 `Lazarus Group` 伪造航空防务领域职位描述，`Contagious Interview` 伪装编码测试，`BeaverTail` 伪装为 `MicroTalk`、`FreeConference` 等远程会议或聊天安装程序，`Bundlore` 伪装为 Flash Player 更新）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者常使用熟悉的文件命名惯例，对文件实施密码保护并向受害者附带具体的打开操作指引；`APT38` 曾以修复在线会议虚假连接故障为由诱导打开恶意脚本文件。

#### 阶段 2：加密归档与诱饵掩护绕过

* **行为序列与强迫交互**：
  1. 攻击者将载荷封装于加密压缩包、磁盘映像或自带正常外观诱饵文档的可执行包内（如 `CLAIMLOADER`、`Kimsuky`、`Mustang Panda`、`WIRTE`），在运行恶意载荷的同时展示诱饵文档以降低受害者警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导用户主动打开与交互放行

* **行为序列与强迫交互**：
  1. 受害者依据附带说明或文件内警示主动触发执行：在 macOS 上挂载并运行伪造的 `.dmg` 或 `.app` 文件（如 `OSX/Shlayer`、`Bundlore`），在 Office 文档警示栏中点击启用宏内容（如 `Gallmaker`、`Lokibot`、`OilRig`、`Molerats`），或解压带密码归档后双击内部可执行文件与快捷方式。
* **真实诱骗原话 / 界面文案**：

> **【恶意文档界面提示】**
> * `"enable content"`（启用内容——`Gallmaker`、`Lokibot`、`OilRig` 等通过警示条诱导受害者点击放行内置宏的原词提示）

#### 阶段 4：载荷激活与防御监测要点

* **行为序列与强迫交互**：
  1. 用户交互触发后，由文档阅读器、归档工具或安装引导流程向用户可写目录落地文件并派生可疑脚本解释器或系统工具。防御侧需部署应用控制与终端行为拦截策略，关联下载/打开文件、隔离属性状态及后续异常子进程派生链。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [User Execution: Malicious File, Sub-technique T1204.002 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1204/002)
