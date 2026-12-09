# [事件] OBTS v4（Tony Lambert）《The Wild World of macOS Installers》系统拆解DMG、PKG preinstall与postinstall脚本与NPM与PyPI安装器端侧检测特征

* **攻击类型**：恶意软件分发与安装器滥用 · 伪装 PKG/DMG 安装包及投毒开发包管理器（PyPI/RubyGems/NPM）隐蔽执行与持久化
* **活跃时间与地区**：2021-10（Objective by the Sea v4 披露） · 全球 macOS 与开发者环境 · 原文结合公开实战案例分析，未披露具体感染量或涉案金额
* **涉事软件与样本**：macOS 原生组件（`Installer.app`、`installd`、`package_script_service`、`/usr/sbin/installer`、`hdiutil`）；报告提及的已知恶意家族与开源框架案例包括 `AppleJeus`、`Silver Toucan / WizardUpdate`（涉关联域名 `countryapi.vpnprime[.]net`、代理文件 `PrimeVPNSoftwareUpdateAgent.zip`、`com.update.PrimeVPN.plist`）、`Empire / Mythic / Mystikal`（样本模板 `com.simple.plist`、`SimpleStarter.js`）、`Silver Sparrow`、`Bundlore / Shlayer`、`Zuru`；开发生态样本模板 `pip-loader`、`gem-loader`、`npm-loader`；无完整 SHA-256 哈希归档

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：构造多形态安装载体并实施诱骗投递

* **行为序列与强迫交互**：
  1. 面向普通 macOS 终端用户，攻击者投递 PKG 安装包或 DMG 磁盘镜像，常利用与正常软件相似的名称（如在卷名或应用名中伪装为“Installer”或“Player”等常规安装/播放组件），并在 DMG 内搭配背景图与 `/Applications` 符号链接引导拖拽安装。
  2. 面向研发人员，攻击者则利用 Python PyPI（`pip`/`pip3`）、RubyGems（`bundle install`）或 Node.js NPM（`npm install`）等第三方软件源分发含恶意安装钩子的库包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导触发安装执行与挂载访问

* **行为序列与强迫交互**：
  1. 用户双击运行 PKG 触发 GUI 进程 `Installer.app`（由 `launchd` 拉起）或通过命令行运行 `/usr/sbin/installer`，使安装上下文进入高权限或脚本托管执行环境。
  2. 若载体为 DMG，双击或挂载后会在 `/Volumes/<mount>` 下暴露独立文件系统中的 App Bundle 或隐藏脚本；若为开发者库包，用户执行包管理安装命令即自动进入构筑/安装解析流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借安装生命周期钩子在后台加载隐蔽载荷

* **行为序列与强迫交互**：
  1. **PKG 安装脚本与 XML 钩子**：`installd` 解包并将归档内容合并至文件系统时，`package_script_service` 或 `installer` 会执行 `PackageInfo` 声明的 `preinstall`/`postinstall` 脚本（可为任意 `#!` 脚本或二进制程序，甚至出现无有效载荷仅靠脚本拉取远端文件的“Payload-Free”包），或利用 `Distribution` XML `<installation-check>` 内嵌 JavaScript 调用 `system.run` 触发命令行。
  2. **DMG 与包管理器钩子**：DMG 路径直接运行 `/Volumes/` 下的伪装安装器或脚本；PyPI 包利用 `setup.py` 安装时执行自定义系统调用，RubyGem 利用脚手架中的 `version.rb` 触发脚本，NPM 包则在 `package.json` 的 `scripts`（如 `preinstall`）阶段自动执行入口脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：拉取二阶段载荷并建立持久化驻留

* **行为序列与强迫交互**：
  1. 安装生命周期脚本借助合法安装噪声掩护，在后台静默下载二阶段载荷或调用 `osascript`（含 JXA）在内存中解释执行后续逻辑。
  2. 通过写入用户或系统级启动项（如 `LaunchAgents`/`LaunchDaemons` plist）或修改 Shell 配置文件实现重启持久化，最终完成对受感染主机的长期控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **安装包与包管理器静态结构特征（抽象概念）**：
  * **PKG 归档结构**：基于 XAR 压缩格式，内部核心由 `Bom`、`PackageInfo`、`Payload`（gzip 压缩的 CPIO 归档）及 `Scripts` 目录组成；`PackageInfo` 通过 `<scripts>` 节点声明 `preinstall`/`postinstall` 钩子，无负载恶意包在 `PackageInfo` 中表现为 `Payload` 字节为空；`Distribution` XML 支持通过 `<script>` 标签与 `system.run` API 进行安装前环境检查。
  * **DMG 镜像布局**：常见结构包含隐藏的 `.background` 背景资源目录、指向 `/Applications` 的符号链接以及待拖拽的 `.app` 应用包（含 `Info.plist`、`MacOS`、`Frameworks` 等标准目录）。
  * **开发包管理器钩子文件**：PyPI 依赖 `setup.py` 中 `setuptools` 引导代码执行；RubyGems 依赖 `.gemspec` 关联的 `lib/.../version.rb` 模块加载逻辑；NPM 依赖 `package.json` 内 `"scripts"` 字段定义的安装生命周期入口。
* **高置信度防御与检测要点**：
  * **安装器进程树关联**：重点监测 `Installer`、`installer`、`package_script_service` 以及 `pip`/`bundle`/`node` 在安装阶段异常派生外联下载工具（如 `curl`/`wget`/`urllib`）或脚本解释器（`osascript`）的复合行为。
  * **安装期持久化与卷路径核查**：识别安装生命周期内非预期写入 `LaunchAgents`/`LaunchDaemons` 或 Shell Profile 的动作，并对 `/Volumes/` 下名称仿冒安装器、播放器或无实际载荷（Payload-Free）的 PKG 进行重点审计。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Wild World of macOS Installers - OBTS v4 (Tony Lambert)](https://objectivebythesea.org/v4/talks/OBTS_v4_tLambert.pdf)
