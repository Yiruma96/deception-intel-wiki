# [sample] FlexibleFerret 与 BeaverTail 朝鲜 Contagious Interview 双端假面试投递实样（f101fda6 / MediaPatcher.app）

* **攻击类型**：APT 定向社会工程投递 · 假视频面试故障诱导下载跨平台恶意补丁（本地实样为 Windows 批处理静默拉取便携版 Node.js 加载器；同行动 macOS 变体含原生 Swift 假系统密码框与假 Gatekeeper 损坏弹窗）
* **活跃时间与地区**：2025-01 至 2026-07（Objective-See / SentinelOne 披露 macOS 变体，2026-07-10 MalwareBazaar 捕获 Windows 加载器实样） · 朝鲜 Lazarus / Famous Chollima（`Contagious Interview` 行动，全球 Web3 与软件开发者定向投递） · 原文未披露总计发案数与涉案金额
* **涉事软件与样本**：
  * **本地落盘实样（Windows 端 `windows.body` 加载器）**：SHA-256 `f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276`（`4,037` 字节，归档后缀为 `.js` 实为 `@echo off` 批处理脚本；MalwareBazaar 标签 `BeaverTail, ContagiousInterview, FamousChollima`）；涉及官方运行时源 `hxxps://nodejs[.]org/dist/index[.]json`、远程载荷端点 `hxxp://cleverstack-ext30341[.]vercel[.]app/api/package` 与 `/api/g?st=WmFYWE5aNFBFbUNoaHFldkE5OXFzdz09...`、落地路径 `%APPDATA%\VSCODE\` / `VSCODE\loader.js`
  * **同行动 macOS 关联变体（Objective-See / SentinelOne 报告记载）**：
    * `FlexibleFerret/CDrivers.zip`（`83,187,816` 字节，内嵌 Go 1.x 编译工具链 `bin/go` 与 `MediaPatcher.app`、`bundle_id: Chrome.MediaPatcher`，核心二进制 `MediaPatcher` `268,928` 字节为 ad-hoc 自签 Swift 原生 GUI，持久化 `LaunchAgents/com.driver9990as7tpatch.plist`）
    * `versus.pkg`（SHA-1 `388ac48764927fa353328104d5a32ad825af51ce`，含 `InstallerAlert.app`、`versus.app`、`zoom` 与 `postinstall.sh`，盗用 Apple Team ID `58CD8AD5Z4` / Dev ID `VFYPGAKSLY`〔后被吊销〕，Bundle ID `Mac-Installer.InstallerAlert`，C2 `zoom.callservice[.]us`，持久化 `LaunchAgents/com.zoom.plist` 指向 `/private/var/tmp/logd`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FlexibleFerret_BeaverTail_(DPRK_f101fda6093f_f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FlexibleFerret_BeaverTail_(DPRK_f101fda6093f1275.js`（关联档案库：[f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.js](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f101fda6093f1275/f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.js)）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假猎头邀约与在线视频面试故障诱装补丁

* **行为序列与强迫交互**：
  1. 朝鲜操作员在 LinkedIn 冒充 Web3 或科技公司招聘官邀约线上视频面试（或向开发者 GitHub 仓库提交虚假 Issue 推荐 `ffmpeg.sh` 修复脚本）。
  2. 受害者打开面试会议网页后，页面刻意制造「摄像头驱动或视频编解码故障」报错，提示必须立即下载并运行所谓修复组件（如 macOS 端 `VCam` / `CameraAccess` / `MediaPatcher.app` / `versus.pkg` 或 Windows 端 `windows.body` 投递脚本）。
* **真实诱骗原话 / 界面文案**：
> **【原文转述话术（面试网页报错诱导）】**
> * 虚假面试网页提示存在摄像头驱动或视频编解码异常，要求目标用户下载并安装指定视频修复补丁以继续完成面试。

#### 阶段 2：macOS 关联变体的原生假系统密码框与假损坏弹窗掩护（报告披露变体）

* **行为序列与强迫交互**：
  1. 在 `MediaPatcher.app` 变体（Objective-See `M1A-05` 报告记录）中，程序冷启动后不依赖 `osascript`，直接调用原生 Swift `NSAlert` 与 `NSSecureTextField` 弹出假系统认证框，对空输入与错误输入实施循环校验以窃取开机密码，并进一步搜寻钱包助记词（`Mnemonic`）及写入 `LaunchAgents/com.driver9990as7tpatch.plist`。
  2. 在 `versus.pkg` 变体（SentinelOne 报告记录）中，利用安装向导索取管理员密码触发 `postinstall.sh` 运行 `/var/tmp/zoom` 回连 `zoom.callservice[.]us` 并落盘 `LaunchAgents/com.zoom.plist` 后，刻意在前台弹出仿冒 macOS Gatekeeper 的「文件已损坏」错误窗口，使受害者误以为安装包失效而停止排查。
