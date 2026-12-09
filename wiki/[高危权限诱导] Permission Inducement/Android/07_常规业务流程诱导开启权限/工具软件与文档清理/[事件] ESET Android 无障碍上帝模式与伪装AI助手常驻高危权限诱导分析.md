# [事件] ESET Android 无障碍“上帝模式”与伪装 AI 助手常驻高危权限诱导分析

* **攻击类型**：高危权限诱导 · Android 无障碍服务（Accessibility Services，“上帝模式”）自授权限、伪装 AI 助手常驻麦克风/全屏内容读取、欺诈性借贷应用过度索权及悬浮窗点击劫持（Clickjacking）
* **活跃时间与地区**：2026 年 2 月 27 日披露（文中同时回溯 2023 年 ESET Research 监测的欺诈性借贷应用案例） · 全球范围（覆盖 Android 与 iOS 移动设备用户） · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：伪装及高风险应用类别包括伪装为“AI 助手（AI assistant apps）”的应用、欺诈性借贷应用（deceptive loan app）、健康与健身类应用（health and fitness apps），以及请求无关通讯录/麦克风/相机权限的手机游戏与计算器等工具类应用；涉及高危权限包括 Android 无障碍服务（Accessibility services）、后台定位（Background location，“Always allow”）、短信与通话记录（SMS/call logs，Android 需先注册为默认应用）、悬浮窗权限（Overlay permission，即 Android 路径 `Settings > Apps > Special App Access > Appear on top`）、常驻麦克风（Always-on microphone for wake-word detection）、通讯录（Contacts）、日历（Calendar）、文件与存储（Files and storage）、照片与视频（Photos and videos）、相机（Camera）及屏幕内容读取（Screen content）；原文未披露具体涉事包名、开发者、签名证书、C2 域名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高信任或日常刚需场景包装与分发

* **行为序列与强迫交互**：
  1. 攻击者或过度索权的开发者将应用包装为日常高频工具或新兴高信任品类，包括手机游戏、计算器应用、欺诈性借贷应用（deceptive loan app）、健康与健身应用，以及 2026 年快速增长的“AI 助手”或伪装为 AI 助手的应用（apps masquerading as AI assistant apps）。
  2. 在非官方商店或应用分发渠道中引导用户下载安装；现代 Android（Android 6.0 及以上）仅在安装时静默授予网络访问等“普通权限（normal permissions）”，而将位置、麦克风、通讯录等“危险权限（dangerous permissions）”推迟至运行时弹窗，诱导用户心不在焉地直接点击允许。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借功能合理性捆绑展示超范围敏感数据与权限清单

* **行为序列与强迫交互**：
  1. 用户首次启动应用或激活某项功能（如 AI 助手语音唤醒检测、精准推荐、借贷审核或健康追踪）时，应用在运行时触发系统权限弹窗，或以业务需要为由要求大量与核心功能不相称的权限（例如手机游戏索要通讯录、计算器索要麦克风与相机、欺诈性借贷应用一次性收集十余类敏感数据）。
  2. 针对 AI 助手及仿冒 AI 助手应用，其往往以“语音唤醒词检测（wake-word detection）”为由申请常驻麦克风访问（always-on microphone access），同时进一步索要通讯录、日历，甚至直接读取用户屏幕内容（screen content）。
  3. 针对后台定位，尽管 Android 与 iOS 限制应用在初次请求时直接获取“始终允许（always allow）”，并会定期弹窗复核，部分应用仍利用多步骤引导流诱导用户在后续环节放行后台持续定位。
* **真实诱骗原话 / 界面文案**：

