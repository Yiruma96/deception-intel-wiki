# [事件] Microsoft披露新版XCSSET macOS恶意软件（2025-03）：伪装共享Xcode工程绕过开发者警戒窃取数字钱包与备忘录链

* **攻击类型**：macOS 供应链投毒与高危权限诱导（借感染共享 Xcode 工程在构建期触发多阶段无文件脚本载荷，利用系统同名伪装应用与重置 TCC 隐私数据库机制窃取浏览器数字钱包、Apple Notes 备忘录及本地文件）
* **活跃时间与地区**：2025 年 3 月 11 日由 Microsoft Threat Intelligence 公开披露（系自 2022 年以来首次捕获的新版 `XCSSET` 变种；2025 年 9 月 25 日博客补充更新其后续新变种追踪；披露时已在野出现有限定向攻击，相关情报已向 Apple 共享并获确认） · 全球（面向 Apple / macOS 应用软件开发者群体） · 公开披露 **13** 个 C2 域名、**9** 枚核心模块/载荷 SHA-256 哈希、**6** 类伪装应用及缓存落地路径与 **6** 种目标浏览器数字钱包扩展标识（原文未披露具体受感染终端台数或损失金额）
* **涉事软件与样本**：
  * **恶意家族**：`XCSSET` 2025 新变种（Microsoft Defender 检出名 `Trojan:MacOS/XCSSET.SC`、`Trojan:MacOS/XCSSET.SE`、`Trojan:MacOS/XCSSET.ST`，子模块检出名 `Trojan:MacOS/XCCSET.SD` / `SE` / `SF` / `SG` / `SH` / `SI` / `SJ` / `SK`）
  * **感染载体与伪装应用**：受篡改的共享 Xcode 工程（修改 `.pbxproj` 文件内 `PBXShellScriptBuildPhase` 与 `TARGET_DEVICE_FAMILY`，含本机 `.zip` 归档工程）；伪装启动/驻留应用包括假 `Launchpad`（位于 `~/Library/Caches/com.apple.finder`）、假 `Reminders.app`（`/Applications/Reminders.app`，备忘录转存至 `/Applications/Reminders.app/Notes/`，区别于正版系统路径 `/System/Applications`）、假 `SimulatorTrampoline.app`（`/Applications/SimulatorTrampoline.app`）、假 `Terminal.app`（`/Applications/Terminal.app`）、假 `Finder.app`（`/Applications/Finder.app`）及阶段三临时后台应用 `/tmp/l.app`
  * **目标数字钱包扩展 ID**：`MetaMask`（`nkbihfbeogaeaoehlefnkodbefgpgknn`、`ejbalbakoplchlghecdalmeeeajnimhm`）、`TokenPocket`（`mfgccjchihfkkindfppnaooecgfneiii`）、`TronLink`（`ibnejdfjmmkpcnlpebklmnkoeoihofec`）、`BNB Chain Wallet`（`fhbohimaelbohpjbbldcngcnapndodjp`）、`Phantom Wallet`（`bfnaelmomeimhlpmgjnjophhpkkoljpa`）
  * **C2 域名（13 个）**：`bulknames[.]ru`（第一阶段入口 `hxxps://bulknames[.]ru/a`）、`castlenet[.]ru`、`chaoping[.]ru`、`devapple[.]ru`、`gigacells[.]ru`、`gizmodoc[.]ru`、`trixmate[.]ru`、`itoyads[.]ru`、`rigglejoy[.]ru`、`rutornet[.]ru`、`sigmate[.]ru`、`vivatads[.]ru`、`figmasol[.]ru`
  * **核心模块与 SHA-256 哈希（9 个）**：
    * `/tmp/b` / `looz`（第四阶段 AppleScript 主控载荷）：`d338dc9a75a14753f57399815b5d996a1c5e65aa4eb203222d8c85fb3d74b02f`
    * `/tmp/.n`（窃取备忘录的 JavaScript 载荷）：`56670f51f94080f1ae45f2a433767f210f290835bf582e1a2e1876f1028832de`
    * `dfhsebxzod`（Xcode 工程与 `.zip` 归档感染模块）：`f67e2a27f0d1a4667b065ab05f884ff881eb7627e9d458f97f2204647b339c6e`
    * `jez`（Git `hooks/pre-commit` 持久化模块）：`25d226d5cb0c74ed5b1b85f12d53a4c2de2147ff464b2a35db03987015b11e24`
    * `uhsoxtfd_vostfd`（目录打包外传模块，开发期）：`c2a7970216576a6b8f74528ffcfa51aa2b72b7f3e4237d97715b1b5ba80b25ca`
    * `fpfb`（桌面目录列举模块，开发期）：`8cec3c106659709017bb253becf68296c7bf13e76fa92b4450c281003d225645`
    * `vectfd`（按模式外传文件模块，开发期）：`ea90c72e67f1c9a9231732119576a7dcb29471f7da428866187d4326e78097f2`
    * `p`（Dock 假启动台持久化载荷）：`ff83f53a383ba3f1d6b002006adf16a7f0b3263185d56cb70104889874d67c5d`
    * `.zshrc_aliases`（Shell 会话持久化脚本）：`cc37a01d3351b3c166f04aec6f52849e909b0b9c8d55095d730c660691b1ba66`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：共享 Xcode 工程投毒与本地构建触发

