# [APT] APT38借已获全盘访问的Finder重命名TCC目录篡改TCC.db及企业MDMOverrides.plist隐藏隐私授权盲区剖析案

* **攻击类型**：macOS 权限提升与透明同意及控制（TCC）机制滥用（MITRE ATT&CK `T1548.006`）——借系统内置高权限原生应用继承完全磁盘访问（FDA）、目录重命名迁移并编辑 `TCC.db`、以及利用 `MDMOverrides.plist` 造成系统设置隐私列表可见性盲区
* **活跃时间与地区**：MITRE ATT&CK `T1548.006` 条目创建于 2024 年 3 月 21 日（最后更新 2026 年 5 月 12 日）；Huntress 与 Patrick Wardle 的 Tradecraft Tuesday 专题分析发布于 2025 年 4 月 22 日（同步覆盖 2022 年引入的 BTM 后台任务管理及 macOS 15.4 新增 TCC 端点安全事件） · 全球企业与个人 macOS 终端环境（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **威胁组织与关联恶意家族**：`APT38`（MITRE ATT&CK 编号 `G0082`）、`XCSSET`（`S0658`，曾利用漏洞 `CVE-2021-30713` 绕过 TCC 及循环重置 TCC 数据库）、`Adload`（借助 cron 作业绕过 BTM 持久化监测）、`Shlayer`（曾利用 Gatekeeper “Open Anyway” 弱点）、`Poseidon`（滥用 AppleScript 仿冒苹果原生弹窗窃取凭据）、`LightSpy`、`LockBit` macOS 变体
  * **核心受滥用系统进程、数据库与策略文件**：
    * 系统原生应用与守护进程：`Finder`（默认具备完全磁盘访问 FDA 权限的 macOS 原生应用）、`tccd`（TCC 守护进程）、`SystemUIServer`
    * TCC 数据库与 MDM 覆写文件：`/Library/Application Support/com.apple.TCC/TCC.db` 及用户级 `~/Library/Application Support/com.apple.TCC/TCC.db`、`MDMOverrides.plist`（二进制属性列表）
    * 涉及的系统工具、环境变量与监控机制：`AppleScript`、`SQLite3`、`Launchctl`、系统完整性保护（SIP）、`tccutil reset`、Background Task Management（BTM，2022 年引入）、Gatekeeper、Endpoint Security 事件 `ES_EVENT_TYPE_NOTIFY_TCC_MODIFY`（macOS 15.4 引入）
  * **涉权高危隐私能力**：完全磁盘访问（Full Disk Access, FDA）、屏幕共享/录制（Screen Sharing）、摄像头（Camera）、麦克风（Microphone）、自动化（Automation）以及桌面（Desktop）、下载（Downloads）、文稿（Documents）等受保护目录访问权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：权限与弹窗疲劳诱导（TCC 弹窗轰炸与 Gatekeeper / AppleScript 社工铺垫）

* **行为序列与强迫交互**：
  1. 在 macOS 生态中，当应用首次请求访问受 TCC 保护的数据或硬件服务（屏幕共享、摄像头、麦克风、完全磁盘访问等）时，守护进程 `tccd` 会核查数据库与 MDM 覆写配置，若无既有记录则弹出系统级权限授权提示。
  2. Huntress 与 Patrick Wardle 指出，即便经过 Apple Developer ID 签名并完成公证（notarized）的合法工具亦常触发大量权限提示，导致终端用户长期处于安全弹窗疲劳（alert inundation）之中；恶意软件作者利用这一交互痛点，通过连续抛出密集 TCC 提示（bombarding users with TCC prompts）或伪装为合法软件来诱导用户顺手点击放行授权。
  3. 此外，部分窃密木马（如 `Poseidon`）在端侧滥用 `AppleScript` 框架模拟极具迷惑性的仿冒苹果原生弹窗（mimic native Apple prompts）直接诱骗用户提交凭据；而以 `Shlayer` 广告软件投放器为代表的恶意程序此前常利用 Gatekeeper 允许用户右键打开或在“系统设置 → 隐私与安全性”中点击 `Open Anyway` 的机制，诱导用户手动绕过未签名软件拦截。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意软件作者通过伪装成合法软件并向用户轰炸式弹出大量 TCC 权限请求提示，利用终端用户对频繁安全告警的麻木心理诱导其点击同意授权。
> * 以 `Poseidon` 为代表的窃密木马滥用 macOS `AppleScript` 框架构造仿冒苹果原生对话框的界面提示，诱导终端用户输入系统凭据。

#### 阶段 2：借系统受信任组件实施无弹窗越权（`APT38` 驱使 `Finder` 迁移并篡改 `TCC.db`）

