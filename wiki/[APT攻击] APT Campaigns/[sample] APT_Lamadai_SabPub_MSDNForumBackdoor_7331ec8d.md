# [sample] APT_Lamadai_SabPub_MSDNForumBackdoor_7331ec8d（APT 定向 macOS 后门 Lamadai/SabPub/Olyx.C：LaunchAgents 驻留与反向 PTY 后门分析）

* **攻击类型**：APT 定向鱼叉恶意文档投递与无签名 macOS 后门植入（利用 Office 漏洞文档静默释放 32 位 Mach-O 后门、伪装苹果系统组件名建立 `LaunchAgents` 自启持久化并开启反向伪终端远控）
* **活跃时间与地区**：2012 年起见于 ESET 等公开披露并收录于 Objective-See 恶意样本归档（`Lamadai (Olyx, PubSab, SabPub).zip`） · 定向针对外交人员及涉藏/维等 NGO 与社会活动人士 · 原旧档案未披露本单包样本独立对应的受害设备总量与涉案金额。
* **涉事软件与样本**：
  * **恶意家族与平台**：`Lamadai / SabPub / Olyx.C` / macOS（归档关联父事件 `[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md`）
  * **核心载荷实体（`Lamadai (Olyx, PubSab, SabPub)/Olyx.C/Olyx`）**：`46,120` 字节未签名 32 位 `i386` Mach-O 可执行文件（magic `cefaedfe07000000`，`ncmds=11`，`sym_count=38`，无代码签名与 Entitlements，不依赖 `AppKit` / `Foundation` 图形框架）
  * **持久化配置与伪装标识**：`~/Library/LaunchAgents/com.apple.DockActions.plist`；plist 内 `Label` 伪装为 `com.apple.docserver`，`Program` 指向 `/Applications/Automator.app/Contents/MacOS/DockLight`（`RunAtLoad = true`）
  * **硬编码 C2 域名与引用 DTD**：`tibet.zyns.com`、`http://www.apple.com/DTDs/PropertyList-1.0.dtd`
  * **实样哈希与本地样本总库路径**：
    * 解包核心载荷 `Olyx` SHA-256：`7331ec8d56f500d8255ceca46c3df1839b58671b54f8c5aed5597065ae3547b0`
    * 外层加密归档包 `Lamadai (Olyx, PubSab, SabPub).zip` SHA-256：`aeeaf28c483980943e89fe59ef6d1104fbf4022b228bb701d1a6ae915f0da7fe`（密码 `infect3d`）
    * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Lamadai-SabPub-APT_7331ec8d56f5_Lamadai (Olyx, PubSab, SabPub).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Lamadai-SabPub-APT_7331ec8d56f500d8.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向鱼叉邮件投递与恶意文档释放

* **行为序列与强迫交互**：
  1. 依据原档案引述的 ESET 2012 年同族公开披露背景，攻击者面向特定 NGO 与社会活动人士发送定向鱼叉邮件，附件携带利用 `CVE-2012-0158` 的恶意 Word 办公文档（围绕时政或人权议题命名）。
  2. 目标在终端打开诱饵文档时触发释放流程，在本地静默释放 32 位无签名 Mach-O 后门程序 `Olyx`（`46,120` 字节）。注：原旧档案标题曾提及「MSDN 论坛伪装 URL」，但经对本地落盘 `Olyx` 二进制实样全量字符串核验，二进制内并未检出任何 MSDN 论坛 URL。
* **真实诱骗原话 / 界面文案**：原文及本地实样中未收录鱼叉邮件正文或诱饵文档标题的逐字原文；本地二进制内仅可见硬编码 C2 主机名 `tibet.zyns.com`。

#### 阶段 2：无界面纯命令行静默执行

* **行为序列与强迫交互**：
  1. 落地的 `Olyx` 为 32 位 `i386` 命令行 Mach-O 二进制，仅链接 `/usr/lib/dyld`、`/usr/lib/libgcc_s.1.dylib` 与 `/usr/lib/libSystem.B.dylib`，完全不链接 `AppKit` 或 `Foundation` 图形界面框架。
  2. 样本不包含任何苹果开发者代码签名或 Entitlements；在运行过程中不渲染任何弹窗、提示框或用户交互界面，全程在后台静默运行。
* **真实诱骗原话 / 界面文案**：本样本为无 UI 纯后台后门，二进制内部不存在面向用户的弹窗或界面文案。

#### 阶段 3：系统名伪装的 `LaunchAgents` 登录自启持久化

* **行为序列与强迫交互**：
  1. `Olyx` 二进制内部通过分段拼接路径字符串构造用户级持久化路径 `/Users/<user>/Library/LaunchAgents/com.apple.DockActions.plist`，并内嵌完整的 XML Property List 模板。
  2. 该持久化配置将任务标签 `Label` 伪装为 `com.apple.docserver`，将启动程序路径 `Program` 指向 `/Applications/Automator.app/Contents/MacOS/DockLight` 并设置 `<key>RunAtLoad</key><true/>`，借用 `com.apple.*` 与系统应用 `Automator.app` 目录命名掩盖后门驻留痕迹。
