# [sample] macOS 平台仿冒 `Obsidian v1.7` 假安装包 `osascript` 模态索密与知识库窃密样本分析

* **攻击类型**：密码框诱导 · 仿冒开发与知识库软件 `Obsidian` 搜索广告投毒 + `osascript` 原生风格假密码框窃密
* **活跃时间与地区**：2024-09-09 首次捕获（与 `Obsidian_v.2.10.dmg` `46ed397a` 同日并行投毒） · 瞄准科研、安全与软件研发 macOS 用户群；具体发案数与涉案金额原归档未披露
* **涉事软件与样本**：
  * 恶意家族：`Obsidian-Phishing-DMG`
  * 伪装软件与投递文件名：仿冒 `Obsidian` 桌面端（`Obsidian_v.1.7.malware.dmg`，4.27 MB；对比正版为 Electron 框架且由 `Dynalist Inc.` 官方公证、体积逾 120 MB）
  * 签名标识与授权：DMG 无内嵌证书链（`certs=[]`）；内层 3 个 Mach-O 均使用 Ad-Hoc 签名 `signing_id="setup-55554944205ceac0c2213458a409379d8ea22334"`，权限声明仅 `com.apple.application-identifier`
  * 载荷形态与体积：UDIF/zlib 压缩 DMG（4,270,094 字节 / 4.27 MB；解压后 3,602,432 字节）
  * 核心 SHA-256：`2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4`
  * 归档包 SHA-256：`a757d7a5192f90c316a53c735a459b4565bf64617de74b1b9945ad83ad95a66d`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Obsidian-Phishing-DMG_2d52d65e91ea_2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Obsidian-Phishing-DMG_2d52d65e91ead764.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒知识库神器投毒与拖拽安装引导

* **行为序列与强迫交互**：
  1. 2024-09-09，攻击者借助搜索广告与克隆官网途径定向面向科研人员及研发工程师投放 `Obsidian_v.1.7.malware.dmg`（4.27 MB），体积不足正版（逾 120 MB）的 5%，与同日超前版本号变体 `Obsidian_v.2.10.dmg`（`46ed397a`）共同构成双版本试探投放。
  2. 受害者挂载 DMG 后，窗口通过内置背景图（静态实测 `has_bg_image=true`）引导用户将应用图标拖入 `Applications` 文件夹完成安装。
  3. 因样本缺乏受信任开发者证书与 Apple 公证，执行时诱导用户通过右键「打开 / 仍要打开」绕过 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段克隆下载页或 DMG 背景图内的具体文字。

#### 阶段 2：启动即弹 `osascript` 原生风格模态密码框

* **行为序列与强迫交互**：
  1. 启动安装后的仿冒应用时，程序跳过正常应用界面渲染，由内层 Mach-O 通过 `_system` 与 `_popen` 管道直接调用系统组件 `osascript` 执行 `display dialog` 脚本。
  2. 前台弹出类似系统授权样式的模态密码输入框与「好 / 取消」按钮，骗取用户开机或管理员密码，并通过标准输出管道回读口令。
* **真实诱骗原话 / 界面文案**：

> **【样本静态提取片段（部分截断）】**
> * `"Please enter ..."`（静态字节提取到 `"Please enter\b"` 前缀及 `osascript -e 'di...` 弹窗调用脚本片段，完整句子在提取中截断）

![阶段 2 实景（同序列界面参照）：启动首屏前置弹出的 macOS 系统风格模态密码框，含橙色挂锁图标与提示 "System Preferences wants to make changes. Type your password to allow this."，下方提供密码框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：钥匙串、SSH 密钥、笔记文档与加密钱包窃取

* **行为序列与强迫交互**：
  1. 取得口令与本地运行权限后，恶意载荷立即遍历 `keychain` 钥匙串、系统容器路径 `com.apple.group` 下的 Safari 数据，以及包含研发人员 SSH 密钥、API Token 与 Markdown 知识库在内的本地敏感文件（涵盖 `txt`、`doc`、`docx`、`rtf` 等扩展名）。
  2. 同步检索浏览器与桌面端加密货币钱包扩展数据，覆盖 `MetaMask`、`Exodus`、`iWallet`、`Wasabi`、`TronLink`、`CoinWallet`、`Tonkeeper`、`BlockWallet` 等主流钱包插件标识。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：假「兼容性缺失」报错页掩护退场

* **行为序列与强迫交互**：
  1. 后台数据收集完毕后，同序列样本在前台显示伪造的「版本不兼容 / 缺少组件或扩展」提示界面，误导受害者认为安装包仅因环境兼容问题无法运行，掩盖后台窃密事实。
* **真实诱骗原话 / 界面文案**：原文未提取到本单样本静态报错页文字；同序列退场掩护界面见下方参照截图。

![阶段 4 实景（同序列界面参照）：后台窃密完成后弹出的假兼容性错误提示页，提示用户点击顶部按钮或按快捷键启动 "Compatibility Wizard" 自动安装缺失组件](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **UDIF/zlib 压缩与三切片 Mach-O 结构**：磁盘文件 4,270,094 字节，文件魔数 `78 da` 为 zlib 压缩流；解包后释放 3,602,432 字节文件系统（与姐妹样本 `46ed397a` 解压后体积完全一致），内含 3 个 Mach-O 二进制（`x86_64` 双副本 + `arm64` 通用构建）及 DMG 拖拽背景图（`has_bg_image=true`）。
* **Ad-Hoc 临时签名指纹**：内层 Mach-O 配置为 `adhoc=true`、`signing_id="setup-55554944205ceac0c2213458a409379d8ea22334"`、`entitlements=["com.apple.application-identifier"]`，`certs=[]`（未检出开发者证书）。
* **弹窗脚本与系统调用链**：
  * 提取 `osascript` 调用片段：`osascript -e 'di...`（调用 `display dialog` 生成对话框）
  * 明文字符串：`osascript`、`Please enter\b`
  * Mach-O 导入表：`_system`、`_popen`（外调系统脚本解释器并经管道回读密码输入）
* **窃密目标与网络边界**：静态字符串命中 `keychain`、`com.apple.group` 容器路径、`txt`/`doc`/`docx`/`rtf` 文档后缀，以及 `MetaMask`、`Exodus`、`iWallet`、`Wasabi`、`TronLink`、`CoinWallet`、`Tonkeeper`、`BlockWallet` 等钱包扩展 bundle id 片段；静态提取未见硬编码 C2 域名或外传 URL（仅含 Apple plist DTD 样板链接）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报告 URL；关联事件档案：`[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包`；来源池：`MalwareBazaar_MacLocal`（情报标签：`dmg, macos, obsidian_phishing`）
* **真实下载样本**：
  * 实样 SHA-256：`2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4`（归档 SHA-256：`a757d7a5192f90c316a53c735a459b4565bf64617de74b1b9945ad83ad95a66d`）
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Obsidian-Phishing-DMG_2d52d65e91ea_2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Obsidian-Phishing-DMG_2d52d65e91ead764.dmg`
  * 本地语料解包路径：`corpus/samples/unpacked/2d52d65e91ead764/2d52d65e91ead764be7e9c4e1bb5e97d4becbcb0f2314c445c18a6bb24b91de4.dmg`
