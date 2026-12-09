# [事件] 仿冒 Ledger Live 与硬件钱包桌面端恶意磁盘映像诱导绕过拦截运行假程序骗取助记词案

* **攻击类型**：高危权限诱导 / 仿冒软件侧载与凭据钓鱼
* **活跃时间与地区**：2024 年 8 月起持续活跃至 2026 年 4 月（Odyssey 变体自 2025 年 3 月 19 日起活跃；AMOS 变体于 2025 年 4 月 21 日首次现身；iOS/macOS 克隆潮披露于 2026 年 3–4 月）· 全球 macOS 加密资产持有者，其中 iOS 仿冒应用重点现身中国区 App Store 榜单 · Moonlock 追踪 4 起活跃的 macOS Anti-Ledger 战役，Kaspersky 在中国区 App Store 共识别 26 款仿冒钱包诱饵应用。
* **涉事软件与样本**：仿冒目标涵盖 Ledger Live（现 Ledger Wallet）、Trezor、MetaMask、Trust Wallet、Coinbase、TokenPocket、imToken、Bitpie；核心恶意家族包括 Atomic macOS Stealer（AMOS，`JandiInstaller.dmg`）、Odyssey Stealer（威胁行为者 Rodrigo）、MacSync Stealer、PyInstaller 打包窃密样本（`Ledger-Live.dmg`）及暗网推广者 `@mentalpositive` 相关样本；代表性分发与回传设施包括 `gknkargo[.]com`、`aimplyhired[.]com`、`45.94.47[.]102`、`138.68.93[.]230`、`185.147.124[.]212` 等；iOS 端滥用 Apple Developer Enterprise Program 企业配置描述文件实施商店外侧载。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流

* **行为序列与强迫交互**：
  1. **macOS 恶意下载与 ClickFix 引流**：攻击者通过伪装合法软件下载页分发恶意 `.dmg` 磁盘映像（如 `Ledger-Live.dmg`、`JandiInstaller.dmg`），MacSync 等变体则借助 ClickFix 假冒站点向搜索软件的用户展示伪造安装指南，诱导其在 Terminal 运行恶意命令。
  2. **iOS 区域商店缺位仿冒**：针对区域政策导致多款官方钱包缺失中国区 App Store 的空档，攻击者使用近似图标与刻意拼写偏差上架 26 款诱饵应用（部分内置游戏、计算器或日程工具壳层以通过审核，另有非加密主题应用借宣传横幅声称可下载官方钱包），凭借官方商店榜单背书建立初始信任。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（App Store 诱饵横幅与假安装引导）】**
> * 涉事 iOS 诱饵应用在商店详情页横幅宣称可用于下载安装当地 App Store 缺失的官方正版钱包应用（如 TokenPocket、Ledger Wallet）；macOS 侧钓鱼页则向受害者提供伪造的软件安装指引，指示其复制并运行终端命令。

#### 阶段 2：诱导绕过系统拦截与侧载/替换客户端

* **行为序列与强迫交互**：
  1. **macOS 拖放终端绕过 Gatekeeper**：AMOS 战役的 `JandiInstaller.dmg` 内置指向系统 `Terminal.app` 的欺骗性快捷方式，挂载后诱导用户将混淆脚本（`JandiInstaller.lor`）拖入该图标，从而以当前用户权限在终端直接执行 Mach-O 载荷，绕过 Gatekeeper 校验。
  2. **伪造系统密码弹窗提权与替换正版钱包**：Jamf 与 Moonlock 分析的变体先弹出伪装 Zoom 会议录屏所需的系统密码框（若输入错误则反复提示直至校验通过）以窃取本机口令；随后强行终止正版 `Ledger Live` 进程、借助管理员权限删除原应用，并在 `/Applications` 目录植入克隆版钱包。MacSync 则对受害者本机已安装的 Electron 版 Ledger 或 Trezor 客户端进行局部代码篡改并重新签名，避免触发额外 Gatekeeper 拦截。
  3. **iOS 企业描述文件侧载**：商店诱饵应用启动后在浏览器打开高仿 App Store 的钓鱼页，诱导受害者先安装带绿色验证标识的企业配置描述文件，再绕过 App Store 直接侧载内嵌木马模块的克隆钱包。
* **真实诱骗原话 / 界面文案**：

> **【macOS 恶意 DMG 挂载界面引导文案】**
> * `"Open terminal, drag and drop to install the..."`（打开终端，拖放以安装……）
>
> **【原文转述话术（假系统密码弹窗与企业描述文件侧载引导）】**
> * macOS 样本弹出伪造系统提示框，欺骗用户称开始录制 Zoom 会议需要输入系统密码；iOS 仿冒商店网页提示用户必须先安装配置描述文件，方可下载安装对应的硬件钱包管理应用。

