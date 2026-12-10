# [事件] 免费300度电费补贴伪装APK首屏激进索取通知访问权掩盖后台动作并按双卡槽窃取金融短信回传Replit云端案

* **攻击类型**：民生政策仿冒钓鱼（YouTube 与假政府站引流）、两阶段断网侧载与高危权限诱导、金融凭据与双卡短信窃取及远程控制
* **活跃时间与地区**：2024 年 10 月起持续开发更新，2025 年 8 月由 McAfee Labs 公开披露 · 印度地区 Android 用户 · 借印度政府 2024 年 2 月 29 日批准的「PM Surya Ghar: Muft Bijli Yojana」屋顶光伏电费补贴政策行骗（关联 FCM 账号已被 Google 封禁，托管仓库已被 GitHub 下架）
* **涉事软件与样本**：仿冒印度国家光伏电费补贴官方门户（`pmsuryaghar.gov.in`）及虚假 Google Play 下载图标；两阶段恶意 APK 组合——外层释放器 `PMBY`（内嵌 `assets/app.apk`）与实际恶意载荷 `PMMBY`（伪装为 `"Secure Update"`）；滥用云基础设施含 YouTube 推广视频、GitHub 代码仓库（托管钓鱼页与 APK）、短链 `rebrand[.]ly/dclinkto2`、Replit 托管端点 `sqcepo[.]replit[.]app` 及 Firebase Cloud Messaging（FCM）；核心高危权限包括 `READ_CONTACTS`、`CALL_PHONE`、`READ_SMS`、`SEND_SMS` 及系统级通知访问权（Notification access）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：YouTube 补贴视频与 GitHub 高仿政府门户引流

* **行为序列与强迫交互**：
  1. 攻击者在 YouTube 上传宣传视频，宣称居民可通过手机应用申领印度政府电费补贴，并在视频简介中放置短链接引导点击。
  2. 短链跳转至托管在 GitHub 上的高仿印度政府光伏补贴门户页面；页面配有伪造的规范化注册指引以打消疑虑，并放置虚假 Google Play 图标，诱导用户点击后直接从同一 GitHub 仓库下载初始安装包 `PMBY`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * YouTube 宣传视频声称用户可通过指定移动应用领取「政府电费补贴」并引导点击简介短链。
> * GitHub 高仿门户展示虚假的官方补贴注册流程说明，并将恶意 APK 下载按钮伪装为 Google Play 商店入口。

#### 阶段 2：诱导关闭网络连接并完成两阶段侧载释放

* **行为序列与强迫交互**：
  1. 受害者安装并运行外层加载器 `PMBY` 后，应用将内嵌于 `assets/app.apk` 的真实恶意载荷 `PMMBY` 伪装为「安全更新（Secure Update）」引导二次安装。
  2. 安装指引期间明确提示受害者关闭移动数据或 Wi-Fi 网络连接，借此削弱依赖云端特征比对的安全防护与实时查杀能力。
* **真实诱骗原话 / 界面文案**：

> **【安装伪装界面文案】**
> * `"Secure Update"`（安全更新）
>
> **【原文转述话术】**
> * 欺骗用户称当前正在安装「安全更新」，并提示在安装过程中禁用移动数据或 Wi-Fi。

#### 阶段 3：首屏激进索取通信权限与系统通知访问权

* **行为序列与强迫交互**：
  1. 真实恶意包 `PMMBY` 首次启动即集中触发高危权限申请流，一次性索取读取通讯录（`READ_CONTACTS`）、拨打及管理通话（`CALL_PHONE`）、读写短信（`READ_SMS`/`SEND_SMS`）等核心通信权限。
  2. 同步诱导用户授予系统级**通知访问权（Notification access）**，供恶意程序在后台发送垃圾信息或遮蔽、消除银行与安全提醒通知，以掩盖后续窃密与盗刷行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段权限弹窗的逐字原话。

#### 阶段 4：伪装电力供应商登记与 ₹1 小额支付套取 UPI PIN

* **行为序列与强迫交互**：
  1. 权限获批后，应用先以英文与印地语双语展示仿冒电力供应商选择页面；用户选定供应商后进入虚假登记表单，要求输入手机号码并支付 1 卢比（₹1）以「生成注册令牌」。
  2. 随后在「支付 1 卢比」环节引导受害者通过伪装的 `"UPI-Lite"` 界面完成付款——该界面实为从 Replit 远端加载的 HTML 钓鱼表单，一旦受害者提交，手机号、银行信息及 UPI PIN 即刻回传至攻击者后台用于盗刷银行账户。
* **真实诱骗原话 / 界面文案**：

> **【电力供应商选择界面原话】**
> * `"To Get 300 Unit Free Every Month Please Select Your Electricity Provider From Below And Proceed"`（如需每月免费领取 300 度电，请从下方选择您的电力供应商并继续；页面同时提供印地语文案）
>
> **【虚假注册与 UPI 支付引导文案】**
> * 表单要求支付 ₹1 以 `"generate a registration token"`（生成注册令牌）；支付步骤依次显示 `"MAKE PAYMENT of ₹ 1"`（支付 1 卢比）、使用 `"UPI-Lite"` 应用及 `"ENTER UPI PIN"`（输入 UPI PIN）。

#### 阶段 5：后台双卡槽短信窃密、通讯录裂变与 FCM 远控

* **行为序列与强迫交互**：
  1. 在登记阶段，后台任务主动请求短链 `rebrand[.]ly/dclinkto2` 动态拉取并拆分两个托管在 `sqcepo[.]replit[.]app` 的远程地址（分别用于加载假 UPI 页面与接收窃取短信）。
  2. 短信监听组件实时截获所有入站短信（含银行双因素认证验证码），连同发信号码、正文内容、接收所用的物理 SIM 卡槽编号（Slot）及首次运行生成的设备随机标识一并上报至 Replit 后端；同时读取受害者通讯录向印度联系人批量发送钓鱼短信自我传播，并通过 Firebase Cloud Messaging（FCM）按消息类型字段接收远程控制及钓鱼话术更新指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段群发钓鱼短信的逐字原话。

---

### 真实样本静态逆向与代码对抗特征

* **两阶段离线释放与云查杀规避**：初始 APK（`PMBY`）本身不直接执行核心窃密逻辑，仅负责释放内置载荷 `assets/app.apk`（`PMMBY`）；结合诱导断网安装的社工流程，旨在绕过基于云信誉与在线扫描的移动端防护。
* **合法开发者平台寄生与配置解耦**：钓鱼站点源码与 APK 统一托管于 GitHub 仓库（自 2024 年 10 月起高频迭代）以提高隐蔽性；运行时通过短链动态下发 Replit 云端端点地址，将假 UPI-Lite 钓鱼表单与短信/银行凭据收集接口灵活解耦。
* **双卡槽元数据窃取与 FCM 指令信道**：短信窃取模块在上传拦截内容时显式标记物理 SIM 卡槽位与设备随机 ID，便于攻击者精准匹配双卡受害者的金融账号与 OTP 通道；远程控制层依托合法云推送服务 FCM 按指令类型分发操作，并支持动态调整后续群发钓鱼文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Malware Promises 300-Unit Free Energy Subsidy & Requests Notification Access to Mask Financial Theft - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-malware-promises-energy-subsidy-to-steal-financial-data)
