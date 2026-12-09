# [事件] 酒店与客机恶意 Wi-Fi 强制门户劫持（CaptiveCrunch 伪更新与设备码钓鱼）

* **攻击类型**：高危权限诱导 · 公共网络强制门户劫持、ClickFix 伪修复诱导与设备码钓鱼（涉及初始访问、凭据窃取与持久化）
* **活跃时间与地区**：2024 年 4 月（澳大利亚客舱 Evil Twin 案，2025 年 11 月 28 日宣判）至 2026 年 2 月—10 月（CaptiveCrunch 行动，2026 年 5 月起大规模爆发并于 9 月 29 日重启） · 全球多国商旅酒店、会议中心、机场及国内航班（ReliaQuest 实测覆盖美国多座城市、印度与沙特阿拉伯，受影响企业涵盖金融、法律、医疗、能源、零售与专业服务业；AFP 案件波及珀斯、墨尔本、阿德莱德机场及澳国内航班，涉案设备检出数千份私密影像，被告获刑 7 年 4 个月）
* **涉事软件与样本**：被劫持的酒店/会场 Captive Portal 网关及便携式 `WiFi Pineapple` 恶意热点；`Storm-2945`（`Midnight Blizzard` 下属行动簇）投递的 Go/Rust 远控木马 `CornFlake`（代表 SHA-256：`918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593`）、PowerShell 内存窃密器 `ChocoShell`（代表 SHA-256：`be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c`）与伪装为「CloudSync Console」的 `FruitStone` 控制端；仿冒微软在线服务域名（如 `ms365-live[.]com`、`ms365-device[.]com`、`owa-ms365[.]com`、`m365-owa[.]com`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：公共网络劫持与接触引流

* **行为序列与强迫交互**：
  1. **商旅酒店网关劫持（CaptiveCrunch / ReliaQuest 监测）**：攻击者入侵酒店及会议中心强制门户网关或上游托管服务设施，通过篡改 DHCP 分配的 DNS 解析实施响应伪造，并在约三分之一案例中伺机尝试 WPAD 自动代理劫持，在旅客连接免费 Wi-Fi 触发系统联网探测时将流量无感重定向至恶意基础设施。
  2. **机场与客舱 Evil Twin 热点（AFP 实案）**：2024 年 4 月前，一名 44 岁西澳男子在珀斯、墨尔本、阿德莱德机场及国内航班上携带便携式 `WiFi Pineapple`，被动监听旅客终端探测请求并即时克隆同名可信热点，诱导设备自动接入并弹出虚假免费 Wi-Fi 登录门户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：按端分流诱导下载或身份授权

* **行为序列与强迫交互**：
  1. **设备码钓鱼支线（Microsoft / ReliaQuest）**：自 2026 年 7 月起，部分劫持门户将商旅企业终端重定向至仿冒 Microsoft 365 的落地页，诱导受害者向微软官方登录入口填入攻击者发起的 Entra ID 设备码，在未点击钓鱼邮件的情况下完成对攻击者会话的 MFA 授权。
  2. **ClickFix 与伪更新投毒支线（Microsoft）**：面向 Windows 终端，门户借自动联网检查响应推送仿冒浏览器/操作系统更新，或呈现伪造「Windows 驱动修复工具」「Google 验证失败」等 ClickFix 引导页，诱导用户通过终端手工运行校验步骤或下载安装包；落地页同时针对 Android 设备提供引导下载安装 APK 的指引。
  3. **假 Wi-Fi 社交登录支线（AFP）**：客舱及机场虚假门户要求旅客输入电子邮箱或社交媒体账号密码以开通免费上网，提交后并未提供真实网络接入。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 微软报告披露，ClickFix 落地页伪装成 Windows 驱动修复工具与验证失败页面，声称自动修复或验证未通过，要求用户按步骤手工完成验证操作；另向系统推送伪装为浏览器或操作系统更新的恶意安装包，以及诱导输入设备码的微软登录引导。
> * 澳大利亚联邦警察通报披露，虚假免费 Wi-Fi 门户提示旅客使用邮箱或社交媒体账号登录以接入网络。

#### 阶段 3：伪造系统前台阻塞界面与权限驻留

