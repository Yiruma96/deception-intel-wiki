# [事件] 黑客伪装CleanMyMac破解版磁盘映像动态拉取远端osascript脚本窃取钥匙串与Apple备忘录案

* **攻击类型**：盗版/破解软件伪装分发 · 签名轻量加载器与远端脚本无文件窃密（macOS）
* **活跃时间与地区**：2024 年 5 月 17 日首次出现于 VirusTotal（美国提交，期间保持 `0/65` 引擎零检出），Moonlock Lab 于 2024 年 6 月 4 日披露（Huntress 研究指出同类载荷此前 6 个月在 Atomic Stealer 变体中趋于流行）· 全球 macOS 用户
* **涉事软件与样本**：
  * **伪装载体**：CleanMyMac 破解版磁盘映像（`CleanMyMacCrack.dmg`、`Launcher.dmg`）；内含伪装标识为 `co.novemberfive.xib2storyboard`（文件名 `xib2Storyboard`，197.73 KB）的多架构 Mach-O 可执行文件
  * **代码签名**：已配置 Apple 开发者证书与 Team ID 签名（报告未披露具体 Team ID 字符串）
  * **恶意家族与归因**：Atomic Stealer 变体，关联活跃于 XSS 地下论坛的俄语威胁行为者 `Rodrigo4`
  * **关键哈希与网络指标**：报告 IOC 披露 Mach-O/DMG SHA-256 `30b89622c779dd06faa909e7e0b8e88f3b75ca78fad00c4cf0ef7db320e3b218`（VirusTotal 实景样本 SHA-256 `60ad28afc1b3bd1cfd671c8f5fad7398e1cb7bd811498ef8a371007c4c32e75e`）；远端脚本接口 `hxxps://forked-project[.]com/check_updates`；C2 `79[.]137[.]192[.]4`（`/p2p`、`/login/`）与 `109[.]120[.]178[.]3`；关联域名 `rodrigos[.]io`、`leaderwallets[.]org` 等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. 幕后运营者 `Rodrigo4` 在地下论坛 XSS 招募分发伙伴，计划通过搜索引擎优化（SEO）操纵与 Google 广告扩散窃密载荷。
  2. 受害者在寻找免费破解软件时访问盗版下载站点，下载伪装为 CleanMyMac 破解版的磁盘映像（`CleanMyMacCrack.dmg` 或 `Launcher.dmg`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 盗版站点以 CleanMyMac 破解版名义提供名为 `CleanMyMacCrack.dmg` 或 `Launcher.dmg` 的安装映像，吸引 macOS 用户免费获取系统清理工具。

#### 阶段 2：挂载磁盘映像与绕过初始警觉

* **行为序列与强迫交互**：
  1. 受害者双击挂载下载的 DMG 磁盘映像并启动其中的 Mach-O 主程序。
  2. 与过往需在挂载窗口嵌入背景图诱导用户右键手动绕过 Gatekeeper 的手法不同，本轮变体直接利用带开发者 Team ID 的代码签名降低系统拦截与用户疑虑，且主程序体积轻巧、VirusTotal 初期呈现 `0/65` 检出。
* **真实诱骗原话 / 界面文案**：

> **【伪装载体与接口标识】**
> * 磁盘映像命名：`"CleanMyMacCrack.dmg"` / `"Launcher.dmg"`
> * 样本伪装标识与更新路径：`"co.novemberfive.xib2storyboard"` / `"https://forked-project.com/check_updates"`

![阶段 2 实景（报告原图）：伪装为 xib2Storyboard 的 Mach-O 加载器在 VirusTotal 呈 0/65 零检出状态](../../assets/report_screenshots/p1_perm/moonlock-com-8fcaa55f91_77b3b3a1.png)

#### 阶段 3：端内动态拉取脚本与凭据校验

* **行为序列与强迫交互**：
  1. 轻量 Mach-O 加载器本身不内置核心窃密逻辑，运行后向伪装成软件更新接口的 `hxxps://forked-project[.]com/check_updates` 请求远端 AppleScript 脚本。
  2. 加载器通过系统命令接口调用 `osascript` 执行下载的脚本，完成当前用户名获取、临时暂存目录初始化及用户凭据校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互弹窗文案（仅说明脚本执行了用户凭据校验流程）。

![阶段 3 实景（报告原图）：VirusTotal 捕获的 forked-project.com/check_updates 远端 osascript 响应实景（仅 2/95 检出）](../../assets/report_screenshots/p1_perm/moonlock-com-8fcaa55f91_cc59f886.png)

#### 阶段 4：多源凭据窃密与打包回传

* **行为序列与强迫交互**：
  1. 远端脚本批量收集多类高价值资产，包括主流浏览器（Chrome、Brave、Edge、Vivaldi、Opera、OperaGX、Firefox 及 Safari 的 `Cookies.binarycookies`）的历史、Cookie 与保存密码，以及十余款桌面加密货币钱包（Electrum、Exodus、Atomic Wallet、Ledger Live、Bitcoin Core、Binance、TonKeeper 等）的本地钱包文件。
  2. 脚本进一步提取 macOS 钥匙串数据库（`login.keychain-db`）、Apple 备忘录数据库（`NoteStore.sqlite` 及关联文件）和基础系统元数据，压缩打包后经由 `curl` 回传至 C2 端点 `hxxp://79[.]137[.]192[.]4/p2p`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高阶战术归类**：核心行为聚焦于**初始访问与脚本执行**（盗版 DMG 投递 + `osascript` 动态执行）、**防御规避**（合法开发者证书签名与载荷分离）及**凭据与敏感数据收集**。
* **载荷分离与静态免杀架构**：Mach-O 主二进制仅承担极简引导职责，通过调用 `system()` 将窃密主体迁移至远端伪装更新接口（`check_updates`）按需拉取并交由系统自带 `osascript` 解释运行，有效规避基于本地二进制特征的静态检测。
* **签名信任滥用与集中外传设计**：攻击者放弃传统 Gatekeeper 社会工程学绕过指引，转而借助有效 Team ID 签名直接获取执行信任；远端脚本内部封装统一的文件归集与传输例程（`send_data`），将系统钥匙串、备忘录、浏览器及加密钱包目录一次性汇入临时目录并压缩外发。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hacker deploys macOS stealer disguised as CleanMyMac crack using remote osascript](https://moonlock.com/macos-stealer-cleanmymac-crack)
