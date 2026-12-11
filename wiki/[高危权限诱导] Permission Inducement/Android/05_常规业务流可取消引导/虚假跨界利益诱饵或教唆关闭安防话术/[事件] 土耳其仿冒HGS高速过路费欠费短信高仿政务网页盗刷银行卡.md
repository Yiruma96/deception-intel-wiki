# [事件] 土耳其仿冒 HGS 高速过路费欠费短信高仿政务网页盗刷银行卡

* **攻击类型**：密码框诱导（短信钓鱼 Smishing 结合高仿银行/公共机构网页窃取银行卡与个人信息；关联土耳其移动端分支伪装热门影视应用诱导无障碍与设备管理器权限实施网银劫持）
* **活跃时间与地区**：2026 年 3 月（土耳其警察总局 EGM 于 2026 年 3 月 28 日发布全国反诈预警，关联移动端在野实样活跃于 2025–2026 年）· 土耳其（安卡拉等全国范围）
* **涉事软件与样本**：
  * **伪装服务与机构**：土耳其高速公路自动通行费系统（HGS）欠费催缴、商业银行（bankalar）及公共机构（kamu kurum ve kuruluşları）官方网页、礼品券中奖活动
  * **关联本地实样（1 份已归档）**：`5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83`（Android APK，3,952,999 B，伪装土耳其影视应用 `İnat TV` / `İnatBox`，包名 `spiritual.validity.catering`，`SDK 29`，采用泄露 AOSP 测试密钥 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android` 签名，声明 32 项权限并集成 `AccessibilityService`、`VpnService`、`DeviceAdmin` 与 `MediaProjection`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（群发 HGS 欠费及中奖诱饵短信）

* **行为序列与强迫交互**：
  1. **Web 短信钓鱼主线（EGM 2026-03 披露）**：诈骗分子通过移动短消息渠道与数字平台批量发送包含可疑短链的诱骗信息，谎称收件人名下存在未缴纳的 HGS（土耳其高速公路通行费系统）欠款或中奖礼品券，制造违约催缴或领奖紧迫感。
  2. **移动端热门应用投毒支线（关联本地实样 `5e0eb996`）**：面向土耳其本地用户分发伪装国民级免费影视/体育直播应用 `İnat TV` 的侧载 APK 安装包（`spiritual.validity.catering`），绕过官方应用商店审核。

* **真实诱骗原话 / 界面文案**：

> **【短信与数字平台核心诱骗原话（EGM 2026-03 通报披露）】**
> * `"Ödenmemiş HGS borcunuz bulunmaktadır"`（“您有未缴纳的 HGS 欠款”）
> * `"hediye çeki kazandınız"`（“您赢得了礼品券”）

#### 阶段 2：诱导进入高仿银行/公共机构网页或安装伪装客户端

* **行为序列与强迫交互**：
  1. **点击短信链接跳转高仿门户**：受害者点击短信或数字平台中附带的可疑链接后，浏览器跳转至攻击者预先搭建的高仿银行或公共机构网页，页面外观复刻官方政务缴费或银行核验门户以打消戒心。
  2. **移动端安装与启动引导（关联本地实样 `5e0eb996`）**：受害者侧载安装伪装的 `İnat TV`（内部亦称 `İnatBox`）后，应用首屏以土耳其语提示“为了尽情体验 İnatbox 的乐趣，您需要启用相关设置”，引导点击底部蓝底白字 `Etkinleştir`（“启用”）按钮。

* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（EGM 2026-03）】**
> * 诈骗分子通过仿冒银行或公共机构及组织（kamu kurum ve kuruluşları）的假冒网页，将受害者从短信可疑链接引流至虚假缴费或领奖站点。
>
> **【关联土耳其本地实样 `5e0eb996` 实拍界面原话】**
> * `"İnatbox keyfini doyasıya yaşamak için etkinleştirmeniz gerekiyor • erişilebilirliğe tıklayın • İndirilen Hizmete Gidin • İnatBox'u etkinleştir"` / `"Etkinleştir"`（“为了尽情体验 İnatbox 的乐趣，您需要启用它 • 点击无障碍 • 前往已下载的服务 • 启用 İnatBox” / “启用”）

![阶段 2 实景（本机实拍）：关联土耳其本地实样 5e0eb996bb8b 伪装 İnat TV 在应用内以土耳其语诱导用户点击 Etkinleştir 前往开启无障碍权限](../../../../assets/samples/android/5e0eb996bb8b_emu_step1.png)

#### 阶段 3：端内强迫交互与银行卡/个人凭据录入（及移动端无障碍授权）

* **行为序列与强迫交互**：
  1. **高仿网页收集银行卡与个人信息**：在高仿公共机构或银行页面上，攻击者以结清 HGS 欠费或验证身份为由，引导受害者填写银行卡号（banka kartı）、信用卡信息（kredi kartı bilgileri）以及个人身份信息（kişisel bilgiler）。
  2. **移动端系统辅助功能授权（关联本地实样 `5e0eb996`）**：点击 `Etkinleştir` 后跳入 Android 系统 `Accessibility`（无障碍/辅助功能）设置页的 `DOWNLOADED APPS`（已下载的应用）列表，诱使用户手动开启 `İnat TV` 的无障碍服务开关；一旦授权，恶意程序即可进一步获取设备管理员（`BIND_DEVICE_ADMIN`）与屏幕捕获（`MediaProjection`）等能力。

* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（EGM 2026-03）】**
> * 高仿银行或公共机构网站诱导公民提交其银行借记卡、信用卡信息或个人身份信息以完成所谓欠费处理或核验。

![阶段 3 实景（本机实拍）：关联实样 5e0eb996bb8b 跳转安卓系统辅助功能设置页诱导开启 İnat TV 无障碍服务开关](../../../../assets/samples/android/5e0eb996bb8b_emu_step2.png)

#### 阶段 4：窃密、盗刷与收割

* **行为序列与强迫交互**：
  1. **银行卡盗刷与信息窃取**：在 HGS 钓鱼网页收集到受害者银行卡/信用卡信息与个人资料后，诈骗分子直接将其用于未授权扣款盗刷或进一步金融欺诈。
  2. **移动端无障碍手势自动操作与防卸载（关联本地实样 `5e0eb996`）**：获得无障碍服务与设备管理员权限后，木马可执行节点检索（`a11y_find_by_id`、`a11y_find_by_text`）、窗口内容读取（`a11y_window_content`）、模拟手势自动点击（`a11y_dispatch_gesture`）及全局操作（`a11y_global_action`），并配合 `READ_SMS`、`VpnService` 与 `device_admin_lock` 拦截短信验证码及阻止用户卸载。

* **真实诱骗原话 / 界面文案**：本阶段以后台信息窃取、卡片盗刷及无障碍自动化劫持为主，原文未披露额外面向用户的诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地关联 Android 实样 `5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83` 静态结构特征**：
  * **基础包体与签名伪装**：未加壳标准 APK（体积 3,952,999 字节，含 1 个明文 DEX，共 3,506,976 字节），包名 `spiritual.validity.catering`，应用显示名 `İnat TV`，目标 `SDK 29`；使用公开泄露的 AOSP 测试证书签名（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`）。
  * **`AndroidManifest.xml` 高危权限与组件声明（共 32 项权限）**：
```text
android.permission.BIND_ACCESSIBILITY_SERVICE
android.permission.BIND_DEVICE_ADMIN
android.permission.READ_CONTACTS
android.permission.READ_SMS
android.permission.REQUEST_INSTALL_PACKAGES
```
  * **DEX 字节码关键高危 API 命中**：同时具备无障碍界面读控与自动化手势点击、本地 VPN 服务、屏幕投影与设备管理员锁屏能力：
```text
AccessibilityService / AccessibilityNodeInfo
a11y_dispatch_gesture / a11y_find_by_id / a11y_find_by_text
a11y_global_action / a11y_window_content
MediaProjection / VpnService / device_admin_lock
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Emniyetten vatandaşlara siber dolandırıcılık uyarısı (Anadolu Ajansı / EGM)](https://www.aa.com.tr/tr/gundem/emniyetten-vatandaslara-siber-dolandiricilik-uyarisi/3882863)
* **真实下载样本**：
  * `5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83`（[MalwareBazaar](https://bazaar.abuse.ch/sample/5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83/) · 样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Turkish-A11yVpnBanker_5e0eb996bb8b_5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.zip`；解包：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Turkish-A11yVpnBanker_5e0eb996bb8b15c4.apk`）
