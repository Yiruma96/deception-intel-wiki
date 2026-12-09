# [事件] Google Play百万下载满分虚假免费VPN盗用Windscribe客户凭据维持真实VpnService翻墙假象窃密案

* **攻击类型**：高危权限诱导与供应链/商店排行操纵 · 收购翻新历史商店条目并借水军刷榜伪造“百万下载 + 5.0 满分”背书，诱导用户授予 Android VPN 隧道连接权限后盗用第三方商业 VPN 被窃客户凭据维持“功能真实可用”假象以实施流量截留与付费欺诈（报告同步披露假冒 VPN 侧载银行木马、投毒搜索桌面木马与恶意 VPN 浏览器扩展变体）
* **活跃时间与地区**：主案集中于 2025 年 7 月（报告汇总周期覆盖 2020 年至 2026 年 9 月）· 全球 Google Play 免费榜（`JetVPN` 展示超 100 万次下载、超 5,000 条五星投票但零文字评价，实际在 Windscribe 服务端日志观测连接用户不足 100 人，高峰期冲至 Google Play 免费总榜第 5 名、此前一度居第 8 名；`Hizen VPN` 一度升至免费榜第 6 名）；关联变体波及西班牙、意大利及全球多平台用户（`Klopatra` 感染超 3,000 台设备，`FreeVPN.One` 安装超 10 万次，`GhostPoster` 首轮 17 款 Firefox 扩展感染超 5 万用户、LayerX 关联 Chrome/Edge/Firefox 另有 17 款扩展累计安装超 84 万次，DomainTools 发现逾 100 款假冒品牌 Chrome 扩展）
* **涉事软件与样本**：
  * **核心涉案应用（Google Play 寄生盗用凭据案）**：`JetVPN`（由一款无关相框应用商店条目被收购或改造更名而来，继承百万下载量，售卖付费升级并盗用 Windscribe 与 Private Internet Access [PIA] 被窃凭据接入服务器，后被 Google 下架）、`Hizen VPN`（无官网与社交账号、充斥广告且几乎无法使用的刷榜应用，后被 Google 下架）
  * **高危权限与系统交互特征**：在 Android 端以普通 VPN 连接请求（standard VPN connection prompt）接管全机流量隧道；部分侧载恶意 VPN 变体（如 `Mobdro Pro IP TV + VPN`）进一步索取 Android 无障碍服务（Accessibility）、允许安装未知应用（`"Install unknown apps"`）与覆盖受限设置（override restricted settings）
  * **关联恶意 VPN 变体与家族**：
    * Android 侧载银行木马：`Mobdro Pro IP TV + VPN`（内嵌 `Klopatra` 银行木马，滥用无障碍权限盗刷银行账户）
    * 桌面端投毒/仿冒安装器：`PLAYFULGHOST`（Windows 后门，仿冒 `LetsVPN` 等安装器经搜索引擎投毒分发，支持键盘记录、录屏录音与完全远程控制）、`Storm-2561` 团伙仿冒企业 VPN 客户端（`Fortinet`、`Ivanti`、`Cisco`，托管于 GitHub 并使用已被吊销的合法代码签名证书）、2020 年仿冒 `Windscribe` 安装器（捆绑 `Bladabindi` 后门）
    * 恶意 VPN 浏览器扩展：`FreeVPN.One`（Chrome Web Store 曾获 `"Featured"` 徽章，静默更新后对含网银在内的所有访问网页截图外传）、`GhostPoster`（含 Firefox 扩展 `Free VPN Forever`，将恶意代码隐藏于扩展 Logo 图片文件中）、假冒 `FortiVPN` Chrome 扩展（窃取 Cookie 劫持会话）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：收购老旧商店条目与水军刷榜伪造“百万口碑”引流

* **行为序列与强迫交互**：
  1. **主案（JetVPN / Hizen VPN，2025 年 7 月）**：攻击者收购或接管一款原本与 VPN 无关的相框应用（picture-frame app）在 Google Play 上的历史条目，将其改头换面更名为 `JetVPN`，从而直接继承原应用累计超过 100 万次的下载量显示。
  2. 攻击者利用水军刷榜机房（bot farms）在短期内狂刷超过 5,000 条五星评分、同时文字评论数为零，把无官网、无真实研发团队背书的 `JetVPN` 推上 Google Play 免费总榜第 8 名（在媒体曝光后仍继续涌入刷榜评分，甚至一度升至第 5 名），同期同类广告刷榜应用 `Hizen VPN` 也冲上免费榜第 6 名。
  3. **关联引流变体**：在其他 VPN 诈骗链路中，攻击者还通过搜索引擎投毒（poisoned search results）将伪造的下载站或 GitHub 托管页排在官方之前（如 `PLAYFULGHOST` 仿冒 `LetsVPN`、`Storm-2561` 仿冒 `Fortinet`/`Ivanti`/`Cisco`），通过钓鱼邮件发送“天价续费账单”制造恐慌，或利用第三方折扣站兜售 30–60 美元“终身会员”、2 美元盗号共享账号以及“免费无限流量”承诺吸引下载。
