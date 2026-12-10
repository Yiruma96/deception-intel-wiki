# [事件] ToxicPanda 2.0、StreamRat、Albiriox 与 ClayRat 设备端无障碍欺诈与远控接管集群案

* **攻击类型**：高危权限诱导 · 移动银行木马与端侧欺诈（ODF / MaaS RAT）
* **活跃时间与地区**：2024 年末至 2026 年 10 月集中披露（Cleafy 2024-11、2025-11；Zimperium 2025-12；ThreatFabric 2026-09；CyCraft 2026-10） · 覆盖欧洲（西班牙、奥地利等）、俄罗斯、拉美及全球 16 国：`ToxicPanda 2.0` 覆盖 349 家金融机构与 140 余款 PIN 目标应用；`StreamRat` 借 Meta/TikTok 广告在 2026-06-11 至 2026-07-03 触达约 57 万西班牙语潜在受害者；`Albiriox` 以每月 650–720 美元 MaaS 模式运作并硬编码监控超 400 款全球金融与加密应用；`ClayRat v3.0.8` 短期内涌现超 700 个独立 APK 及 25 个以上钓鱼域名
* **涉事软件与样本**：
  * **ToxicPanda 2.0**：C2 面板 `cctvv2[.]com/panel`、`www.v17001[.]com/panel`、`www.w17907[.]com/panel`、`g8688808[.]com`；分发节点含 Amazon AWS S3 桶（`xcmtxc1oam1.s3.ap-south-1.amazonaws.com`、`ui920fht4m1.s3.mx-central-1.amazonaws.com`、`osy4u8pmu.s3.ap-southeast-1.amazonaws.com`、`ejjsi5fbl.s3.ap-southeast-1.amazonaws.com`、`svhc5arco.s3.ap-southeast-1.amazonaws.com`）、仿冒下载域 `googleplaydown[.]com/dUyFpz0Ai7Sp` 及 Telegram Bot 文件链接（`file_22526.apk`、`file_1389.apk`）
  * **StreamRat**（同团伙亦运营 `GodFather` 与 `Mirax`）：伪装免费电视流媒体 `"Steamtv Esp"`；Dropper `StrεαmTV Pro`（包名 `io.base.one887`，SHA-256 `e0714788b4e2518b0d9d4cbf18c7217bb97718e01689d77338f1cc4a230fcb6c`）；载荷 `Sistema de vídeo`（包名 `io.meat.hint`，SHA-256 `ba83cc3c9535690191018edf73ca5c6001609df9919462796aa2e551f142e4d3`；C2 `45.147.28[.]59`、`193.32.2[.]245`）
  * **Albiriox**（集成 `Golden Crypt` 加密构建器）：伪装奥地利商超 `PENNY`（Dropper 包名 `com.example.myapplication`，MD5 `b6bae028ce6b0eff784de1c5e766ee33`、`61b59eb41c0ae7fc94f800812860b22a`、`f09b82182a5935a27566cdb570ce668f`）；主载荷 `nmz.nmz`（包名 `com.nmz.nmz`，MD5 `f5b501e3d766f3024eb532893acc8c6c`；C2 `194.32.79.94:5555`）；仿冒商店分发域 `google-app-download[.]download`、`google-get[.]download`、`google-aplication[.]download`、`play.google-get[.]store`、`google-app-get[.]com`、`google-get-app[.]com`、`google-app-install[.]com`
  * **ClayRat v3.0.8**：伪装 YouTube、WhatsApp、车载诊断 `Car Scanner ELM`、俄罗斯打车/停车应用及本地连接稳定器，借 25+ 钓鱼域与 Dropbox 分发

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：广告、短信与云存储多通道引流及两阶段侧载

