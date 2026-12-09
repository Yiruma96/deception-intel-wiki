# [sample] Android_Hook_TWINT_SwissPayment_ZeroLauncher_33Perm_2da37752（2024-12 Hook 仿瑞士国民支付 `TWINT` 零桌面图标银行木马实样剖析）

* **攻击类型**：密码框诱导 · 仿冒区域国民级即时支付应用的 Android 银行覆盖与 VNC 远控木马（零桌面入口隐身 + 高危权限全开 + 泄露测试密钥签名）
* **活跃时间与地区**：`2024-12-14`（MalwareBazaar 捕获） · 面向瑞士移动支付与高净值金融用户群体（正版 `TWINT` 覆盖超 500 万瑞士用户） · 关联定量指标为单包实样 `4,738,967` 字节（约 4.74 MB），声明 `33` 项权限
* **涉事软件与样本**：
  * **伪装标识与家族**：应用显示名与诱骗界面直指瑞士国民级即时支付应用 `TWINT` · 所属家族 `Hook`
  * **包名与组件特征**：随机生成包名 `com.ygkaxidkh.ffldaorgq`（原始交付文件名 `com.ygkaxidkh.ffldaorgq.apk`，零桌面图标 `launchers=0`，同时开启无障碍服务、设备管理器与通知监听三项高危组件 `a11y=1 + admin=1 + notif=1`）
  * **签名特征**：由泄露的 AOSP 测试密钥签发
  * **样本哈希**：SHA-256 `2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_2da377529967_2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_2da377529967c57c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒瑞士邮政与 TWINT 收款钓鱼投放）

* **行为序列与强迫交互**：
  1. 攻击者面向瑞士本地用户群体，借助仿冒瑞士邮政（Swiss Post）快递或二手交易平台 `TWINT` 收款钓鱼网页，诱导目标下载并侧载名为 `TWINT` 的恶意 APK（`com.ygkaxidkh.ffldaorgq.apk`）。
  2. 该样本与同期针对瑞士联邦电子身份的 macOS 恶意镜像（`Poseidon AGOV-Access.dmg`）及 NFC 盗刷样本共同构成面向瑞士金融用户的跨平台实样群。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段钓鱼落地页具体文本。

#### 阶段 2：安装隐身与零桌面入口驻留

* **行为序列与强迫交互**：
  1. 样本安装后不向系统桌面注册任何可见启动入口（`launchers=0`），受害者在主屏与常规应用列表中难以定位并手动卸载该应用。
  2. 安装包内置 `2` 份 HTML/JS 网页资源与多达 `33` 项系统权限声明，为后续授权引导与网银覆盖注入做准备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与高危权限接管（默认短信应用与三核心组件）

* **行为序列与强迫交互**：
  1. 恶意程序在运行期同时推进无障碍服务、设备管理器（防止普通卸载）与通知监听权限授权，并通过系统默认应用弹窗请求将假冒的 `TWINT` 设为设备默认短信应用（Default SMS App），以便直接接管银行短信验证码与交易通知。
  2. 实机界面弹出系统级「设为默认短信应用」选择框，在「Messages（Current default）」下方并列展示带有 TWINT 徽标的「TWINT」选项，诱使受害者切换默认接管权。
* **真实诱骗原话 / 界面文案**：

> **【默认短信应用接管弹窗文案（实测截屏原文）】**
> * `"Set TWINT as your default SMS app?"`（将 TWINT 设为默认短信应用？）
> * 选项文本：`"Messages"`（Current default） / `"TWINT"`
> * 按钮文本：`"Cancel"`（取消） / `"Set as default"`（设为默认）

![阶段 3 实景（本样本实采）：诱导将伪装应用 TWINT 设为系统默认短信应用弹窗（画面实景：桌面背景上弹出深色对话框，顶部为 TWINT 徽标及标题“Set TWINT as your default SMS app?”，下方列出“Messages（Current default）”与“TWINT”单选项，右下角为“Cancel”和“Set as default”按钮）](../../assets/samples/android/2da377529967_emu_step1.png)

#### 阶段 4：窃密、网银覆盖层与 VNC 远控盗刷

* **行为序列与强迫交互**：
  1. 获取无障碍服务与通知监听权限后，样本进入隐身后台监控状态。
  2. 当受害者在设备上打开瑞士本地银行应用或正版 `TWINT` 支付应用时，木马瞬时触发全屏覆盖层（WebView）压栈至前台，套取受害者的网银登录 PIN 码、账户口令与银行卡敏感信息。
  3. 同步利用已劫持的通知监听与默认短信权限截获银行二次验证（OTP）及推送确认码，并借助 `Hook` 家族内置的实时 VNC 远程控屏能力在受害者设备上直接完成隐蔽资金划转。
* **真实诱骗原话 / 界面文案**：原文未披露远端动态下发银行覆盖层的具体局部页面文本。

![阶段 4 实景（同序列机制参照）：银行卡信息 WebView 覆盖层实景参照（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应银行/支付应用切前台后被压栈的卡密套取表单）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **品牌强伪装与随机包名/测试密钥冲突**：对外桌面标签与弹窗身份直指瑞士国民级支付品牌 `TWINT`，但内部包名为无规律随机串 `com.ygkaxidkh.ffldaorgq`，且直接采用泄露的 AOSP 测试密钥签发，与官方发行商签名体系完全不符。
* **零图标隐身与三高危组件组合**：Manifest 中未暴露常规桌面入口（`launchers=0`），但集中声明 `33` 项权限并同时挂载无障碍服务（`a11y=1`）、设备管理器（`admin=1`）与通知监听（`notif=1`）三大控制面，配合内嵌 `2` 份 HTML/JS 资产构建完整网银覆盖与 VNC 远控能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] 瑞士仿冒Swiss Post快递与TWINT收款钓鱼网页套取卡密网银.md`）。
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（首次捕获日期 `2024-12-14`）
  * 完整 SHA-256：`2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_2da377529967_2da377529967c57cf738206ad5a1414485658daf7c26e66a6c474b165442f1b6.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_2da377529967c57c.apk`