* **真实诱骗原话 / 界面文案**：

> **【持久化配置伪装标识（本地实样明文提取）】**
> * `/Library/LaunchAgents/com.apple.DockActions.plist`
> * `com.apple.docserver`
> * `/Applications/Automator.app/Contents/MacOS/DockLight`

#### 阶段 4：反向伪终端（PTY）建立与 C2 远控窃密

* **行为序列与强迫交互**：
  1. 本地实样导入符号表中包含完整网络与终端控制接口（`_gethostbyname`、`_socket`、`_connect$UNIX2003`、`_send$UNIX2003`、`_recv$UNIX2003`、`_select$UNIX2003` 以及 `_fork`、`_setsid`、`_openpty`、`_ttyname`、`_dup2`、`_execl`、`_waitpid$UNIX2003`），用于向硬编码域名 `tibet.zyns.com` 发起回连并提供交互式伪终端执行通道。
  2. 二进制内同时包含加密查找表常量片段（如用于分组加解密的常量表）；结合同族公开报道（ESET 2012），攻击者借助该远控通道下发指令并窃取受控 macOS 主机上的本地文件与敏感信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 容器与代码签名实测属性**：
  * 文件体积：`46,120` 字节；魔数 `cefaedfe07000000`（32 位 `i386` Mach-O，`ncmds=11`，`sym_count=38`）；仅链接系统基础动态库 `/usr/lib/dyld`、`/usr/lib/libgcc_s.1.dylib` 与 `/usr/lib/libSystem.B.dylib`。
  * `code_sig` 为空（`signed=false`，无 `signing_id`、无证书链、无 Entitlements），未依赖任何 GUI 框架。
* **内嵌 LaunchAgent 持久化模板与分段路径（`Olyx` 实样直接提取）**：
  * 栈拼接目标路径片段：`~/Library/LaunchAgents/com.apple.DockActions.plist`
  * 内嵌 XML Plist 原文：
  ```xml
  <?xml version="1.0" encoding="UTF-8"?> 
  <!DOCTYPE plist PUBLIC "-//Apple Computer//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
  <plist version="1.0">
  <dict>
  <key>Label</key>
  <string>com.apple.docserver</string>
  <key>Program</key>
  <string>
  /Applications/Automator.app/Contents/MacOS/DockLight
  </string>
  <key>RunAtLoad</key>
  <true/>
  </dict>
  </plist>
  ```
* **C2 与反向 Shell 导入符号**：
  * 明文主机名：`tibet.zyns.com`
  * 关键导入符号：`_gethostbyname`、`_socket`、`_connect$UNIX2003`、`_send$UNIX2003`、`_recv$UNIX2003`、`_select$UNIX2003`、`_fork`、`_setsid`、`_openpty`、`_ttyname`、`_dup2`、`_execl`、`_ioctl`、`_waitpid$UNIX2003`、`_alarm`、`_shutdown`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原旧档案未附外部权威报告 URL（样本源自 `ObjectiveSee_Local` 公开归档 `Lamadai (Olyx, PubSab, SabPub).zip`，正文参考 ESET 2012 年对 `OSX.Lamadai/Olyx` 家族的公开披露；关联父事件档案：[APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动](./%5BAPT%5D%20APT28%20OSX.Komplex%E4%B8%8E%E5%AE%9A%E5%90%91%E7%9B%91%E6%8E%A7CDDS%E5%8F%8ACallMe%E9%92%88%E5%AF%B9macOS%E5%A4%96%E4%BA%A4%E4%B8%8E%E7%A4%BE%E4%BC%9A%E6%B4%BB%E5%8A%A8%E4%BA%BA%E5%A3%AB%E7%9A%84%E9%97%B4%E8%B0%8D%E8%A1%8C%E5%8A%A8.md)）。
* **真实下载样本**：
  * 核心载荷 `Lamadai (Olyx, PubSab, SabPub)/Olyx.C/Olyx` SHA-256：`7331ec8d56f500d8255ceca46c3df1839b58671b54f8c5aed5597065ae3547b0`（外层归档 `Lamadai (Olyx, PubSab, SabPub).zip` SHA-256：`aeeaf28c483980943e89fe59ef6d1104fbf4022b228bb701d1a6ae915f0da7fe`）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Lamadai-SabPub-APT_7331ec8d56f5_Lamadai (Olyx, PubSab, SabPub).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Lamadai-SabPub-APT_7331ec8d56f500d8.bin`
  * 本地解包实体路径：`诱骗类调研wiki/corpus/samples/unpacked/7331ec8d56f500d8/Olyx`