* **行为序列与强迫交互**：
  1. **ToxicPanda 2.0**：借助 AWS S3 存储桶、仿冒 Play 下载页及 Telegram Bot 文件直链投递 Dropper，规避传统恶意域名黑名单。
  2. **StreamRat**：在 Facebook、Instagram 与 TikTok 投放免费电视流媒体 `"Steamtv Esp"` 广告，引导西班牙语安卓用户进入钓鱼落地页；页面经 JS 校验系统后跳转至 `r1edmi.html`，根据来源应用（Instagram / TikTok / Facebook / 浏览器）定制展示 6 步 Chrome 侧载与无障碍授权图文教程，并从关联 GitHub 仓库拉取 `app.apk`。
  3. **Albiriox**：面向奥地利用户群发含短链的钓鱼短信，早期直连德语高仿 Google Play 商店页伪装 `"Penny Market"` 诱导下载 Dropper；后续升级为四步促销“幸运转盘”与加油品牌筛选页，校验并收集奥地利手机号（`isValidAustrianNumber`）后回传 Telegram Bot，宣称将通过 WhatsApp 发送下载链接。
  4. **ClayRat v3.0.8**：依托 25 余个钓鱼站与 Dropbox 云盘伪装热门视频、通讯与本地出行工具诱导侧载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * StreamRat 钓鱼页 `r1edmi.html` 以解锁免费流媒体服务为名，分 6 步指导用户开启 Chrome「允许安装未知来源应用」并启用无障碍服务。
> * Albiriox 促销落地页以 `"wheel of fortune"`（幸运转盘）活动为饵要求输入奥地利手机号，并提示下载链接将 `"via WhatsApp"`（通过 WhatsApp）发送，稍后有专人联系。

#### 阶段 2：空洞 VPN 断网、劫持默认桌面与诱导安装二阶段载荷

* **行为序列与强迫交互**：
  1. **VPN 黑洞屏蔽云查杀（ToxicPanda 2.0 / StreamRat）**：ToxicPanda 2.0 借 WebView 假安装界面先骗取本地 VPN 权限阻断 Google Play / Play Services 通信，再解密 `assets/` 内载荷；StreamRat Dropper 依次加载 `Set_launcher.html`（强制诱导设为默认主屏幕桌面，按 Home 键即强制回弹至安装流）、`Vpn_required.html`（建立将自身排除在外的空洞 VPN 掐断全机其他应用联网以干扰 Play Protect 云校验）与 `Index.html`（下载 `update_{timestamp}.apk` 至公共 Downloads 目录并经会话式安装器释放主载荷）。
  2. **假更新催促放行未知应用（Albiriox）**：伪装 `PENNY` 的 Dropper 启动后立即弹出虚假系统更新界面，施压受害者授予「安装未知应用」权限，继而通过 `JSONPacker` 动态释放主载荷 `Albiriox`。
  3. **双高权阶梯诱导（ClayRat v3.0.8）**：经 `AES/CBC` 解包后先索取「默认短信应用」权限，随即引导受害者开启无障碍服务，并自动模拟点击直接禁用 Google Play Store 以削弱 Play Protect 防护。
* **真实诱骗原话 / 界面文案**：

> **【ToxicPanda 2.0 设备管理器授权诱骗原话（`admSet`）】**
> * `"System service requires administrator privileges."`（系统服务需要管理员权限。）

#### 阶段 3：无障碍自动化提权、跨 OEM 保活与反卸载锁死

* **行为序列与强迫交互**：
  1. **ToxicPanda 2.0**：取得无障碍权限后，利用 `<catAllViewSwitch>` 与 `<autoBoot>` 识别厂商（小米、三星、OPPO、Vivo、华为）自动点击「允许 / 不优化」并进入 MIUI 安全中心、三星智能管理器加白；进一步自动进入「关于手机」连点 7 次版本号开启开发者选项与无线调试，抓取 6 位配对码与端口完成本地 ADB（`127.0.0.1`）SPAKE2 配对，获取 `shell` 级提权；同时借假 `"System Update"` 全屏遮罩隐匿后台动作。
  2. **StreamRat**：主载荷获无障碍授权后解除 Dropper 的默认桌面与断网 VPN，随即通过无障碍自动同意 `MediaProjection` 全屏录制弹窗（共享全部应用而非单应用），并启用防卸载保护。
  3. **ClayRat v3.0.8**：利用无障碍自动拦截并模拟按键操作，阻止受害者关机或卸载恶意程序，同时监听 SystemUI/Keyguard 捕获设备解锁 PIN、密码与手势图案（保存至 `lock_password_storage`）以备 `auto_unlock` 自动解锁。
* **真实诱骗原话 / 界面文案**：

> **【全屏遮蔽伪装界面文案（ToxicPanda 2.0 / StreamRat / Albiriox / ClayRat 共性）】**
> * `"System Update"`（系统更新）

