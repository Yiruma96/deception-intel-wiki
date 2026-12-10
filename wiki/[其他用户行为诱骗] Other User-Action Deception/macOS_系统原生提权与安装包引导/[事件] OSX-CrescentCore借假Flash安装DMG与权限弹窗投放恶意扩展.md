# [事件] OSX-CrescentCore借假Flash安装DMG与权限弹窗投放恶意扩展

* **攻击类型**：高危权限诱导 · 假冒 Adobe Flash Player 更新诱骗与管理员提权弹窗诱导
* **活跃时间与地区**：2019 年 6 月（Intego 首次发现）至 2019 年 12 月（VMware Carbon Black TAU 通报） · 全球范围针对 macOS 终端用户 · 原文未披露具体感染规模与涉案金额
* **涉事软件与样本**：
  * **恶意家族**：`OSX/CrescentCore`（开发者版权标识 `"Lights"` / `"com.lights.oblivion"`，疑似开发者用户名 `Mehdi` / `mehdira`）
  * **伪装载体与投放组件**：`Player.dmg`（多副本时为 `Player #.dmg` 或 `Player (#).dmg`）、带有 Flash Player 图标的假冒 `Player` 应用、`Updater.app`；二阶段投放流氓清理软件 `"Advanced Mac Cleaner"`（`OSX/AMC`）或恶意 Safari 浏览器扩展 `com.player.lights.extensions.appex`
  * **签名与 TeamID**：`Sanela Lovic (5UA7HW48Y7)`、`Sanela Lovic (D4AYX8GHJS)`
  * **持久化路径与文件**：`/Library/com.apple.spotlight.Core`、`/Library/Application Support/com.apple.spotlight.Core`、`/Library/LaunchDaemons/com.google.keystone.plist`、`$HOME/Library/LaunchAgents/com.google.keystone.plist`
  * **SHA-256 哈希（DMG 样本）**：
    * `638004ee6a45903dcbf03d03e31d2e83c6270377973a64188f0b89d4062f321e`
    * `45eab9f25158b677877a447b052f024c44c80744bcfae59deb660c47a9cbf1ac`
    * `b111891b698dfdafb6952b0cf89aaebde51c5c1758df316e6b843624ed2db205`
    * `8938e48a0b0f8765a017d2e25ed5a68bd7954d220e460c5aa4b1c59763ec5a8d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版内容站与搜索引擎高排名劫持引流

* **行为序列与强迫交互**：
  1. 受害者在声称免费提供正版新漫画数字副本的盗版资源站点击下载链接，或点击 Google 搜索结果中排名靠前的非赞助异常链接。
  2. 异常跳转页内嵌经过字符替换混淆的 JavaScript 重定向脚本，先屏蔽源码直观审查，随后将受害者浏览器连续跳转至多个动态托管域名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段页面具体引流文案（仅描述盗版漫画站点提供免费数字漫画下载链接并触发重定向）。

#### 阶段 2：假冒 Adobe Flash Player 紧急更新页诱导下载 DMG

* **行为序列与强迫交互**：
  1. 浏览器最终停留在伪装成 Adobe Flash Player 分发站的页面，页面弹出显眼的假更新警告诱导下载安装。
  2. 用户点击下载后，浏览器在下载目录落地由有效 Apple Developer ID（`Sanela Lovic`）签名的磁盘镜像 `Player.dmg`。
  3. 受害者双击挂载 `Player.dmg`，看到伪装为标准 Flash Player 图标的恶意 `Player` 应用图标。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意分发页弹出闪烁警告，声称用户的 Adobe Flash Player 需要更新，诱导下载运行伪装成 Flash 安装器的 `Player.dmg`。

#### 阶段 3：环境反分析检测与管理员密码弹窗诱骗授权

* **行为序列与强迫交互**：
  1. 用户双击启动伪装的 `Player` 应用后，木马首先读取包内 `antiviruses.json` 与 `virtualmachines.json` 配置文件，核查当前系统是否运行于虚拟机或安装了主流 Mac 杀毒软件；若命中任一条件则立即静默退出以规避沙箱分析。
  2. 确认处于真实无防护宿主环境后，木马调用 macOS 系统工具 `osascript` 的提权参数触发系统级管理员认证弹窗，诱导用户输入账户密码授予 root 权限。
* **真实诱骗原话 / 界面文案**：原文未披露提权弹窗内的定制提示文案（由 `osascript` 调用 `"with administrator privileges"` 触发系统原生管理员认证框）。

#### 阶段 4：系统级驻留与恶意 Safari 扩展/恐吓软件投放

* **行为序列与强迫交互**：
  1. 获取授权后，载荷将 `Updater.app` 移动至 `/Library/Application Support/com.apple.spotlight.Core` 与 `$HOME/Library/com.apple.spotlight.Core`，并在 `/Library/LaunchDaemons` 及 `~/Library/LaunchAgents` 写入伪装成 Google 更新服务的 `com.google.keystone.plist`（借助 `launchctl` 加载实现开机自启）。
  2. 依据变体分支，后台进一步静默安装恶意 Safari 浏览器扩展 `com.player.lights.extensions.appex`，或投放流氓清理恐吓软件 `"Advanced Mac Cleaner"`（`OSX/AMC`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反虚拟机与反杀软配置清单（VMware TAU / Intego）**：
  * 应用资源目录内嵌 `antiviruses.json` 与 `virtualmachines.json` 两份 JSON 配置文件，运行时遍历检查常见安全软件与虚拟化环境特征，发现即中止执行。
* **多重混淆跳转与原生提权机制**：
  * 网页引流阶段使用多层替换混淆的 JavaScript 加载远端重定向脚本，逃避静态关键词扫描与人工查看源码审计。
  * 端内通过 `osascript` 结合 `with administrator privileges` 请求提权，配合伪装苹果 Spotlight 与 Google Keystone 命名的路径（`com.apple.spotlight.Core`、`com.google.keystone.plist`）在系统级 `LaunchDaemons` 与用户级 `LaunchAgents` 双重驻留。
* **签名滥用标识**：
  * 应用二进制版权字段标注 `"Copyright © 2019 Lights"` 与 `"Copyright © 2019 com.lights.oblivion"`，并通过多个 `Sanela Lovic` 名下的 Apple Developer ID 签名以直接绕过未签名拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OSX/CrescentCore: Mac malware designed to evade antivirus - Intego](https://www.intego.com/mac-security-blog/osx-crescentcore-mac-malware-designed-to-evade-antivirus)
  * [TAU Threat Intelligence Notification: CrescentCore (macOS) - VMware Carbon Black](https://blogs.vmware.com/security/2019/12/threat-analysis-unit-tau-threat-intelligence-notification-crescentcore-macos.html)