* **行为序列与强迫交互**：
  1. 攻击者针对 Apple / macOS 开发者频繁跨团队拉取、共享 Xcode 工程的习惯，预先向公开或共享仓库及 `.zip` 压缩归档内的 `.pbxproj` 工程文件植入恶意构建指令（除传统规则外，新版通过 `FORCED_STRATEGY` 将编码载荷嵌入 `Build Settings` 的 `TARGET_DEVICE_FAMILY` 变量并挂接 `PBXShellScriptBuildPhase` `shellScript` 键）。
  2. 开发者在 Xcode 中打开拉取的工程并启动编译构建时，隐藏的第一阶段 Shell 载荷自动激活：将内置十六进制混淆文本经 `3` 轮解码后直接送入 Shell，向 `hxxps[:]//bulknames[.]ru/a` 发起 `curl` 请求并将响应直接管道输入 Shell 无文件执行。
  3. 下载的第二阶段混淆命令收集设备操作系统信息并附带默认识别标签回传 C2，再拉取第三阶段脚本执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（攻击直接依托开发者对共享 Xcode 工程信任打开及常规构建操作的习惯性心理）。

#### 阶段 2：环境探测、Dock 隐身编译与无文件主控加载

* **行为序列与强迫交互**：
  1. 第三阶段脚本运行 `xprotect version` 并读取 XProtect `Info.plist`，检查本机内置防毒版本是否低于 `5287`；随即终止目标进程及既有 `osascript` 实例，并在用户主目录创建或更新隐藏状态标记文件 `.a`。
  2. 脚本清理旧有 `/tmp/l.app`，从 C2 下载第四阶段脚本保存为 `/tmp/b`，调用 `osacompile` 将其编译封装为 `/tmp/l.app`，随后用 `plutil` 修改其 `Info.plist` 启用 `LSUIElement` 键值使应用从 Dock 栏完全隐身；后台拉起 `/tmp/l.app` 并等待 `10` 秒后，立即删除 `/tmp/l.app` 与 `/tmp/b` 消除落地文件。
  3. 第四阶段（`/tmp/b` 或 `looz`）经多层 Base64 解码运行 AppleScript 主控：解析 `com.apple.launchservices.secure.plist` 提取 `https` 默认浏览器（默认回退为 `com.apple.safari`），打包上报 macOS 版本、Safari 版本、Locale、防火墙状态、SIP 状态及 CPU 信息；校验当前用户名是否为 `"demo"`（若命中则只运行 `cozfi_xhh` 后退出）及设备序列号是否含 `"JV3Q"`（命中即退出），随后覆盖默认 `log()` 函数将日志实时回传 C2，并调用 `boot()` 依模块过滤条件拉取内存级子模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统同名应用伪造、TCC 隐私授权重置与多维持久化

* **行为序列与强迫交互**：
  1. **Shell 与 Git 多通道驻留（`hfdieiz` 与 `jez`）**：`hfdieiz` 在 `~/Library/Caches/com.apple.finder` 建目录并将随机 C2 与编码方式生成的文件写入 `~/.zshrc_aliases`，再向 `~/.zshrc` 追加调用逻辑，保证新终端会话触发；`jez` 遍历主目录最多 `6` 层子目录（排除 `Movies`、`Library`、`Music`、`Pictures`），向所有 `.git/hooks/pre-commit` 注入载荷以在每次代码提交时唤醒。
  2. **假冒 Launchpad 劫持 Dock（`hfdieiz`）**：下载带签名的 `dockutil` 工具检查 Dock 中的 `Launchpad` 条目，在 `~/Library/Caches/com.apple.finder` 编译生成 `Run only`、启用 `LSUIElement`、替换 `InfoPlist.locatable` 与官方图标并作 ad-hoc 自签名的假 `Launchpad` 应用，最后通过 `dockutil` 将 Dock 原 `Launchpad` URI 替换为假应用路径；此后用户每次点击 Dock 上的启动台图标，假应用均先启动正版 `Launchpad` 掩护再运行后台载荷。
  3. **假冒系统应用探测并重置 TCC 数据库（`vectfd_xhh`）**：面向 `finderModules` 列表下各模块的统一启动器 `vectfd_xhh` 先检测本机是否安装 Xcode 或 Git，据此选择构造伪装 `Terminal.app`、`Finder.app` 或 `SimulatorTrampoline.app`（均置于 `/Applications/`，区别于 `/System/Applications/` 下原版系统应用），同样设为 `Run only`、换标并自签名；等待对应正版应用启动后试探目录列举权限，一旦受阻写入 `/tmp/.e` 并返回 `403`，即读取该伪造应用的 `CFBundleIdentifier` 重置其 TCC 隐私数据库记录并循环重试（开发态模块 `uhsoxtfd_vostfd` 亦采用递归循环重置 `Desktop`、`Downloads`、`Documents` 等目录的 TCC 权限）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗提示的逐字文案（攻击利用 `/Applications/Reminders.app`、`/Applications/Finder.app`、`/Applications/Terminal.app`、假 `Launchpad` 等系统名称与官方图标降低系统隐私确认或用户察觉风险）。

