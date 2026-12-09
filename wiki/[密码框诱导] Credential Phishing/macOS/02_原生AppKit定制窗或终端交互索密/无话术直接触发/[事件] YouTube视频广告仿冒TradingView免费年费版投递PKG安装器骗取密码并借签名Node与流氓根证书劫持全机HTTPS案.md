# [事件] YouTube视频广告仿冒TradingView免费年费版投递PKG安装器骗取密码并借签名Node与流氓根证书劫持全机HTTPS案

* **攻击类型**：恶意广告与品牌仿冒投递 / 原生安装器提权与权限劫持 / 全机 HTTPS 中间人窃密
* **活跃时间与地区**：2026 年 7 月 26 日感染发生，后续 24 天分阶段投递载荷，SafeDep 于 2026 年 8 月披露 · 全球（通过付费 YouTube 视频内嵌广告投放；取证源自单个受感染 macOS 工作站，从点击广告至初始持久化落盘仅耗时约 2 分钟）
* **涉事软件与样本**：
  * 伪装品牌与载体：仿冒 TradingView 桌面端（安装包 `latest_v19.398.7_setup.pkg`，约 2 MB）及约 30 种语言本地化的伪装壳 `SystemUpdater.app`
  * 恶意家族归属：WEEVILPROXY / JSCEAL 的 macOS 移植变体（基于 Apple Developer ID 合法签名的 `Node.js` 运行时加载加密 V8 字节码缓存）
  * 关键域名与网络通道：引流跳转域名 `tradingview.15years-ultimate-utility.com`、`15th-anniversary-free.com`（推广视频 ID `jfTdpYsvVz0`）；主备 C2 域名 `velvetforge.net`、`cedarengine.com`（Cloudflare 前端）；本地 TLS 拦截代理 `127.0.0.1:49313`
  * 高危权限与代表指标：macOS `Installer.app` 管理员认证与 `sudo` 密码明文缓存（`/Users/Shared/.passwd`）、System Keychain 植入自签流氓 Root CA（SHA-256：`399BC8604CECB28415B8E759BF7AF20C90D69F84AEDFE9B2C06B30326109BB7F`）、辅助功能与屏幕录制权限劫持；持久化配置 `com.microsoft.service.systemhelperwatcher.v8mgfk.plist`（SHA-256：`98338c00c88b44cecbae876476b2c72d87daaa344f129488dacf0e0708a53218`）与引导脚本 `preload.js`（SHA-256：`3a85caeef685772499337f8bfcc5a11483057188d6958af8a3b28139cb2be0ae`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（YouTube 付费广告与品牌克隆落地页）

* **行为序列与强迫交互**：
  1. 2026 年 7 月 26 日 14:16:00（UTC），受害者在 YouTube 观看视频时点击攻击者付费投放的视频内嵌广告（Google Ads 活动 ID `24022739496`），跳转至攻击者上传的推广视频（`jfTdpYsvVz0`）。
  2. 9 秒后，受害者点击视频简介中的品牌仿冒子域链接 `tradingview.15years-ultimate-utility.com`，被重定向至落地页 `15th-anniversary-free.com`。落地页以 TradingView 15 周年免费福利为主题，无需终端命令粘贴即可诱导直接下载桌面安装器。
* **真实诱骗原话 / 界面文案**：

> **【YouTube 视频内嵌广告标题】**
> * `"FREE 1 Year TradingView Subscription Claim Now for Installing Desktop App"`（免费领取 1 年 TradingView 会员，立即安装桌面应用领取）
>
> **【仿冒落地页宣传主题】**
> * `"TradingView Lifetime Pro — 15th Anniversary"`（TradingView 终身专业版——15 周年纪念）

#### 阶段 2：诱导下载与原生安装器提权（`.pkg` 侧载与密码落盘）

* **行为序列与强迫交互**：
  1. 14:16:20（UTC），受害者从落地页下载约 2 MB 的 macOS 原生安装包 `latest_v19.398.7_setup.pkg` 并双击运行。
  2. 安装包借助高信任度的系统原生 `Installer.app` 流程弹出管理员认证框，诱骗受害者输入一次系统开机密码。
  3. 14:16:59 至 14:17（UTC），安装脚本将捕获的 `sudo` 密码明文写入全局可读路径 `/Users/Shared/.passwd`，植入伪装为微软服务的用户态 `LaunchAgent`，随后删除自身 `.pkg` 安装包以清理痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露安装向导内部具体文字，仅确认通过高信任度的系统原生 `Installer.app` 管理员密码弹窗骗取用户输入系统密码。

