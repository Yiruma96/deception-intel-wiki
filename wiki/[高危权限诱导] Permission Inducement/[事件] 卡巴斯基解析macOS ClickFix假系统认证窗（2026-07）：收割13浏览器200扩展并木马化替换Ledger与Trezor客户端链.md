# [事件] 卡巴斯基解析 macOS ClickFix 假系统认证窗（2026-07）：收割 13 浏览器 200 扩展并木马化替换 Ledger 与 Trezor 客户端链

- **追踪批次**：`Hop-183B`
- **涉及地区**：全球（macOS 桌面与硬件加密钱包用户）
- **披露/更新时间**：2026-07-27
- **§0 准入自检**：符合 §0：完整还原 macOS ClickFix 诱导终端执行、弹出假 macOS 系统认证窗骗取用户主动输入密码、全量收割 13 款 Chromium/Firefox 浏览器、Safari/Notes/Keychain、200+ 加密扩展及 Telegram/Discord，并直接用木马化假客户端替换正版 Ledger Wallet 与 Trezor Suite 的完整链条。

## 1. 机制与诱骗面综述

2026 年 7 月 27 日，卡巴斯基（Kaspersky）发布 macOS ClickFix 攻击深度解析，完整呈现 Atomic macOS Stealer（AMOS）在桌面端从假系统认证窗口到硬件钱包掉包的全景收割链。攻击者借 ClickFix 诱导用户在 Terminal 运行恶意命令落地载荷后，立即弹出高仿 macOS 原生系统认证窗口骗取管理员/登录密码以获取更高系统权限，随即横扫 8 款 Chromium 内核浏览器（Chrome/Edge/Brave/Opera/Arc/Vivaldi/CocCoc/Yandex）与 5 款 Firefox 内核浏览器（LibreWolf/SeaMonkey/Tor/Waterfox/Zen）的 Cookie、密码、自动填充与银行卡数据，同步窃取 PDF/TXT/RTF 文档、Exodus/Electrum/Tonkeeper 等 11 款桌面钱包、超 200 款加密浏览器扩展、Telegram/Discord、Safari Cookie、Apple Notes 与 Apple Keychain；更具破坏性的是，木马还会原地将正版 Ledger Wallet 与 Trezor Suite 硬件钱包客户端替换为恶意钓鱼版本以持续套取助记词。

## 2. 端侧四阶段交互链

1. **入口诱骗（macOS ClickFix 终端粘贴）**：受害者在钓鱼网页按提示复制恶意命令粘贴至 Terminal 执行，绕开常规下载隔离与 Gatekeeper 弹窗。
2. **假系统认证窗套密提权**：恶意载荷弹出高度逼真的伪造 macOS 系统认证对话框，诱导用户心甘情愿输入系统登录密码以解锁钥匙串与扩展权限。
3. **13 浏览器 + 200 扩展 + 苹果生态全量打包**：一次性掠夺 13 款主流与小众浏览器凭据/银行卡/Cookie、11 款桌面加密钱包、200+ 加密扩展、Telegram/Discord、本地文档及 Safari/Apple Notes/Apple Keychain，全部打入 ZIP 压缩包上传 C2。
4. **正版硬件钱包客户端原地掉包（Ledger / Trezor）**：将受害者 `/Applications` 中合法的 Ledger Wallet 与 Trezor Suite 应用直接替换为木马化仿冒版，待用户下次管理冷钱包时精准钓鱼骗取恢复助记词。

## 3. 核心要点提炼

- **覆盖范围罕见全面（13 浏览器 + 11 桌面钱包 + 200+ 扩展 + 苹果全套）**：连 Tor Browser、Zen Browser、Apple Notes 与本地 PDF/RTF 文档均被纳入收割清单。
- **硬件钱包配套软件原地掉包打破冷钱包安全神话**：即便资产存于 Ledger/Trezor 硬件设备，被替换的桌面端假 App 仍会持续诱导用户输入助记词完成盗币。
- **假 macOS 系统认证窗是撬开 Apple Keychain 的核心钥匙**：所有下游钥匙串与加密数据解密均依赖这一关键交互节点。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：建立 `/Applications` 下 Ledger Wallet、Trezor Suite 等硬件钱包客户端的代码签名完整性校验基线，一旦发现签名漂移或被未公证二进制覆盖即刻告警。
- **HSDR（高危行为动态审计）**：通过 macOS ESF 阻断非系统进程批量读取 13 款浏览器 Profile/Cookie 目录、Apple Notes 与 Keychain 数据库，并严禁非安装器进程覆盖替换 `/Applications/*.app` 目录。
- **page-tagger（端侧界面意图分类）**：在浏览器端拦截 ClickFix 终端指令诱导页；在桌面端识别非 `SecurityAgent` 拉起的仿冒系统认证密码弹窗。
- **3B Agent（端侧多模态语义研判）**：当终端监测到刚经终端启动的未知脚本弹窗索要密码并企图打包浏览器/钥匙串文件或修改 Ledger/Trezor 应用包时，直接判定为 AMOS 全量窃密并强制终止。

## 5. 一手验证来源

- [ClickFix on macOS: how Apple users are being scammed - Kaspersky](https://www.kaspersky.com/blog/macos-clickfix-attack/56187/)