#### 阶段 4：多模远控控屏、覆盖层窃密与端侧实时欺诈（ODF）

* **行为序列与强迫交互**：
  1. **实时屏幕与节点流控**：
     * **StreamRat** 支持 `MediaProjection` VNC 与无障碍 `takeScreenshot()`（200ms 间隔）隐蔽 HVNC 双模式，并配合基于 `AccessibilityNodeInfo` 节点树的文本式还原视图，以 Adler-32 校验去重压缩回传；叠加 98% 黑屏、假系统更新或自定义 HTML 遮蔽用户视野，同时通过 `maintenance_check`/`injection_check` 动态触发 WebView 钓鱼覆盖层（JS 接口 `saveAndClose` 回传表单）。
     * **Albiriox** 在常规 VNC 之外提供 `AC VNC`（无障碍节点流），直接绕过银行与加密应用设置的 `FLAG_SECURE` 防截屏保护；结合全屏黑屏、假系统更新及针对 400+ 硬编码金融目标的覆盖层执行本机转账欺诈。
     * **ClayRat v3.0.8** 通过 `turbo_screen` 启动 `MediaProjection` 录屏回传（WebSocket 标识 `ClayRemoteDesktop`），并新增 `send_push_notification` 伪造可交互通知骗取用户直接回复凭据，同时窃取全部活动通知、短信、通话记录与前置摄像头照片，并可展示黑屏、假更新/电量及 4 位 PIN 覆盖页。
     * **ToxicPanda 2.0** 针对 349 家金融机构下发 HTML 钓鱼页、对 140+ 应用部署透明触摸层窃取 PIN、仿冒原生锁屏窃密，并可调用 `<admPwd>`（`DevicePolicyManager.resetPassword()`）强行改密锁机阻止受害者干预。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **分阶段解包与防静态检测**：四大样本均采用 Dropper 分离设计（ToxicPanda 2.0 与 ClayRat v3.0.8 分别在 `assets/` 内加密存储核心载荷并运行时解密；Albiriox 结合 `JSONPacker` 与地下加密服务 `Golden Crypt` 规避查杀；StreamRat Dropper 通过内置 HTML/JS 多页状态机协调桌面劫持、黑洞 VPN 与会话式安装）。
* **绕过防截屏与多协议 C2 架构**：
  * **ToxicPanda 2.0**：HTTPS 握手升级持久化 WebSocket，载荷采用硬编码密钥的 `AES-ECB` 加密，支持 167 条远控指令与本地 ADB SPAKE2 提权逻辑。
  * **StreamRat**：自定义 WebSocket 二进制/文本 RPC 协议（握手携带 `X-Device-Id`、`X-Device-Model`、`X-Api-Level`），对 WebP 帧与 JSON UI 节点树均实施 Adler-32 去重优化，后台面板按 `user`/`supervisor`/`admin` 分权体现成熟 MaaS 化架构。
  * **Albiriox**：目标库硬编码于 `AppInfos` 类（400+ 应用），采用未加密 TCP Socket 传输 JSON 指令与 Ping/Pong 心跳，凭无障碍节点重绘（`AC VNC`）绕过 `FLAG_SECURE` 限制。
  * **ClayRat v3.0.8**：整合默认短信权限与无障碍服务，结合 `onNotificationPosted()` 通知监听、SystemUI 锁屏凭据记录与 WebSocket 远控桌面实现全维度监视与自动解锁。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CyCraft: ToxicPanda 2.0 Goes Global (2026-10-14)](https://www.cycraft.com/en/post/toxicpanda-en-20261014)
  * [Cleafy: ToxicPanda Android Banking Trojan (2024-11-04)](https://www.cleafy.com/cleafy-labs/toxicpanda-a-new-android-banking-trojan-from-asia-hit-europe-and-latam)
  * [ThreatFabric: Uncovering StreamRat (2026-09-02)](https://www.threatfabric.com/blogs/from-meta-ads-to-full-device-takeover-uncovering-streamrat)
  * [Cleafy: Albiriox Exposed (2025-11-27)](https://www.cleafy.com/cleafy-labs/albiriox-rat-mobile-malware-targeting-global-finance-and-crypto-wallets)
  * [Zimperium: Return of ClayRat (2025-12-04)](https://zimperium.com/blog/return-of-clayrat-expanded-features-and-techniques)