> **【Google Play“已收集的数据”界面实景披露文案（2023 年欺诈性借贷应用示例）】**
> * `"Data collected / Data this app may collect"`（已收集的数据 / 此应用可能会收集的数据）
> * `"Location: Approximate location and Precise location"`（位置信息：大致位置和精确位置）
> * `"Personal info: Name, Email address, User IDs, Address, Phone number, and Other info"`（个人信息：姓名、电子邮件地址、用户 ID、地址、电话号码及其他信息）
> * `"Financial info: User payment info"`（财务信息：用户付款信息）
> * `"Messages: SMS or MMS"`（消息：短信或彩信）
> * `"Photos and videos: Photos"`（照片和视频：照片）
> * `"Files and docs: Files and docs"`（文件和文档：文件和文档）
> * `"Contacts: Contacts"`（通讯录：通讯录）
> * `"App activity: Installed apps"`（应用活动：已安装的应用）
> * `"App info and performance: Crash logs and Diagnostics"`（应用信息和性能：崩溃日志与诊断信息）
> * `"Device or other IDs: Device or other IDs"`（设备或其他 ID：设备或其他 ID）

![阶段 2 实景（报告原图）：ESET Research 披露的 2023 年欺诈性借贷应用过度收集敏感数据清单](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-7249960466_4c2168ec.png)

#### 阶段 3：诱导开启无障碍“上帝模式”与默认应用/悬浮窗特殊访问权限

* **行为序列与强迫交互**：
  1. 恶意或过度越权应用进一步将用户引导至系统深层特殊权限设置页，诱导开启被称为“上帝模式（God mode）”的 Android **无障碍服务（Accessibility services）**（注：iOS 不原生提供此类服务；新版 Android 已禁止从 Google Play 之外侧载安装的应用请求该权限，且系统每隔数周会复核用户是否继续授权）。
  2. 若恶意开发者目标涉及拦截短信或通话记录（SMS/call logs），则诱导用户在 Android 设备上将其注册为对应功能的“默认应用（Default App）”，借以绕过常规权限限制（iOS 不允许 App Store 应用请求读取短信或通话记录）。
  3. 若恶意开发者旨在实施界面劫持，则诱导用户前往 Android 系统路径 `Settings > Apps > Special App Access > Appear on top` 开启**悬浮窗权限（Overlay permission）**，使恶意应用得以在其他应用上方绘制窗口。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统授权弹窗与特殊权限交互标签】**
> * `"allow"`（允许 — 诱导用户在运行时权限对话窗中无思考点击）
> * `"always allow"`（始终允许 — 诱导分步放行后台定位追踪）
> * `"Appear on top"`（显示在其他应用上层 — Android 特殊应用访问权限开关）

#### 阶段 4：静默自授高危权限、点击劫持与跨维隐私/金融收割

* **行为序列与强迫交互**：
  1. **无障碍“上帝模式”静默提权与窥屏**：恶意开发者借助已获批的无障碍服务，实时读取用户在屏幕上的全部输入内容与消息，并在用户毫不知情的情况下暗中为自身静默授予其他高危权限。
  2. **悬浮窗点击劫持（Clickjacking）**：利用已开启的“显示在其他应用上层”权限，在用户正常使用的其他应用界面上方覆盖绘制透明或伪造窗口，劫持用户真实点击操作。
  3. **全维度数据窃取与资产/安全侵害**：
     - 窃取高敏感账户（如网上银行 online banking）密码；
     - 拦截短信一次性验证码（one-time SMS passcodes）以劫持账号；
     - 在用户不知情的情况下为其订阅高额付费服务（premium-rate subscription services）；
     - 收集健康与健身等敏感指标并共享或出售给数据经纪商或用于影响保险业务，同时拼接用户完整数字生活画像出售给广告商；
     - 持续监控后台位置威胁用户人身安全；
     - 远程开启相机与麦克风，将智能手机变为窃听设备（bugging device）；
     - 加密设备文件实施勒索（ransomware），或在设备上进一步安装窃密木马（infostealers）与勒索软件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity — Mobile app permissions (still) matter more than you may think](https://www.welivesecurity.com/en/mobile-security/mobile-app-permissions-still-matter-more-think)