![阶段 2 实景（报告原图）：AMOS 针对 Ledger Live 的全链路攻击时序图，展示恶意 DMG 绕过 Gatekeeper、窃密外传、替换正版客户端及诱骗 24 词助记词全流程](../../../../assets/report_screenshots/p1_perm/moonlock-com-49039dad33_493fbee2.png)

#### 阶段 3：假钱包端内强迫交互与助记词钓鱼

* **行为序列与强迫交互**：
  1. **桌面端严重错误与正品校验弹窗**：受害者启动被替换或篡改的 Ledger Live / Trezor 桌面客户端后，假程序通过内嵌 HTML 页面或远程 iframe 展示高仿官方界面的「严重错误」或「异常活动」告警，诱导点击恢复按钮并跳转至动态生成 24 个输入框的助记词采集页（如 `put_seed.html`）。
  2. **移动端连接硬件钱包触发恢复拦截**：iOS 侧载的克隆 Ledger 应用外观与正版一致，但当受害者连接硬件钱包时（正常流程仅需 PIN 码），假应用强制弹出要求输入完整助记词以「恢复访问」的窗口。
* **真实诱骗原话 / 界面文案**：

> **【假 Ledger Live 客户端错误告警与按钮原文】**
> * `"Ledger Live encountered a critical error. Seed phrase required for account recovery."`（Ledger Live 遇到严重错误。需要输入助记词以恢复账户。）
> * 操作按钮：`"Continue"`（继续） / `"Restore"`（恢复）
> * 欺骗校验页标题：`"Genuine Check"`（正品校验）
>
> **【原文转述话术（异常活动警告与恢复诱导）】**
> * 克隆客户端向持币者展示极具迷惑性的可疑活动告警或故障提示，宣称必须输入 24 位助记词方可修复错误并恢复钱包访问权限。

![阶段 3 实景（报告原图）：Odyssey 变体伪造的 Ledger Live 桌面端弹窗实景，以“Ledger Live 遇到严重错误，需输入助记词恢复账户”诱导点击 Continue](../../../../assets/report_screenshots/p1_perm/moonlock-com-49039dad33_cf15aa66.png)

#### 阶段 4：全盘窃密、助记词回传与故障伪装收尾

* **行为序列与强迫交互**：
  1. **双线资产收割**：窃密模块后台采集浏览器凭据、Cookie 与扩展数据、Apple Notes、Keychain、桌面/文档文件及 Binance、TonKeeper 等钱包配置并打包外传；一旦用户输入 24 词助记词，假客户端即时将其编码或随本地用户名回传至攻击者服务器，瞬间接管冷钱包资产。
  2. **延迟暴露伪装**：AMOS 假钱包在助记词提交完成后自动跳转至收尾页（`end.html`），向用户展示误导性的应用损坏提示，以掩盖凭据已外泄的事实。
* **真实诱骗原话 / 界面文案**：

> **【提交助记词后的假收尾界面文案】**
> * `"App corrupted"`（应用已损坏）

---

### 真实样本静态逆向与代码对抗特征

* **环境检测与混合采集架构**：AMOS 相关 Mach-O 模块通过查询系统内存信息识别 QEMU/VMware 虚拟沙箱并在命中时退出；PyInstaller 打包变体（内含 `Ledger Live.pyc`）结合静态加壳与双路径采集逻辑（系统脚本负责静音、Safari Cookie 及限定扩展名与体积上限的本地文档收集，Python 模块负责浏览器登录态、扩展与加密钱包目录抓取），提升单一规则检测难度。
* **三类客户端界面劫持架构**：鉴于硬件钱包架构使常规窃密木马无法直接导出助记词，攻击者演进出三类界面伪装实现——（1）Odyssey 由 Mach-O 捕获本机用户名注入内嵌 HTML 钓鱼页并经专属 URL 路径回传；（2）AMOS 直接下载完整克隆包覆盖 `/Applications` 正版客户端，串联欢迎告警页、24 词表单页与损坏提示页形成交互闭环；（3）MacSync 针对 Electron 框架构建的 Ledger/Trezor 客户端实施局部代码注入与重新签名，降低系统签名告警概率。
* **端侧防御要点**：监控并保护已签名加密钱包应用目录免遭未授权替换或重签名，拦截恶意 `.dmg` 拖放至 Terminal 的侧载链与非受管 iOS 企业描述文件安装，并严格遵循「助记词仅在硬件设备本地输入、绝不输入桌面或移动应用」的安全原则。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Anti-Ledger malware: The battle for Ledger Live seed phrases - Moonlock](https://moonlock.com/anti-ledger-malware)
  * [Phishing crypto-wallet clones in the App Store and other attacks on iOS and macOS crypto owners - Kaspersky](https://www.kaspersky.com/blog/ios-macos-fake-crypto-apps/55665)
