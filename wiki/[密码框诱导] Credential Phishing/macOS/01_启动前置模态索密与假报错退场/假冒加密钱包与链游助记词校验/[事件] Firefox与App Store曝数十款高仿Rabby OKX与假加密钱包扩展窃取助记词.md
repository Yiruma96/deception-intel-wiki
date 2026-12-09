# [事件] Firefox 与 App Store 曝数十款高仿 Rabby、OKX 及假加密钱包应用窃取助记词

* **攻击类型**：密码框诱导（仿冒钱包扩展与应用诱导输入助记词 / 企业签侧载与本地钱包木马替换窃密）
* **活跃时间与地区**：2026 年初—2026 年 10 月（2026 年 3 月卡巴斯基在中国区 App Store 榜单发现 26 款钓鱼应用，2026 年 4 月 27 日披露；Mozilla 于 2026 年 10 月 5 日前下架 Firefox 商店 16 款仿冒扩展，2026 年 10 月 23 日报道） · 全球（涵盖 Firefox 浏览器扩展生态、中国区 iOS App Store 及全球 macOS 桌面端）
* **涉事软件与样本**：Firefox 端为 16 款仿冒 `Rabby` 与 `OKX Wallet` 的恶意浏览器扩展；iOS App Store 端为 26 款仿冒或引流下载 `MetaMask`、`Ledger`（原 `Ledger Live`）、`Trust Wallet`、`Coinbase`、`TokenPocket`、`imToken`、`Bitpie` 的钓鱼应用（利用 `Apple Developer Enterprise Program` 企业签名配置文件侧载木马版钱包，含 `SparkKitty` 同类企业签侧载链路）；macOS 端为通过 `ClickFix` 攻击传播的 `MacSync` 窃密木马（针对本地正版 Electron 架构 `Trezor`、`Ledger` 桌面钱包，同类手法历史上亦曾波及 `Exodus` 与 `Bitcoin-Qt`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用生态空白与审核缝隙上架高仿诱饵

* **行为序列与强迫交互**：
  1. **Firefox 浏览器扩展场景（16 款仿冒扩展）**：攻击者在 Firefox Add-ons 商店上架 16 款仿冒 `Rabby` 与 `OKX Wallet` 的恶意扩展，借同名/高仿视觉标识拦截搜索安装钱包扩展的加密资产用户（Mozilla 已于 2026 年 10 月 5 日前下架涉事扩展）。
  2. **iOS 中国区 App Store 场景（26 款钓鱼应用，2026 年 3 月发现）**：针对部分地区（如中国区）App Store 下架多款官方钱包应用造成的供给空白，攻击者将 26 款钓鱼应用推至榜单前列。其中一类采用与 `Ledger Wallet`、`MetaMask`、`Trust Wallet`、`Coinbase`、`TokenPocket`、`imToken`、`Bitpie` 高度相似的图标及刻意制造轻微拼写错误的名称绕过苹果审核；另一类则使用与加密货币毫无关联的名称、图标与基础功能（如小游戏、计算器或任务规划器）通过审核，再在应用商店页面展示宣传横幅，声称可提供区域商店缺失的官方钱包（如 `TokenPocket`）下载。
  3. **macOS 桌面端场景（ClickFix 伪造安装指令）**：在桌面端，部分用户搜索工具软件或 AI 应用（如 `Claude Code`、`OpenClaw`）时被导流至钓鱼站，页面诱骗受害者将命令复制粘贴至 macOS 终端（Terminal）运行，从而在宿主机植入 `MacSync` 窃密木马。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（iOS 伪装应用商店页面横幅）】**
> * 非加密类伪装应用（游戏、计算器、日程工具）在 App Store 展示页面挂出宣传横幅，宣称用户可通过该应用下载并安装当地 App Store 无法获取的官方钱包应用（如 TokenPocket）。

#### 阶段 2：借官方商店背书引流跳转与企业描述文件侧载 / 本地木马替换