* **行为序列与强迫交互**：
  1. **继承高权限父进程特权**：由于原生应用 `Finder` 默认持有完全磁盘访问（FDA）权限，攻击者通过进程注入或借 `Finder` 执行恶意 `AppleScript`，使其后续文件访问操作直接继承对全盘受保护数据的读取权限，全程不触发任何用户可见的 TCC 授权弹窗。
  2. **`APT38`（`G0082`）目录重命名与数据库篡改链**：MITRE ATT&CK `T1548.006` 记录显示，`APT38` 直接利用拥有 FDA 权限的 `Finder` 将受保护的 `com.apple.TCC` 目录重命名，随后借助另一进程把核心数据库文件 `TCC.db` 移动至可编辑的新路径。
  3. 攻击者在迁移后的位置调用 `SQLite3` 直接编辑修改 `TCC.db`（写入代码签名授权、隐私服务放行条目等），再使其生效。通过直接改写底层数据库记录，恶意二进制无需再经过用户确认弹窗即可获得高危权限。
  4. **关联免弹窗/重置绕过变体**：在系统完整性保护（SIP）被关闭的环境中，TCC 保护同步失效，攻击者还可通过 `Launchctl` 与环境变量加载受自身控制的恶意 `TCC.db`；而 `XCSSET`（`S0658`）在尝试枚举 Desktop、Downloads、Documents 遭拒后会进入循环，反复重置 TCC 数据库并重试访问，且历史上曾利用 `CVE-2021-30713` 漏洞直接绕过 TCC。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：企业 MDM 下发配置与系统设置界面的可见性盲区（`MDMOverrides.plist` vs `TCC.db`）

* **行为序列与强迫交互**：
  1. 在企业托管场景下，移动设备管理（MDM）平台可预先向终端下发 TCC 隐私授权策略，使对应程序在访问敏感资源时免除对终端用户的弹窗询问。
  2. 然而 Huntress 研究指出，通过 MDM 下发的隐私授权并不会写入常规的 `TCC.db`，而是独立存储在二进制属性列表文件 `MDMOverrides.plist` 中，且**不会在 macOS“系统设置（System Settings）”的隐私面板中显示**。
  3. 这造成了严重的人机界面认知割裂与排查盲区：MDM 侧或底层 `tccd` 实际已赋予应用高危访问权限，但终端用户或管理员在本地“系统设置”隐私授权界面中完全看不到对应授权状态；与此同时，恶意软件在持久化环节也不断规避 2022 年引入的 Background Task Management（BTM）界面告警（如 `Adload` 利用 cron 作业加载、或替换 Dock 图标触发执行、或完全放弃持久化以减少 BTM 告警暴露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（Huntress 附图展示了 macOS 系统设置“Privacy & Security”界面中 Gatekeeper 拦截未验证应用并提供 `Open Anyway` 按钮的典型原生交互布局，Apple 后续已将未签名软件的交互收紧为仅提供 `Done` 与 `Move to Trash` 两个选项）。

![阶段 3 实景（报告原图）：Huntress 专题图展示的 macOS Privacy & Security 面板中 Gatekeeper 拦截告警及 Open Anyway 交互界面](../../assets/report_screenshots/p1_perm/www-huntress-com-a72f947f87_ee837e99.png)

#### 阶段 4：隐蔽持权窃密与端点安全防御滞后窗口

* **行为序列与强迫交互**：
  1. 借助篡改后的 `TCC.db`、注入了受信任 `Finder`/`SystemUIServer` 的执行上下文或隐匿于 `MDMOverrides.plist` 的豁免条目，恶意载荷得以在无感知状态下访问全盘文件、屏幕画面、摄像头、麦克风或关键用户目录并长期驻留。
  2. 在检测侧，Apple 自 macOS 15.4 起才将 TCC 变更事件（`ES_EVENT_TYPE_NOTIFY_TCC_MODIFY`）接入 Endpoint Security（ES）框架；但该事件目前仅属于事后通知型（reactive notification），即只有在 TCC 权限已经被修改或授予之后才会触发告警，尚不支持在授权发生前进行事前拦截（authorization event）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MITRE ATT&CK T1548.006: Abuse Elevation Control Mechanism - TCC Manipulation (APT38 Finder TCC.db & MDMOverrides.plist)](https://attack.mitre.org/techniques/T1548/006)
  * [Say Hello to Mac Malware: MDMOverrides.plist vs System Settings TCC Discrepancies - Huntress](https://www.huntress.com/blog/say-hello-to-mac-malware-a-tradecraft-tuesday-recap)
