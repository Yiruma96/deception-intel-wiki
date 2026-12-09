# [事件] 滥用Notion与Medium公开文档伪造Web3空投及补偿公告引流Drainer签名盗币案

* **攻击类型**：社交工程与品牌仿冒 · 加密货币钱包盗取（恶意签名授权 Drainer / 伪装初创软件信息窃取）
* **活跃时间与地区**：2022 年 11 月至 2025 年 7 月持续演化 · 全球范围 · Group-IB 披露 Inferno Drainer 关联逾 16,000 个钓鱼域名、仿冒超 100 个加密品牌并盗取至少 8,000 万美元资产；Darktrace 追踪的伪初创社工盗币行动延续至 2025 年中并波及多平台持币者
* **涉事软件与样本**：
  * **Inferno Drainer（诈骗即服务套件）**：托管于钓鱼页及早期 GitHub 账号，仿冒 Seaport、WalletConnect、Coinbase 等 Web3 协议脚本（如 `seaport.js`、`wallet-connect.js`、`coinbase.js`）
  * **伪 Web3/AI 初创社工行动（Darktrace 追踪）**：借 Notion、Medium、GitHub、GitBook 构建虚假项目（如 Pollens AI、Buzzu、Swox、Eternal Decay、Cloudsign 等），投递 Windows Electron 窃密安装程序（滥用被盗企业代码签名证书：Jiangyin Fengyuan Electronics Co., Ltd. 与 Paperbucketmdb ApS）及 macOS DMG（携带 Atomic Stealer 与持久化组件 `InstallerHelper.app`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：依托高信誉平台包装虚假品牌与社媒触达

* **行为序列与强迫交互**：
  1. **公开协作文档包装（Darktrace 披露）**：施害方批量虚构 AI、链游与 Web3 初创公司，盗用高粉丝蓝标 X（原 Twitter）账号冒充官方及员工，同时在 Notion 发布路线图与团队清单、在 Medium 发布产品博客、在 GitHub/GitBook 搬运改名开源代码并拼凑虚假投资人与工商登记链接，甚至篡改展会照片营造可信度。
  2. **空投/补偿钓鱼扩散（Group-IB 披露）**：Inferno Drainer 租户在 X、Discord 等社交渠道投放高仿代币项目页面，以独家空投、NFT 铸造奖励、平台被黑补偿或冻结资产解冻为诱饵吸引持币者。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼页空投/补偿核心标题（英文原词）】**
> * `"Exclusive airdrop"`（独家空投）
> * `"First ever company airdrop"` / `"Last company airdrop"` / `"The biggest airdrop"`（公司首次/最后一次/最大规模空投）
>
> **【原文转述话术】**
> * 钓鱼页宣称项目方曾遭黑客攻击或资产曾被冻结现已开放申领，诱导持币者连接钱包领取补偿或代币奖励。
> * 虚假初创员工通过 X、Telegram 或 Discord 私信受害者，提出以加密货币报酬邀请其试用测试版软件，并发送专属注册码。

#### 阶段 2：引导跳转仿冒前端或输入注册码下载载荷

* **行为序列与强迫交互**：
  1. **Drainer 钱包连接引流**：受害者点击高仿公告页的领取入口后，页面要求扫描二维码或通过仿冒 Web3 协议连接自托管加密钱包。
  2. **定向客户端下载**：在伪初创行动中，受害者按私信指引访问仿冒官网下载页并输入注册码，依操作系统下载 Windows Electron 安装程序或 macOS DMG 镜像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造安全校验与诱导恶意交易确认

* **行为序列与强迫交互**：
  1. **Drainer 资产评估与交易诱签**：连接钱包后，Inferno Drainer 自动检索价值最高且最易转移的链上资产；若钱包余额低于 100 美元则延迟触发，待用户切换高价值主钱包后再借仿冒协议发起恶意交易请求，诱导用户逐次确认授权。
  2. **桌面端假验证与静默执行**：Windows 恶意 Electron 应用启动后展示 Cloudflare 验证界面以掩护后台系统画像与令牌校验，校验通过后静默下载后续载荷；macOS 端则借 DMG 诱骗运行隐蔽二进制，触发系统环境检测与窃密流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：链上资产清仓与本地钱包/凭据窃取

* **行为序列与强迫交互**：
  1. **链上自动划转与分账**：一旦受害者在钱包弹窗确认签名，Drainer 即将代币与 NFT 划转至控制地址（Inferno Drainer 按开发者 20%、租户 80% 自动分成；由开发者代建托管页面时抽成可达 30%）。
  2. **端侧窃密与持久化监控**：桌面窃密程序（含 macOS Atomic Stealer）收集浏览器数据、加密钱包文件、Cookie 及本地文档打包回传，并部署常驻组件持续记录活动窗口与用户交互信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Web3 协议仿冒与防审查机制（Inferno Drainer）**：后端面板为每位租户按 UUID 独立生成定制化前端脚本，并配套分发仿冒 Seaport、WalletConnect 与 Coinbase 的协议脚本；钓鱼页面禁用鼠标右键与查看源码快捷键以阻碍受害者排查，同时通过最低资产阈值过滤测试用小额钱包。
* **跨平台隐蔽投递与反分析机制（Darktrace 追踪行动）**：Windows 端滥用被盗企业数字签名证书提升可信度，结合自定义协议令牌与硬件指纹校验按需下发二阶段载荷；macOS 端采用多层编码混淆脚本释放隐藏窃密主体，执行虚拟化沙箱检测（如 QEMU、VMware、Docker-OSX）并通过登录项配置维持持久化。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Crypto Wallets Continue to be Drained in Elaborate Social Media Scam - Darktrace](https://www.darktrace.com/blog/crypto-wallets-continue-to-be-drained-in-elaborate-social-media-scam)
  * [Inferno Drainer Scam: Crypto Wallet Draining Malware Explained - Group-IB](https://www.group-ib.com/blog/inferno-drainer)