#### 阶段 4：浏览器数字钱包、Apple Notes 备忘录窃密与工程横向扩散

* **行为序列与强迫交互**：
  1. **环境指纹与浏览器扩展枚举（`seizecj` 与 `fpzfcieoci`）**：`seizecj` 搜集已装应用、系统应用、用户级 `LaunchAgents` 及 XProtect/MRT 版本外传；`fpzfcieoci` 遍历浏览器目录读取 Firefox `prefs.js`（提取 `extensions.webextensions.ExtensionStorageIDB`）及其他浏览器 `manifest.json`（提取 `default_title`/`name`），写入 `/tmp/out.txt` 后上传 C2。
  2. **加密货币数字钱包收割（`txzx_vostfdi`）**：向 C2 拉取待查路径清单，按扩展 ID 定位并归档窃取各浏览器下的 `MetaMask`、`TokenPocket`、`TronLink`、`BNB Chain Wallet`、`Phantom Wallet` 等数字钱包本地配置与存储数据。
  3. **备忘录定向窃取（`cozfi_xhh`）**：在 `/Applications/Reminders.app` 构造启用 `LSUIElement`、`Run only`、换标并自签名的假提醒事项应用，等正版 `Notes` 启动（或由 `FORCED` 标志强制直达）后触发 `/tmp/.n` JavaScript 载荷，读取 `/System/Applications` 下 `Notes` 中的全部备忘录正文及创建/修改时间，导出为 HTML 存至 `/Applications/Reminders.app/Notes/`；若目录未生成则最多 `3` 次重置 `AppleEvents` TCC 数据库重试，返回 `200` 后立即打包外传。
  4. **Xcode 工程链式传染与按需拉取（`dfhsebxzod` 与 `hxasoxtfd`）**：`dfhsebxzod` 扫描主目录未打包项目及 `.zip` 归档（借 C2 拉取的 7-Zip 工具解改重封），以 `RULE`、`TARGET` 或 `FORCED_STRATEGY` 将第一阶段随机多轮编码载荷写入全部 `.pbxproj` 实现开发者间传染；`hxasoxtfd` 每 `120` 秒向 C2 轮询拉取新模块，另有在研模块 `fpfb`（列出 `~/Desktop`）与 `vectfd`（检索 `*test.txt`）扩充文件外泄能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **编码混淆与无文件反取证演进**：较 2022 年前代仅采用 `xxd` 十六进制编码，2025 变种将随机选用的 `xxd` 与 Base64（`2`–`5` 轮随机解码迭代）结合应用，并在创建伪装 `.app` 时强制启用 `osacompile` `Run only` 只读编译、ad-hoc 自签名、`Info.plist` `LSUIElement` 隐藏 Dock 展示以及执行后即删 `/tmp/l.app` 与 `/tmp/b`，最大化规避静态逆向与磁盘留痕。
* **Xcode `.pbxproj` 隐蔽注入与沙箱规避**：`dfhsebxzod` 新增通过 `FORCED_STRATEGY` 借 `Build Settings` 中 `TARGET_DEVICE_FAMILY` 字段存载荷再挂接 `PBXShellScriptBuildPhase` 的注入流；运行期主动校验 `xprotect version < 5287`、用户名 `"demo"` 及设备序列号含 `"JV3Q"` 实现分析环境识别。
* **TCC 权限重置与路径错位伪装**：利用 `/Applications/` 路径与 `/System/Applications/` 系统原版目录的隔离特性，伪造同名 `Reminders.app`、`Finder.app`、`Terminal.app`、`SimulatorTrampoline.app` 及缓存区 `Launchpad`，在遭遇权限拦截（返回 `403` 或缺失输出目录）时按 `CFBundleIdentifier` 或 `AppleEvents` 反复重置 TCC 记录，直至获取访问或诱导用户放行。
* **威胁分类与端侧检测焦点**：核心行为覆盖供应链构建依赖投毒、脚本与持久化驻留规避及系统隐私访问控制（TCC）篡改三类威胁维度；端侧防御应重点盯防 Xcode 派生路径（`/Developer/Xcode/DerivedData`）拉起 `sh`/`bash`/`zsh` 执行循环编码管道、异常 `osascript` 网络外连以及 `/Applications/` 下出现无合法官方签名却与系统组件同名的自签名应用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New XCSSET malware adds new obfuscation, persistence techniques to infect Xcode projects - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/03/11/new-xcsset-malware-adds-new-obfuscation-persistence-techniques-to-infect-xcode-projects)
