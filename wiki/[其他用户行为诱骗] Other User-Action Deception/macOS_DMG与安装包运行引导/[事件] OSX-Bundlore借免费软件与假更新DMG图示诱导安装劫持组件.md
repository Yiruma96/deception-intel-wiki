# [事件] OSX-Bundlore借免费软件与假更新DMG图示诱导安装劫持组件

* **攻击类型**：高危权限诱导 · 假冒免费软件/浏览器插件更新诱骗与资源派生分支（Resource Fork）隐蔽载荷投放
* **活跃时间与地区**：2020 年 8 月（Notarized Shlayer/Bundlore 变体披露）至 2020 年 11 月（Named Resource Fork 变体披露） · 全球范围针对 macOS 终端用户 · 原文未披露具体感染规模与涉案金额
* **涉事软件与样本**：
  * **恶意家族**：`OSX/Bundlore`（广告软件与持久化浏览器劫持组件，部分变体由 `OSX.Shlayer` 投放）
  * **伪装载体与诱饵站点**：免费版 `Office 365 ProPlus`（分发站 `mysoftwarefree`）、仿冒 Homebrew 的 typosquatting 域名 `homebrew.sh`（跳转假冒 `Adobe Flash Player` 更新）、`AdobeFlashPlayer.dmg`、`AdobeFlashPlayerInstaller.dmg`、`MediaPlayer.dmg`、`Player.pkg`、`dmg`（内含 `Install.command` 与 `Installer.app`）
  * **签名与 TeamID（已公证变体）**：`Developer ID Application: Morgan Sipe (4X5KZ42L4B)`、`Developer ID Installer: Darien Watkins (NC43XU5Z95)`（2020-08-28 被 Apple 吊销）、`Developer ID Application: Aimee Shorter (73KF97486K)`（Identifier：`com.Ethernet.bundle.installer`，时间戳 `Aug 28, 2020 at 1:04:04 PM`）
  * **关联文件与哈希**：
    * Named Resource Fork DMG：SHA-1 `06842f098ba7e695a21b6a1a9bd6aee6daeb8746` / SHA-256 `5673ace10a07905503486f5f4eeb8d45a4d56a2168b0274084750f68eb7a1362`
    * 释放 Mach-O 二进制：SHA-1 `e978fbcb9002b7dace469f00da485a8885946371` / SHA-256 `43b9157a4ad42da1692cfb5b571598fcde775c7d1f9c7d56e6d6c13da5b35537`
    * 已公证 Shlayer/Bundlore 载体 SHA-1：`43a44d4f58774157857d04d67a9fef7045dacb2f`（`AdobeFlashPlayer.dmg`）、`d28d75c9f61d20aa990e80e88ed8f3deb37b7f7f`（`AdobeFlashPlayerInstaller.dmg`）、`52873957878e37d412cd5dabddfb770bcbdf5783`（`MediaPlayer.dmg`）、`b801963a180d253741be08dfbb7a5ed27964ac14`（`Player.pkg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：免费破解软件与域名仿冒引流

* **行为序列与强迫交互**：
  1. **破解软件引流路径（SentinelLabs 2020-11 案例）**：用户在提供“免费版”热门商业软件的站点 `mysoftwarefree` 搜索免费 Office 365 时，被引导按页面步骤操作：先卸载设备上已有的 Office，从微软官方下载正版免费试用版，再点击恶意站点按钮下载所谓的“必需文件”以解锁无限制完整版。
  2. **域名仿冒跳转路径（Objective-See 2020-08 案例）**：开发者误访问与合法 Homebrew 域名 `brew.sh` 高度相似的仿冒域名 `homebrew.sh`，经过多跳重定向后进入强迫提示更新 `"Adobe Flash Player"` 的落地页。
* **真实诱骗原话 / 界面文案**：

> **【下载页诱导文案（Verbatim 片段与转述）】**
> * 下载按钮与解锁承诺原词：`"required files"`（“必需文件”）、`"a full version of Office 365 ProPlus, without any limitations"`（“无任何限制的完整版 Office 365 ProPlus”）。
>
> **【原文转述话术】**
> * 站点指示受害者卸载当前已安装的 Office，先从微软官方获取免费试用版，再点击页面按钮下载所需激活文件以获取完整版 Office 365 ProPlus；仿冒 `homebrew.sh` 链路则经重定向后在页面积极推荐用户安装 `"Adobe Flash Player"` 更新。

#### 阶段 2：诱导下载并挂载伪装 DMG / PKG 安装器

* **行为序列与强迫交互**：
  1. 受害者触发下载后，本地落地名为 `dmg` 的磁盘镜像（或 `AdobeFlashPlayer.dmg` / `AdobeFlashPlayerInstaller.dmg` / `MediaPlayer.dmg` / `Player.pkg`）。
  2. 双击挂载磁盘镜像后，界面中并未出现承诺的 MS Office 套件，而是典型的 Bundlore/Shlayer 投递器结构：包含一个仅 203 字节的 `Install.command` 脚本或伪装为 `Installer.app` 的应用包，并配以图形化操作指引背景图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体文字内容（报告指出 DMG 挂载窗口内嵌图形化操作指引）。

#### 阶段 3：图形指引诱骗绕过 Gatekeeper 或滥用 Apple 公证信任

* **行为序列与强迫交互**：
  1. **未签名分支（手工绕过引导）**：针对未签名、未公证的 `Install.command` 样本，DMG 窗口内置图形化步骤指示用户手动绕过 macOS 内建的 Gatekeeper 与公证（Notarization）安全拦截，进而授予终端脚本执行权限。
  2. **已公证分支（信任链绕过）**：针对 2020 年 8 月捕获的变体，攻击者事先将载荷提交苹果公证并获得 `Notarized Developer ID` 背书，使其在 macOS Catalina 与 Big Sur 上无需手工绕过即可通过系统检查并弹出常规安装/运行确认框；即便首批证书于 8 月 28 日被吊销，攻击者当天即切换新公证证书（`Aimee Shorter / 73KF97486K`）继续投放。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 未签名 DMG 内部通过图形化操作指引教导用户手动绕过 macOS Gatekeeper 与公证检查机制；已公证变体则直接借助系统颁发的已公证开发者身份提示诱导用户信任并放行运行。

#### 阶段 4：隐蔽解包、动态投放与持久化广告劫持

* **行为序列与强迫交互**：
  1. **Resource Fork 提取（Named Fork 变体）**：用户运行 203 字节的 `Install.command` 后，脚本从自身扩展属性 `com.apple.ResourceFork` 偏移量 9092 处读取约 141,744 字节的加密压缩数据，调用 `funzip` 以预设口令解密后在 Darwin 用户 `TMPDIR` 下释放带随机后缀的 `"Installer"` 前缀 Mach-O 可执行文件（SHA-256 `43b9157a4ad42da1692cfb5b571598fcde775c7d1f9c7d56e6d6c13da5b35537`）。
  2. **隐写图像提取（已公证变体）**：`Installer.app` 在后台调用 `bash` 从应用资源图像 `Contents/Resources/main.png` 指定字节偏移提取加密载荷，经 Base64 与 AES-256-CBC 解密至临时可执行文件并传入参数执行，随后删除临时文件完成持久化 Bundlore 广告劫持组件落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Named Resource Fork 载荷隐藏（SentinelLabs）**：
  * 磁盘镜像中的 `Install.command` 表面仅 203 字节，文件权限位末尾带有 `@` 标记表明存在扩展属性；通过 `ls -l@` 或 `xattr -l` 可见其 `com.apple.ResourceFork` 属性隐藏了约 141,744 字节载荷（起始伪装为图标文件，实际自偏移 9092 起存储受密码 `"oZwb"` 保护的 ZIP 压缩 Mach-O 二进制），以此规避传统静态文件扫描器对超长 Base64 加密文本块的检测。
* **图像隐写解密与多证书敏捷轮换（Objective-See）**：
  * 传统及公证版 Shlayer/Bundlore 载体采用 `tail` 截取资源文件（如 `main.png` 偏移 1381 起或早期 `Resources/enc`）并结合 `openssl` AES-256-CBC 在 `/tmp/` 动态解密执行后即刻清理落地文件。
  * 签名与公证状态可由系统工具验证：

```text
$ spctl -a -vvv -t install /Volumes/Install/Installer.app
/Volumes/Install/Installer.app: accepted
source=Notarized Developer ID
origin=Developer ID Application: Morgan Sipe (4X5KZ42L4B)

$ codesign -dvvv /Volumes/Installer/Installer.app
Executable=/Volumes/Installer/Installer.app/Contents/MacOS/Ethernet
Identifier=com.Ethernet.bundle.installer
Format=app bundle with Mach-O thin (x86_64)
Authority=Developer ID Application: Aimee Shorter (73KF97486K)
Timestamp=Aug 28, 2020 at 1:04:04 PM
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Resourceful macOS Malware Hides in Named Fork - SentinelLabs](https://www.sentinelone.com/labs/resourceful-macos-malware-hides-in-named-fork)
  * [Apple Approved Malware - Objective-See](https://objective-see.org/blog/blog_0x4E.html)
