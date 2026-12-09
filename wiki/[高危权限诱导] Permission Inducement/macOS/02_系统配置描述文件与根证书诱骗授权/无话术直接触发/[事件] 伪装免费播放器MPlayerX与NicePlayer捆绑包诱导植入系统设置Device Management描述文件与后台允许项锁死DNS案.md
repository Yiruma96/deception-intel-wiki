# [事件] 伪装免费播放器MPlayerX与NicePlayer捆绑包诱导植入系统设置Device Management描述文件与后台允许项锁死DNS案

* **攻击类型**：高危权限诱导（macOS 捆绑安装包诱导批准系统配置描述文件、后台常驻项与 LaunchAgent 持久化） / 浏览器与 DNS 系统级劫持
* **活跃时间与地区**：2025 – 2026 年（MacCove 与 PCrisk 报告更新于 2026 年 8 – 10 月；同期 Moonlock 统计显示 2026 上半年 AMOS 系窃密器占 macOS 窃密检出量逾九成） · 全球个人 macOS 用户
* **涉事软件与样本**：
  * 常见伪装与捆绑载体：`MPlayerX`、`NicePlayer`（免费媒体播放器）、`MyShopcoupon`、`Advanced Mac Cleaner`、`Mac Cleanup Pro`、假冒 `FlashPlayer.dmg` 更新包及搜索广告伪造下载包
  * 关联后门与窃密样本：`macOS.Gaslight Backdoor`（Rust 编写的 macOS 后门兼窃密木马，VirusTotal 检出 32/63，样本名 `endpoint-macos-aarch64-5555494492fc075f441637fb9d894913dde3a2ea`，自签名 ARM64 Mach-O，2.24 MB，SHA-256：`6328567511d88fdc2ae0939c5ef17b7a63d2a833881900de018a4f12f4982525`）；同期活跃同类家族包括 `AMOS`、`Odyssey`、`Banshee`、`Cthulhu`、`RustDoor`
  * 核心持久化与权限位：`System Settings → General → Device Management`（旧版 `Profiles`）配置描述文件、`Login Items & Extensions` 中的 `Allow in the Background` 后台运行项、`LaunchAgents` / `LaunchDaemons` 仿冒苹果命名的 `.plist` 文件（如 `com.apple.AdobeFlash.plist`、`com.system.helper.plist`、`com.apple.system.services.activity`）及 `/etc/hosts`、DNS 配置

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：免费媒体播放器捆绑与假更新弹窗引流

* **行为序列与强迫交互**：
  1. 攻击者通过搜索引擎广告、免费软件下载站、盗版破解包或恶意网页弹窗，向 Mac 用户投放捆绑广告软件或后门的免费媒体播放器（`MPlayerX`、`NicePlayer`）与伪造的浏览器/Flash 更新包（`FlashPlayer.dmg` 变体）。
  2. 随着 macOS Sequoia 取消右键快捷方式直接打开未认证应用，攻击者转向引导用户进入 `System Settings → Privacy & Security` 手动批准放行，或诱导输入管理员密码运行捆绑安装器。
* **真实诱骗原话 / 界面文案**：

> **【网页假更新弹窗原话】**
> * `"Your Flash Player is out of date"`（您的 Flash Player 已过期）
> * `"Update your browser to view this content."`（请更新您的浏览器以查看此内容。）
> * `"Update Safari"`（更新 Safari）

#### 阶段 2：诱导放行系统级配置描述文件与后台允许项

* **行为序列与强迫交互**：
  1. **系统设置描述文件植入**：恶意安装器滥用面向企业 IT 管理的配置描述文件（Configuration Profile）机制，诱导或静默在 `System Settings → General → Device Management`（旧版 `Profiles`）下植入未授权描述文件，在操作系统策略层锁死浏览器主页、默认搜索引擎与全局 DNS 服务器。
  2. **后台允许项与登录项潜伏**：在 `System Settings → General → Login Items & Extensions` 的 `Allow in the Background` 列表中注册隐晦名称组件；系统弹出的 `Background Items Added` 通知易被用户惯性忽略。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装向导具体诱导话术（PCrisk 指出系统侧将触发 `Background Items Added` 后台项新增提示）。

#### 阶段 3：伪苹果命名 LaunchAgent 驻留与多点防卸载回环

* **行为序列与强迫交互**：
  1. **仿官方命名持久化**：恶意程序在 `~/Library/LaunchAgents/`、`/Library/LaunchAgents/` 或 `/Library/LaunchDaemons/` 写入伪装苹果或系统组件的 `.plist` 文件（例如 `com.apple.AdobeFlash.plist`、`com.system.helper.plist`，`macOS.Gaslight` 则使用 `com.apple.system.services.activity`），确保每次开机或登录自动唤醒。
  2. **手工清除对抗**：即便用户将 `Applications` 文件夹中的 `MPlayerX`、`NicePlayer` 等表面应用拖入废纸篓并重置浏览器，残留的 `Device Management` 配置描述文件仍会在系统层立即重施主页、搜索与 DNS 劫持策略；关联的 `LaunchAgent` 或后台组件亦会重新拉起被删文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段话术。

#### 阶段 4：DNS / 搜索透明劫持与深层凭据窃取收割

* **行为序列与强迫交互**：
  1. **广告劫持与域名重定向**：受控浏览器搜索被导向仿冒域并经广告中继网导流；恶意修改的 DNS 或 `/etc/hosts` 可进一步将银行、Apple 或安全站点流量重定向至攻击者服务器。
  2. **深度后门控制与窃密（macOS.Gaslight 实例）**：同报告剖析的 `macOS.Gaslight` 在获得持久化驻留后，通过加密 Telegram Bot API 通道轮询指令并阻止系统休眠，支持远程命令执行与文件窃取，同时搜刮 Chrome、Brave、Firefox、Safari 保存密码、macOS Keychain 数据库、终端历史及软硬件配置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段话术。

![阶段 4 实景（报告原图）：PCrisk 报告中 macOS.Gaslight 样本（SHA-256 前缀 63285675）在 VirusTotal 的多引擎检出与自签名 ARM64 Mach-O 属性截图](../../../../assets/report_screenshots/p1_perm/www-pcrisk-com-3a62cec996_8d77bf6e.png)

---

### 真实样本静态逆向与代码对抗特征

* **操作系统级策略锁死**：区别于常规浏览器插件篡改，广告与劫持包通过滥用 macOS 企业配置描述文件（`Device Management` / `Profiles`）及 `launchd` 守护项实现跨重启与跨浏览器重置的策略强覆盖，并借助 `com.apple.*` / `com.system.*` 命名及 `/private/tmp/`、`~/Library/Application Support/` 随机路径隐藏真实归属。
* **后门通信隐藏与反分析对抗（macOS.Gaslight）**：采用 Rust 编译的 ARM64 Mach-O 载荷，在运行时动态解析系统函数规避静态特征识别，C2 经 Telegram Bot API 配合 AES-GCM 加密与证书锁定通信并遵循系统代理设置；样本内另嵌约 3.5 KB 共 38 条伪造系统错误文本，试图干扰 AI 辅助恶意软件分析工具中断解析。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What Mac Malware Looks Like in 2026: Unauthorized System Settings Device Management Profiles - MacCove](https://maccove.com/MacCoveSpaceApp/blog/does-mac-need-antivirus)
  * [macOS Persistence Mechanics: MPlayerX/NicePlayer Configuration Profile DNS Locking & Allow in the Background Abuse - PCrisk](https://www.pcrisk.com/removal-guides/35678-macos-gaslight-backdoor-mac)