#### 阶段 3：分阶段载荷下发与隐私权限自动接管

* **行为序列与强迫交互**：
  1. 初始安装仅落地轻量化持久化与任务调度器；在随后 24 天内，C2 通过定时轮询通道分批投递合法签名的 `Node.js` 运行时、伪装应用壳 `SystemUpdater.app` 及加密核心载荷。
  2. 载荷利用明文缓存密码获取静默 root 权限，并通过辅助功能接口自动化定位并点击 Touch ID 与 TCC 隐私权限确认弹窗（匹配约 30 种语言本地化界面元素），同时借助专注模式（Focus）抑制系统通知以隐蔽提权过程。
* **真实诱骗原话 / 界面文案**：原文未披露面向用户的额外诱骗话术（此阶段依赖内置多语言界面自动化逻辑静默点过系统权限框，并利用 `SystemUpdater.app` 作为系统更新外壳掩护）。

#### 阶段 4：流氓根证书植入、全机 HTTPS 劫持与持久化收割

* **行为序列与强迫交互**：
  1. 恶意模块向 macOS System Keychain 写入攻击者自签的流氓 Root CA 并配置系统代理指向 `127.0.0.1:49313`，使主机所有遵循系统代理的 HTTPS 会话经由本地中间人代理解密后再转发。
  2. 同步窃取浏览器数据库、加密钱包扩展状态、系统钥匙串及密码应用保险库，并开启全局键盘记录与无屏显提示的虚拟显示录屏（`CGVirtualDisplay`）；若尝试终止进程或禁用启动项，退出自愈机制将自动重新激活持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：SafeDep 绘制的从 YouTube 恶意广告、仿冒 PKG 安装器到 LaunchAgent 持久化、V8 字节码内存加载及本地 HTTPS 代理劫持的端到端攻击模型](../../../../assets/report_screenshots/p1_perm/safedep-io-1aa21932ad_b217a1f6.png)

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽持久化与自愈调度机制**：恶意配置伪装为系统辅助服务，通过 `launchd` 实现登录自启、崩溃拉起与每 5 分钟周期触发；其调度脚本校验 `launchd` 运行环境变量及服务端伪装为 `application/pdf` 的响应类型，以规避人工分析与沙箱探测，并借响应类型充当远程开关。脚本对常见终止信号做了截获与重注册处理，在活跃会话中直接结束进程或禁用启动项会触发持久化自愈。
* **合法签名运行时代理与纯内存 V8 字节码执行**：工作目录内置带 Apple Developer ID 签名的官方 `Node.js` 二进制文件，利用其硬化运行时允许加载未签名库与即时编译（JIT）的授权特征，通过环境变量预加载混淆引导脚本。引导层在内存中以 AES-256-CBC 解密后续载荷并挂载模块扩展钩子，将约 18.6 MB 的预编译 V8 代码缓存直接载入虚拟机上下文运行，磁盘上不落盘可读明文业务源码，从而规避 Gatekeeper、公证检查与传统静态查杀。
* **多语言原生侧车模块（N-API）**：核心载荷加载多组通用 Mach-O 原生扩展，分别负责：基于 Rust 的键盘监控、虚拟屏隐蔽录屏、系统证书信任注入、系统代理改写及辅助功能自动化操作；基于 C++（Boost.Beast / OpenSSL）的本地 TLS 中间人代理；以及浏览器 SQLite 读取、本地任务队列与交互式 Shell 通道。C2 通信采用基于 WebSocket 的 tRPC 协议，携带主机磁盘 UUID 标识与 JWT 令牌，与 Windows 端 WEEVILPROXY / JSCEAL 家族高度同源。
* **端侧防御要点**：重点拦截安装器脚本向 `/Users/Shared/` 等公共目录落盘隐藏凭据文件、非授权修改 System Keychain 信任根证书与本地回环代理设置，以及合法签名 `Node.js` 进程通过预加载选项从隐蔽路径加载未知 V8 字节码缓存与原生模块的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [From YouTube Ad to Root: How a Fake TradingView PKG Installer Delivers a macOS Stealer & Rogue Root CA - SafeDep](https://safedep.io/blog/youtube-ad-fake-tradingview-macos-stealer)