* **真实诱骗原话 / 界面文案**：

> **【`MediaPatcher.app` 原生 Swift 假系统密码框逐字原话（提取自报告分析 Mach-O 字符串段）】**
> * `"Enter your password to allow this."`（输入密码以允许此操作。）
> * `"Incorrect password. Please re-enter your password."`（密码不正确，请重新输入您的密码。）
> * `"Please enter your password. The password field cannot be empty."`（请输入您的密码，密码栏不能为空。）
>
> **【`versus.app` 伪造 Gatekeeper 损坏报错原话（提取自 SentinelOne 报告）】**
> * `"This file is damaged and cannot be opened"`（此文件已损坏，无法打开）

#### 阶段 3：Windows 实样（`f101fda6`）隐蔽自重入与便携 Node.js 载荷投递

* **行为序列与强迫交互**：
  1. 在本地落盘的 Windows 实样（4,037 字节批处理脚本）中，样本不含任何假密码框或系统弹窗；运行后首先通过隐藏窗口方式调用 PowerShell 重启自身，并以 `%~1 neq "_restarted"` 标记避免无限循环。
  2. 脚本查询官方站点 `nodejs[.]org/dist/index[.]json` 获取最新版本号，静默下载官方 `node-v*-x64[.]msi` 并使用管理提取方式解压出便携版 `node.exe`，从而绕过本地未安装 Node.js 环境的限制。
  3. 随后向远端云托管接口 `hxxp://cleverstack-ext30341[.]vercel[.]app/api/package` 与 `/api/g?st=...` 拉取载荷，最终调起 `VSCODE\loader.js`（若执行失败则静默短暂等待后退出）。
* **真实诱骗原话 / 界面文案**：本阶段本地实样全程无用户交互弹窗与界面文案（`has_pwd_input` 为假）。

---

### 真实样本静态逆向与代码对抗特征

* **本地落盘 Windows 批处理实样字节核验（`f101fda6...js`，4,037 字节）**：
  * **文件格式伪装与隐藏窗口自重入**：归档后缀为 `.js`，但魔数头为 `@echo off` 批处理格式；首行通过隐藏窗口参数拉起 PowerShell 重启自身并携带 `_restarted` 参数守卫。
  * **借合法运行时与云托管平台分发**：直接访问 `nodejs[.]org` 解包便携版 `node.exe` 以执行同目录 `VSCODE\loader.js`，并内置基于 Vercel 云平台托管的 `/api/package` 与 `/api/g` 载荷接口。
  * **分析边界说明**：本地实样仅覆盖一级 Windows 批处理投递器，不包含最终 `loader.js` 及远端下发载荷字节，亦不包含任何 macOS Swift、`osascript` 或 `.pkg` 代码；前文所述 `MediaPatcher.app` 原生控件符号（`@_OBJC_CLASS_$_NSAlert`、`@_OBJC_CLASS_$_NSSecureTextField`）及 `versus.pkg` 行为均来源于公开安全报告对同行动 macOS 变体的剖析记录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [http://cleverstack-ext30341.vercel[](http://cleverstack-ext30341.vercel[)（对应实样内置载荷接口 `hxxp://cleverstack-ext30341[.]vercel[.]app/api/package` 与 `/api/g`）
  * 同行动 macOS 关联变体技术披露来源：Objective-See（`M1A-05`）、SentinelOne（`versus.pkg`），关联母页 `wiki/[APT攻击] APT Campaigns/[APT] FlexibleFerret与BeaverTail朝鲜假面试报错诱装macOS视频与更新窃密.md`
* **真实下载样本**：
  * 来源：MalwareBazaar（`2026-07-10` 捕获 `windows.body`） · SHA-256：`f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FlexibleFerret_BeaverTail_(DPRK_f101fda6093f_f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FlexibleFerret_BeaverTail_(DPRK_f101fda6093f1275.js`
  * 本地档案库路径：[f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.js](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f101fda6093f1275/f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.js)（原始加密归档：[f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f101fda6093f12758efae630bc265d6bad71479249685b7503c05e707424a276.zip)，密码 `infected`）
