# [事件] Rapid7 披露 Operation ASTERIX 语音社工加密盗币链（2026-08）：电话诱导安装仿冒 Trezor 与 Ledger macOS 假钱包 App

* **攻击类型**：跨渠道邮件与语音社工（Vishing）+ 仿冒桌面硬件钱包/开发工具诱导侧载（主要涉及初始访问、防御规避与凭据/资产窃取）
* **活跃时间与地区**：2026 年 8 月（Rapid7 Labs 通过攻击者暴露的 Web 目录发现，当时基础设施仍在运行或开发中） · 面向全球加密资产持有者，暴露服务器存有约 88.5 万条多国手机号（其中德国 316,002 条验证命中 43,066 个 Crypto.com 账号，命中率约 13.6%；另含波兰超 10 万条、香港、保加利亚、英美加及横跨 54 国的 Ledger 关联名单）；单一面板约两周内记录 20 次线索查询与 6 封定向钓鱼邮件，Binance 线索面板队列含 5,576 个已验证目标
* **涉事软件与样本**：仿冒客户端 `Trezor Suite`（伪造包 ID `com.electron.trezor-suite` v1.0.0，macOS Intel/Arm 与 Windows 共享 `app.asar` SHA-256 `ba9d459169a303067a4fe36c8b8582a5ea023b9c270dafe89613bab840501b19`；macOS arm64 启动器 `7073b2a3a34525c5969921dd17ef1fa5607af92be78b3fc6129cdea73216691a`、x64 `0f2c7194f1f577e73460db9ec2e75fc0c7f845588cbd4246333b7a4fbec90d9f`、Windows `961a398a5c71e837626b5fce68e44b14a5d220e3bd74a3d0ecd61a2762c38176`）、`Ledger Live`（`LedgerLive.dmg`、`LedgerLiveSetup.exe`）、`Exodus` 及高仿 `Claude Code` 文档站；钓鱼域名 `macos-claude[.]com`、`ledgerhelp[.]com`、`ledger[.]com[.]lv`、`36mcrypto[.]com`；回传依托 Telegram Bot API，邮件外发依托 Aliyun DirectMail 与 `ses-noreply[.]com`，语音外呼采用 Asterisk 与 3CX

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：批量账号校验与高价值目标画像构建

* **行为序列与强迫交互**：
  1. 攻击者收集约 88.5 万条多国手机号，借助代理池与自研批量校验工具向 Crypto.com、Kraken 等交易所接口探测号码是否绑定有效加密账户。
  2. 结合 54 国 Ledger 相关数据构建富化线索库（含姓名、手机号、邮箱、地区、交易所关联及部分支付卡信息），将目标精确收敛为已确认持币用户后再启动定向外联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Operation ASTERIX 从手机号线索获取、加密账号校验到邮件/语音外呼与助记词盗取的完整攻击链概览](../../../../assets/report_screenshots/p1_perm/www-rapid7-com-97c2411c55_882c7fd1.png)

#### 阶段 2：品牌钓鱼邮件与语音外呼双通道互证建信

* **行为序列与强迫交互**：
  1. 攻击者使用自建 Flask 面板生成高仿 Crypto.com、Binance 等机构的品牌 HTML 支持邮件，向目标发送伪造的客服工单编号（Case ID）与 6 位验证码。
  2. 随后通过 Asterisk 与 3CX 电话系统外呼目标，在人工通话中准确念出受害者姓名、邮箱、地区、交易所背景以及刚刚收到的邮件工单号与验证码，形成“邮件预告通话、通话复述验证码”的双通道互证，消解目标防备。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗分子冒充交易所或钱包官方客服，先经钓鱼邮件生成虚假支持工单与验证码，再在后续电话中报出目标个人信息及同一组工单验证码博取信任，继而以“保护账户（protecting their account）”或执行虚假安全核查为由，引导受害者安装仿冒钱包应用或输入恢复助记词。

![阶段 2 实景（报告原图）：Operation ASTERIX 邮件与语音双通道协同诱骗模型（依托共享 6 位验证码与工单号建立信任并导流至假钱包）](../../../../assets/report_screenshots/p1_perm/www-rapid7-com-97c2411c55_627f29f0.png)

#### 阶段 3：诱导绕过 Gatekeeper 侧载假钱包（及伪造开发文档投毒变体）