* **行为序列与强迫交互**：
  1. **iOS 侧载绕过链路**：App Store 内的 26 款钓鱼应用本身并不直接窃取助记词或密码，而是利用“官方 App Store 上架”的身份建立用户信任。受害者安装并首次启动这些应用后，应用即在手机浏览器中打开高仿苹果 App Store 风格的钓鱼网页，引导下载所谓“官方版”钱包（攻击者为不同目标钱包定制了多套对应木马模块）。
  2. **企业配置描述文件授权**：钓鱼网页首先要求受害者在 iPhone 上安装一份 **Apple Developer Enterprise Program**（攻击者经企业认证并以每年 299 美元注册获得权限，可免上架无限台设备直装应用）签发的配置描述文件（Provisioning / Configuration Profile，系统界面可见绿色验证勾选标记），借此绕过 App Store 审核机制侧载安装被植入木马的钱包应用。
  3. **macOS 本地钱包客户端静默木马化**：`MacSync` 木马落地后先窃取 Chrome 保存的密码与 Cookie、即时通讯软件聊天记录及浏览器钱包扩展数据；随后检测本机是否已安装正版 `Trezor` 或 `Ledger` 桌面应用（基于 `Electron` 框架），若存在则拉取额外模块替换原应用内部代码片段并重新签名，使 macOS Gatekeeper 放行启动修改后的客户端而不再向用户弹出新的权限拦截框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内假恢复弹窗与恢复流程强迫输入助记词

* **行为序列与强迫交互**：
  1. **Firefox 假扩展钱包恢复**：受害者在仿冒 `Rabby` 与 `OKX Wallet` 扩展界面内按常规导入或恢复流程输入钱包助记词（Recovery Phrase）。
  2. **iOS 侧载木马钱包诱骗**：以高仿 `Ledger Wallet` 为例，该侧载应用在原版应用基础上集成木马代码、界面外观与正版一致，但当受害者将其连接硬件钱包时，应用会反常弹出窗口要求输入**助记词（seed phrase）**，并谎称此操作系“恢复访问权限”所需（正常连接硬件钱包仅需输入 PIN 码，绝不要求输入助记词）。
  3. **macOS 被篡改桌面客户端弹窗**：受害者打开被 `MacSync` 替换并重签名的 `Trezor` 或 `Ledger` 桌面应用后，界面会故意伪造运行报错并强制启动所谓的“恢复流程（recovery process）”，弹出输入框索要钱包助记词。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（iOS 仿冒 Ledger 与 macOS 木马化桌面钱包恢复弹窗）】**
> * 高仿 Ledger 应用在连接硬件钱包时弹出界面索要助记词，声称用于“恢复访问权限”；macOS 端被篡改的 Trezor/Ledger 应用启动后伪造错误提示，诱导用户在所谓“恢复流程（recovery process）”弹窗中填入钱包助记词。

#### 阶段 4：助记词外传与异地接管转移资产

* **行为序列与强迫交互**：
  1. 受害者一旦在 Firefox 假钱包扩展、iOS 侧载木马钱包或 macOS 被木马化的桌面客户端中输入助记词，明文助记词立即被回传至攻击者控制的服务器。
  2. 攻击者利用获取的完整助记词在异地洁净设备重新恢复受害者钱包并转移全部加密资产；即使 Mozilla 于 2026 年 10 月 5 日前下架涉事 Firefox 扩展，单靠卸载扩展亦无法重新保护已暴露助记词的钱包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Defiant (citing Socket): 16 Fake Rabby & OKX Extensions on Firefox](https://thedefiant.io/news/security/socket-finds-16-fake-rabby-and-okx-wallet-extensions-on-firefox)
  * [Kaspersky Blog: Fake Crypto Wallet Apps on iOS & macOS](https://www.kaspersky.com/blog/ios-macos-fake-crypto-apps/55665)
