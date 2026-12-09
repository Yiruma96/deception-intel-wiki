# [事件] MITRE ATT&CK macOS Gatekeeper 绕过规范：隔离属性剥离与信任控制篡改机制

* **攻击类型**：防御规避（Defense Impairment / Defense Evasion）——破坏信任控制（Subvert Trust Controls）：绕过 macOS Gatekeeper 隔离标记、代码签名与公证核验防线
* **活跃时间与地区**：规范条目创建于 2020-02-05、最近更新于 2026-05-12（Version 2.0） · 全球 macOS 终端环境（原规范未披露单一事件发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **受滥用系统机制与策略对象**：macOS Gatekeeper 与文件隔离机制（File Quarantine）、`com.apple.quarantine` 扩展属性、Launch Services、云端公证核验接口（`api.apple-cloudkit.com`）、`Info.plist` 中的 `LSFileQuarantineEnabled` 配置键以及 `QuarantineEvents` 数据库
  * **关联恶意软件与攻击活动**：CoinTicker（EggShell）、Cuckoo Stealer、MacMa、OSX/Shlayer、OSX_OCEANLOTUS.D、XCSSET（原始规范未披露具体包名、签名证书或 SHA-256/MD5 哈希，亦无关联本地样本）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借助免隔离分发通道或携带隔离标识落地

* **行为序列与强迫交互**：
  1. 攻击者通过外部存储介质、局域网共享、水坑挂马或默认不写入隔离属性的命令行下载方式投递载荷（如 CoinTicker）；若通过浏览器等常规通道下载，系统会为文件附加 `com.apple.quarantine` 标记并在首次启动时由 Launch Services 挂起进程等待核验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：剥离隔离标记、包内投递或诱导策略覆写

* **行为序列与强迫交互**：
  1. 对附带隔离标记的载荷，攻击者可在本地移除扩展属性以跳过首次启动校验（如 Cuckoo Stealer、MacMa、OSX_OCEANLOTUS.D），或在具备高权限后关闭系统对目标文件的 Gatekeeper 保护（如 OSX/Shlayer）；部分变体亦曾利用早期系统仅校验首次运行应用的窗口向已打开应用包内部投递组件（macOS 13 之前的 XCSSET）、利用镜像内符号链接（macOS 11.3 前已修复），或诱导用户手动覆盖安全警告修改本地策略。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跳过代码签名与云端公证核验直接执行

* **行为序列与强迫交互**：
  1. 隔离检查失效、策略被覆盖或通过被滥用的有效公证状态后，Gatekeeper 无法拦截未受信任载荷，面向 `api.apple-cloudkit.com` 的公证票据与吊销核验流程被绕过，恶意程序得以直接运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：执行预防收敛与隔离审计防御

* **行为序列与强迫交互**：
  1. 防御侧可通过启用严格的系统执行预防策略限制非官方商店应用运行，并在端点检测中关联隔离扩展属性异常移除、`LSFileQuarantineEnabled` 键值变更、未签名/未公证进程启动，以及统一日志与 `QuarantineEvents` 数据库中的信任校验异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Subvert Trust Controls: Gatekeeper Bypass, Sub-technique T1553.001 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1553/001)
