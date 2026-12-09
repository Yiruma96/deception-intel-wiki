# [事件] HackTricks解析安卓后渗透三大绕过机制：会话式安装器绕过受限设置、默认桌面劫持与选择性VpnService黑洞胁迫链

* **攻击类型**：Android 13+ 安装与授权安全边界绕过 · 会话式 `PackageInstaller` 规避受限设置 + `ROLE_HOME` 默认桌面锁死诱导流 + 选择性 `VpnService` 断网黑洞胁迫 + 后渗透权限扩权与隐蔽加载链
* **活跃时间与地区**：Android 后渗透与移动攻防技术总览（综合 `SecuriDropper`、`SarangTrap`、`Octagon`、`cifrat`、`RatOn`、`Herodotus`、`Rokarolla`、`Copybara`、`Kimwolf`、`StreamRat` 等跨年实战案例） · 全球 Android 终端（含印度能源补贴钓鱼、欧洲网银冒充与廉价 OEM 电视盒子等场景）
* **涉事软件与样本**：
  * **代表案例与家族**：`SecuriDropper`、`SarangTrap`、`Octagon`、`cifrat`、`RatOn`、`Herodotus`、`Rokarolla`、`Copybara`、`Kimwolf`、`StreamRat`、`NFSkate`
  * **涉及核心系统机制与角色**：`PackageInstaller`（会话安装 API）、Android 13 受限设置（Restricted Settings）、`ROLE_HOME`（默认主屏幕角色）、`VpnService`、`RoleManager`（`android.app.role.SMS` / `call_screening`）、`AccessibilityService`、`DevicePolicyManager`、`Firebase Cloud Messaging (FCM)`
  * **典型目标应用与伪装**：`Google Play`（`com.android.vending`）、银行及加密钱包应用（`MetaMask`、`Trust Wallet`、`Blockchain.com`、`Phantom`）、系统服务伪装名（`"安全更新"`、`netd_services`、`tv_helper`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱骗下载投放器，借助会话式 `PackageInstaller` 绕过受限设置

* **行为序列与强迫交互**：
  1. 攻击者通过钓鱼网站、社交媒体视频短链（如 YouTube 说明引导至 GitHub Pages / Replit 动态页面）或虚假应用下载页投递一阶段投放器（Dropper）。部分样本在首屏设置 C2 邀请码门控或 SIM 卡运营商（MCC/MNC）校验，未通过校验则维持无害外观以规避沙箱分析。
  2. 针对 Android 13 为侧载应用引入的“受限设置”（默认灰显禁用无障碍与通知监听开关），投放器采用与正规应用商店相同的会话式 `PackageInstaller` 接口（`createSession` / `openSession`）或 WebView 原生桥接将内嵌 `assets/` 或 `res/raw/` 二阶段载荷安装至设备，使系统将其误判为商店来源从而直接解除受限设置封锁。
* **真实诱骗原话 / 界面文案**：原文记录部分投放载荷以通用名称（如 `"安全更新"`）或下载按钮（`"Install"`）伪装诱导点击安装，未披露完整中文弹窗对话原文。

#### 阶段 2：劫持 `ROLE_HOME` 默认桌面角色，锁死安装引导退出路径

* **行为序列与强迫交互**：
  1. 在二阶段安装或权限引导过程中，投放器声明主屏幕意图过滤器并诱导受害者将其设为默认桌面启动器（`ROLE_HOME`），通过本地 HTML 页面承载分步授权操作。
  2. 一旦设为默认桌面，受害者每次试图按下系统 HOME 键退出都会被强制拉回攻击者的 HTML 授权界面，形成交互闭环；待子载荷成功获取无障碍权限后，投放器主动释放 Home 角色以恢复表面正常。
* **真实诱骗原话 / 界面文案**：原文未披露本地 HTML 引导界面的逐字文案，仅载明其以分步界面承载同意与安装步骤。

#### 阶段 3：滥用选择性 `VpnService` 黑洞制造断网假象，胁迫完成授权