* **行为序列与强迫交互**：
  1. 受害者执行恶意安装包后，`CornFlake` 以释放器模式在前台渲染高度逼真的原生系统进度窗口（构建时可在 Windows 更新、Windows 安全扫描、DirectX、VC++ 运行库、磁盘优化、网络诊断、浏览器更新与 PDF 阅读器共 8 类模板间切换），利用虚假耗时进度条阻止用户中断操作。
  2. 后台同步完成隐蔽落地与持久化驻留，并以伪装云同步服务掩护恶意进程；后续由内存态 `ChocoShell` 尝试提权（静默绕过失败时回退至可见 UAC 授权提示）以解锁高权限凭据采集能力。
* **真实诱骗原话 / 界面文案**：

> **【伪造 Windows 更新前台阻塞界面】**
> * `"Working on updates… Don’t turn off your computer"`（正在处理更新……请勿关闭计算机）
>
> **【伪造系统服务伪装文案】**
> * `"Cloud Sync Service"`（云同步服务）—— `"Synchronizes files with the cloud storage provider"`（与云存储提供商同步文件）

#### 阶段 4：云端凭据收割与长期窃密

* **行为序列与强迫交互**：
  1. **企业凭据与终端窃密（CaptiveCrunch）**：`ChocoShell` 采集多款 Chromium/Firefox 系浏览器的会话 Cookie 与保存密码、Microsoft 365 / Entra ID 单点登录令牌及本机无线网络凭据并回传；`CornFlake` 持续提供键盘记录、剪贴板监控、截屏、音视频采集、可移动介质监控、定向文件外传及远程交互控制。
  2. **私密账号盗取与销毁证据（AFP）**：嫌疑人利用截获的邮箱与社交凭据非法侵入多名女性受害者在线账号监控通信并窃取数千张私密照片与视频；2024 年 4 月 19 日警方扣押设备后，其试图删除 1,752 项云端数据并远程抹除手机，且非法访问雇主电脑窃听涉案保密会议。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`CornFlake` 远控架构**：采用 Go（后续迭代出 Rust 变体）编译，前台以多模板假进度窗实施视觉遮蔽，后台结合系统服务、注册表启动项、计划任务与守护例程实现冗余持久化；控制信道基于椭圆曲线临时密钥协商构建单次会话加密 JSON 协议，支持运行时热更新配置并通过本地接口衔接二阶段窃密模块。
* **`ChocoShell` 内存窃密机制**：以全内存 PowerShell 形式运行，集成反恶意软件扫描接口规避、基于时间差的沙箱检测及三级提权回退逻辑；通过系统令牌模拟、卷影副本读取及浏览器调试接口双路径绕过现代浏览器应用绑定加密（ABE），同步提取云端单点登录缓存令牌后清理痕迹。
* **`FruitStone` 控制端伪装**：单页 Web 管理面板整体伪装为企业云基础设施门户（`"CloudSync Console"` / `"Acuity Systems, Inc."`），内置多操作员会话审计、载荷定制向导（含符号混淆与字符串编码选项）及代理中继与 SNI 伪装管理能力。
* **关键防御结论**：酒店与公共场所未加密 DNS 及默认启用的 WPAD 极易遭网关级劫持；强制终端启用全隧道 VPN、严格模式加密 DNS、关闭非必要 WPAD 及在身份平台阻断设备码流可从源头切断该类攻击链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Security Blog: CaptiveCrunch — Midnight Blizzard targets travelers worldwide for malware delivery and credential theft (2026-07-31)](https://www.microsoft.com/en-us/security/blog/2026/07/31/captivecrunch-midnight-blizzard-targets-travelers-worldwide-for-malware-delivery-and-credential-theft)
  * [ReliaQuest: DNS Poisoning Tactics Expand to Hospitality (2026-07-23)](https://reliaquest.com/blog/threat-spotlight-dns-poisoning-tactics-expand-to-hospitality)
  * [Australian Federal Police: WA man jailed for stealing intimate material and using 'evil twin' WiFi (2025-11-28)](https://www.afp.gov.au/news-centre/media-release/wa-man-jailed-stealing-intimate-material-and-using-evil-twin-wifi)