* **真实诱骗原话 / 界面文案**：

> **【涉诈应用商店包装与营销诱饵文案】**
> * `"free"` / `"free, unlimited"`（直译：“免费” / “免费、不限量”）
> * `"premium"`（直译：“高级版”——`JetVPN` 在免费版界面内推销的付费升级套餐）
> * `"We keep zero logs"`（直译：“我们保留零日志”——虚假无日志宣传话术）
> * `"premium VPN for $2"`（直译：“仅需 2 美元的高级 VPN”——盗号或捆绑破解木马的灰产低价诱饵）
> * `"your VPN subscription renewed for $399"`（直译：“您的 VPN 订阅已续费 399 美元”——假冒续费发票钓鱼邮件中的恐吓文案，诱导受害者拨打假客服电话）

#### 阶段 2：诱导授予系统 VPN 隧道权限（部分侧载变体追加无障碍与拆盾引导）

* **行为序列与强迫交互**：
  1. 受害者在 Google Play 榜单信任“超 100 万下载 + 5.0 满分”表象并安装 `JetVPN` 后，打开应用点击连接按钮，随即面对 Android 系统弹出的标准 VPN 连接确认弹窗并点击批准，将设备全局网络流量路由至该应用控制的隧道接口。
  2. 在非商店渠道的恶意 VPN 侧载变体（如 `Mobdro Pro IP TV + VPN`）中，应用在安装前后进一步诱导用户开启 `"Install unknown apps"`（允许安装未知应用）、覆盖受限设置（override restricted settings）并授予 Android 无障碍服务（Accessibility）权限，突破系统对高敏权限的隔离防护。
  3. 在桌面端投毒变体 `Storm-2561` 中，用户从 GitHub 下载带有已被吊销但表面合法的代码签名证书的假企业 VPN 安装器后，软件会弹出高度逼真的企业 VPN 登录框诱导输入工作凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Storm-2561` 假冒企业 VPN 客户端在骗取用户提交工作账号密码后，会在界面弹出一条伪造的错误提示（a bogus error message），随后将受害者重定向至真实厂商官方网站，使受害者误以为只是连接故障而不会怀疑已遭窃密。

#### 阶段 3：盗用商业 VPN 被窃凭据维持“可用假象”并截留用户流量

* **行为序列与强迫交互**：
  1. `JetVPN` 控制用户设备的全局 VPN 连接后，在后台静默使用从其他渠道撞库或窃取的正规 Windscribe 付费客户账户凭据，将受害者流量接入 Windscribe 真实商业 VPN 服务器，使界面上的“加速/翻墙”功能表现得完全正常，从而打消用户疑虑。
  2. Windscribe 发现异常后封禁了被盗客户账户，`JetVPN` 随即切换使用第二批被盗 Windscribe 凭据；Windscribe 再次封禁后，`JetVPN` 转向寄生盗用 Private Internet Access（PIA）的服务器基础设施（且在此期间即便真实连接功能已被封禁瘫痪，其商店页仍在夜间新增数百条机器人五星好评）。
  3. 当被媒体追问时，`JetVPN` 运营方辩称是第三方 `"white-label VPN"`（白牌 VPN）供应商在未经其知情的情况下提供了 Windscribe 与 PIA 服务器资源；最终 Google 从 Play 商店彻底下架了 `JetVPN` 与 `Hizen VPN`（但已流出包体仍可能留存于第三方 APK 镜像站）。
* **真实诱骗原话 / 界面文案**：

> **【涉事运营方对外辩解原话】**
> * `"white-label VPN"`（直译：“白牌 VPN”——`JetVPN` 被曝光寄生盗用 Windscribe 与 PIA 基础设施后向记者抛出的甩锅托词）

#### 阶段 4：隧道前后明文窥探、凭据与 Cookie 窃密及退订陷阱收割

* **行为序列与强迫交互**：
  1. **本地流量截留与断链裸奔风险**：尽管底层服务器属于正规厂商，但由于设备端的 VPN 应用由攻击者完全控制，恶意 App 可在流量进入加密隧道之前直接在端侧查看、记录或篡改用户的全量浏览数据；一旦被盗凭据遭封禁，隧道瞬间断开，若未开启 Kill Switch，用户真实流量与 IP 将直接暴露。
  2. **多端窃密变现与账单收割**：`Klopatra` 变体利用无障碍权限直接在西班牙、意大利等地受害者设备上盗刷银行账户；`FreeVPN.One` 与 `GhostPoster`、`FortiVPN` 等恶意浏览器扩展则截取包含网银页面在内的屏幕截图或窃取登录 Cookie 劫持会话；而部分商业欺诈型 VPN 则以低价试用诱导绑定银行卡，再以三倍高价自动续费并设置五层菜单迷宫阻碍取消订阅，持续扣款收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

*(注：原始网页内嵌两张网络梗图配图，非真实应用界面、聊天记录或攻击代码截图，按规范不予嵌入。)*

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [9 VPN Scams to Avoid in 2026 (And How We Caught a 1M+ Download Google Play VPN Red-Handed) - Windscribe](https://windscribe.com/blog/vpn-scams)