* **行为序列与强迫交互**：
  1. **语音指导绕过系统拦截**：在电话催促下，受害者下载未签名的仿冒 Trezor Suite、Ledger Live 或 Exodus 客户端；面对 macOS Gatekeeper 拦截，攻击者指导受害者通过右键选择“打开”等方式手动放行安装。
  2. **高仿文档站投毒路径**：除语音外呼外，团伙还搭建高度复刻官方快速入门页的伪造 Claude Code 站点（`macos-claude[.]com`），仅篡改 macOS 安装入口以在后台静默落盘并隐藏持久化假冒 Ledger Live，同时正常拉起官方 Claude Code 安装以掩盖异常。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 针对未签名的 macOS 仿冒钱包应用，攻击者指导受害者右键点击应用并选择“打开（Open）”以绕过 Gatekeeper 安全拦截。

#### 阶段 4：后台无感顶替正版钱包、诱导录入助记词与资产收割

* **行为序列与强迫交互**：
  1. 仿冒 Trezor Suite 启动后默认以 1×1 透明无边框窗口隐藏潜伏，拦截关闭与退出操作，并定时轮询检测正版 Trezor Suite 启动；当受害者自行打开真钱包时，假程序立即终止正版进程并将伪造界面置顶激活，令用户误信其为本人启动的官方客户端。
  2. 伪造恢复页支持 12/18/20/24 词 BIP39 助记词与可选口令输入，且在首次提交后故意展示伪造校验失败提示，诱导用户核对后再次完整输入以提高窃取准确率。
  3. 假程序将窃取的助记词、口令与受害者公网 IP 打包推送至攻击者 Telegram Bot，随后将页面跳转至 Trezor 官网以延缓察觉；同源假 Ledger Live（Windows 版）另内置剪贴板地址替换劫持，假 Exodus 则通过篡改前端脚本在安装后远程拉取恶意载荷。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Trezor 钱包恢复界面实景文案】**
> * `"Import your Trezor Wallet"`（导入您的 Trezor 钱包）
> * `"Trezor will restore your private keys and you will be able to access and manage your crypto. Your information stays offline only."`（Trezor 将恢复您的私钥，之后您即可访问和管理您的加密货币。您的信息仅保留在离线状态。）
> * `"Enter your recovery phrase"`（输入您的恢复助记词）
> * `"Enable automatic synchronization — Syncing balances, transactions, and addresses in the background."`（启用自动同步——在后台同步余额、交易与地址。）
> * `"Verify and Continue"`（验证并继续）

![阶段 4 实景（报告原图）：仿冒 Trezor 钱包界面（trezor_interface_v4.html），以“私钥仅离线恢复”和“后台自动同步”话术诱导录入 12/18/20/24 词助记词](../../../../assets/report_screenshots/p1_perm/www-rapid7-com-97c2411c55_fbf1aa22.png)

---

### 真实样本静态逆向与代码对抗特征

* **隐藏窗口与进程替换架构**：仿冒 Trezor Suite 基于 Electron 构建，主进程创建不可见无边框窗口并拦截常规关闭事件；后台持续扫描 `/Applications/` 目录下的正版钱包进程，触发时结束官方进程并唤起伪造界面完成“顶替”。此外，打包后直接替换了 `app.asar` 而未同步更新 Electron 完整性校验熔断哈希。
* **渲染隔离与多平台持久化**：伪造前端页面不直接发起外联，而是经预加载桥接将窃取的助记词移交主进程，由主进程获取公网 IP 后通过 Telegram Bot 外传。macOS 端通过用户级 LaunchAgent 实现开机自启与保活（部分 Ledger 变体配置隐藏 Dock 图标与隐藏目录属性）；Windows 版 Trezor 样本因平台配置分支实现缺陷，导致持久化与进程替换未实际触发，仅作为静态助记词采集界面运行。
* **AI 辅助开发与防御要点**：服务器残留会话日志显示攻击者广泛借助 AI 编程助手完成线索清洗、脚本排障、应用打包与代码混淆，并在遇到模型安全拒绝后尝试切换模型及构造越狱提示规避限制。端侧防御应严格校验证书签名与钱包应用完整性，阻断未签名应用终止正版钱包进程或注册异常持久化项，并在硬件钱包客户端出现本地录入助记词表单时发出高危阻断告警。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Operation ASTERIX: Anatomy of a Crypto Fraud Pipeline - Rapid7](https://www.rapid7.com/blog/post/tr-operation-asterix-crypto-fraud-vishing-phishing)