* **行为序列与强迫交互**：
  1. 投放器在引导流程中调用 `VpnService.prepare()` 诱骗用户批准合法 VPN 连接，随后配置全局 IPv4/IPv6 默认路由（`0.0.0.0/0` 与 `::/0`）并调用 `addDisallowedApplication()` 将自身及关键载荷排除在隧道之外。
  2. 恶意 VPN 从 TUN 接口读取其他应用的网络数据包后直接丢弃不予转发（或窄范围仅将 Google Play 商店 `com.android.vending` 流量导入长达 240 秒的黑洞并高频轮询未知来源授权状态）。此举迫使受害者因设备“断网”不得不按提示完成未知来源或无障碍授权，同时阻断云端安全组件在安装窗口期上报检出。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（断网胁迫横幅提示）】**
> * 投放器在制造其余应用离线假象的同时，通过常驻通知或伪造的 `"complete installation"`（完成安装）提示横幅向用户施压，迫使其返回安装程序继续完成后续高危授权；另有印度 UPI 钓鱼变体在 WebView 支付页诱导用户执行 `"支付 ₹1 / UPI-Lite"` 验证以窃取凭据与 PIN。

#### 阶段 4：无障碍与默认角色接管、反检测自动化盗刷及持久化驻留

* **行为序列与强迫交互**：
  1. 子载荷获取无障碍或借助 `RoleManager` 骗取默认短信（`android.app.role.SMS`）与来电筛选角色后，利用全屏可调透明度的 `TYPE_ACCESSIBILITY_OVERLAY` 覆盖层或隐藏 WebView 遮罩真实业务操作，同时自动同意后续权限并压制银行风险提示来电。
  2. 执行自动化转账或窃密时，部分木马采用拟人化随机间隔逐字符输入规避行为生物识别检测，或借定期屏幕截图校验和与节点树序列化实现无需请求 `MediaProjection` 的低带宽伪 VNC 监控，亦或通过隐蔽音频前台服务、系统 `AccountManager` 定期同步及可写 OEM 属性等方式维持长期驻留。
* **真实诱骗原话 / 界面文案**：本阶段主要在遮罩、后台隐藏 WebView 或系统角色自动审批下完成，原文未披露额外前段社工话术。

---

### 真实样本静态逆向与代码对抗特征

* **受限设置绕过与胁迫组合特征**：
  * **安装器绕过链**：申请 `REQUEST_INSTALL_PACKAGES` 并调用 `PackageInstaller` 会话接口写入内嵌包后，紧随跳转 `ACTION_ACCESSIBILITY_SETTINGS` 或 `ACTION_NOTIFICATION_LISTENER_SETTINGS`（如 `SecuriDropper`、`Octagon`、`cifrat`）。
  * **桌面锁死与 VPN 黑洞**：同一 APK 内同时出现 `ROLE_HOME` / `CATEGORY_HOME`、WebView 引导与无障碍状态轮询；或同时存在 `VpnService`、`addDisallowedApplication`（或针对 `com.android.vending` 的 `addAllowedApplication` 240 秒定时黑洞）与缺少套接字输出转发路径的 TUN 读取逻辑。
* **分阶段无文件加载与解析器差异对抗**：
  * **内存与反射加载**：包含通过原生 `.so` 调用 `InMemoryDexClassLoader` 加载内存 DEX、重写 `Application.attachBaseContext()` 反射合并 `DexPathList`/`dexElements`、使用伪造 `.ttf`/`.svg`/媒体后缀承载加密包、按每次安装动态生成签名密钥绑定加密，以及检测 `/proc/self/maps` 中调试库实现反分析。
  * **ZIP 解析器差异（`Copybara` 模式）**：刻意构造本地文件头与中央目录不一致、超长路径或 `classes.dex/` 目录文件冲突的畸形 APK，使不同静态分析器视图不一致从而逃避自动化审查。
* **静态与动态排查要点**：
  * 对比清单静态声明权限与运行时权限差异，借助多工具及 `apkInspector` 核查 ZIP 头部与路径冲突。
  * 审计 `addJavascriptInterface` 暴露的原生安装器方法、SQLite 驱动的包名到钓鱼 HTML 映射表、以及无 `MediaProjection` 授权却频繁触发截图压缩与 `AccessibilityService.takeScreenshot()` 的隐蔽远控链路；针对预装环境需核验 `/oem/customer.prop` 可写性与非商店来源的 `INSTALL_PACKAGES` 特权白名单。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Malware 后渗透 - HackTricks](https://hacktricks.wiki/zh/generic-methodologies-and-resources/basic-forensic-methodology/android-malware-post-exploitation.html)
