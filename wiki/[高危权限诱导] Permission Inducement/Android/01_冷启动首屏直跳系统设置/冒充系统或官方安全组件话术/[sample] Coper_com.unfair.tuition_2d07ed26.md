# [sample] Coper 仿冒 Chrome 更新（ChromeGuncelleme.apk）高危权限与无障碍滥用样本（2d07ed26）

* **攻击类型**：高危权限诱导 · 假冒浏览器更新诱授通话、短信与无障碍/设备管理器控制权限
* **活跃时间与地区**：2025-10-17 21:40:49（MalwareBazaar 首次捕获）· 土耳其相关标签（`TUR`）
* **涉事软件与样本**：伪装应用名 `Chrome`（投递文件名 `ChromeGuncelleme.apk`）；包名 `com.unfair.tuition`（组件拓扑归属 `com.faculty.*`）；恶意家族 **Coper / Octo**；体积 `2,011,060` 字节（`minSdk=26` / `targetSdk=28`）；高危权限共 33 项（含 `CALL_PHONE`、`FOREGROUND_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS` 等）；DEX 命中组件与接口 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`BIND_DEVICE_ADMIN`；外联接口 `https://cookies2-ds.dev.otdev.org/request/v1/` 及动画/资源链接；SHA-256 `2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_2d07ed267163_2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_2d07ed2671634c6c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与仿冒浏览器更新投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 命名为 `ChromeGuncelleme.apk`（土耳其语意为“Chrome 更新”），应用显示名称伪装为 `Chrome`，包名为 `com.unfair.tuition`，刻意将目标 SDK 设为 `targetSdk=28` 以降低高版本系统的运行时与权限限制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冷启动索取通话与短信等高危运行时权限

* **行为序列与强迫交互**：
  1. 样本安装启动后（真机/模拟器实拍 Step 1），直接在系统桌面背景上弹出运行时权限框，以 `Chrome` 的身份向受害者索取拨打和管理电话权限（`CALL_PHONE`）。
  2. 清单共声明 33 项权限，同时涵盖 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`FOREGROUND_SERVICE` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`，用于在后台持久驻留并访问短信及已安装应用清单。
* **真实诱骗原话 / 界面文案**：

> **【系统运行时权限弹窗文案（实拍画面）】**
> * `"Allow Chrome to make and manage phone calls?"`（允许 Chrome 拨打和管理电话吗？）

![阶段 2 实景（本机实拍）：假冒 Chrome 弹出系统拨打和管理电话运行时权限确认框](../../../../assets/samples/android/2d07ed267163_emu_step1.png)

#### 阶段 3：诱导开启无障碍服务与设备管理器权限

* **行为序列与强迫交互**：
  1. 静态 DEX 代码中命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo` 与 `BIND_DEVICE_ADMIN`，同时包含 `accessibility`、`update`、`install`、`security`、`verify` 等诱导关键词。
  2. 在运行期解密或拉起相关组件后，诱导用户进入 Android 系统 `Accessibility`（无障碍）服务列表，并引导确认“允许完全控制设备”（`Allow full control of your device?`）及激活设备管理器，从而获取屏幕节点读取与跨应用自动点击能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体完整对话，仅在 DEX 字符串层面检出 `accessibility`、`update`、`install`、`security`、`verify` 等权限引导关键词。

![阶段 3 实景（同序列系统机制参照）：Android 系统 Accessibility 服务列表及「Allow full control of your device?」高危无障碍授权框参照](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：短信拦截与银行凭据窃取能力

* **行为序列与强迫交互**：
  1. 获权后，样本可依托 `AccessibilityNodeInfo` 读取前台屏幕节点内容，并结合 `READ_SMS` / `RECEIVE_SMS` / `SEND_SMS` 拦截一次性验证码（OTP）。
  2. 虽然静态包内未包含落地 HTML 覆盖层资产（`内置 WebView 资产 = False`），但 DEX 内命中 `password`、`pin`、`otp`、`overlay`、`bank`、`credit`、`login`、`signin`、`credential`、`credit_card`、`webview` 等金融与凭据界面关键字，用于后续配合远程拉取或 WebView 注入实施银行账户盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **清单与 DEX 声明差异**：包结构显示 `Flutter libapp.so = False`、`UniApp = False`、无内置 HTML 资产；静态清单元数据提取共 33 项权限，但早期自动化字段扫描未直接展开无障碍 XML 配置，而在 DEX 字节码层明确命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`BIND_DEVICE_ADMIN` 及全套短信权限。
* **核心组件拓扑（`com.faculty.*` 命名空间）**：
  * **Activities（部分）**：`com.faculty.zreuctkootj`、`com.faculty.p045n`、`com.faculty.ycpsttrsga`、`com.faculty.qwwhvefvya`、`com.faculty.tzmjlgjfdqhfc`、`com.faculty.p086v`、`com.faculty.p062p`、`com.faculty.p075m`、`com.faculty.p090h`、`com.faculty.p041j`、`com.faculty.p078y`、`com.faculty.p045l`。
  * **Services（部分）**：`com.faculty.p064q`、`com.faculty.p092o`、`com.faculty.LogSrv`、`com.faculty.p072y`、`com.faculty.p093e`、`com.faculty.gxmctqsouzqgleg`、`com.faculty.p014m`、`com.faculty.vjqrcymgvl`、`com.faculty.p024l`、`com.faculty.p032n`。
* **外联 URL 与关键词特征**：
  * 包含请求端点 `https://cookies2-ds.dev.otdev.org/request/v1/` 及多条嵌入第三方库/资源 CDN URL（`cdn.myjar.app`、`d21tpkh2l1zb46.cloudfront.net`）；
  * DEX 字符串集中命中 `accessibility`、`update`、`password`、`pin`、`otp`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`credit`、`login`、`signin`、`credential`、`credit_card`、`webview`（未检出 TRC-20 地址）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告与外联 URL 线索**：
  * [MalwareBazaar 样本档案（2d07ed26）](https://bazaar.abuse.ch/sample/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c/)
  * [样本外联请求端点：`cookies2-ds.dev.otdev.org`](https://cookies2-ds.dev.otdev.org/request/v1)
  * 样本内提取第三方 CDN 资源 URL（过滤系统命名空间）：
    * [cdn.myjar.app - magic_card_poof.lottie](https://cdn.myjar.app/Generic/magic_card_poof.lottie)
    * [cdn.myjar.app - on_boarding_curtain_closing.lottie](https://cdn.myjar.app/Generic/on_boarding_curtain_closing.lottie)
    * [cdn.myjar.app - on_boarding_curtain_opening.lottie](https://cdn.myjar.app/Generic/on_boarding_curtain_opening.lottie)
    * [cdn.myjar.app - sad_hat.lottie](https://cdn.myjar.app/Generic/sad_hat.lottie)
    * [cdn.myjar.app - ic_finger_print_design.webp](https://cdn.myjar.app/android-images/weekly-magic-common/ic_finger_print_design.webp)
    * [cdn.myjar.app - quest_bg_fe_screen.png](https://cdn.myjar.app/quest/quest_bg_fe_screen.png)
    * [d21tpkh2l1zb46.cloudfront.net - confetti_from_top.json](https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/Generic/confetti_from_top.json)
    * [d21tpkh2l1zb46.cloudfront.net - tick_with](https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/Lending_Kyc/tick_with)
    * [d21tpkh2l1zb46.cloudfront.net - Hat_Idle_NoLights.lottie](https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Hat_Idle_NoLights.lottie)
    * [d21tpkh2l1zb46.cloudfront.net - Idle_State_Optimized_Vertical.json](https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Idle_State_Optimized_Vertical.json)
    * `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Notification_Loop_Optimized.json`
    * `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Onboarding1.json`
    * `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Onboarding2.json`
    * `https://d21tpkh2l1zb46.cloudfront.net/LottieFiles/weeklyMagic/Onboarding3.json`
* **真实下载样本**：
  * MalwareBazaar：[https://bazaar.abuse.ch/sample/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c](https://bazaar.abuse.ch/sample/2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c)
  * SHA-256：`2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_2d07ed267163_2d07ed2671634c6c92cc57a76a5ee10be74aa4a4274286e4e9ee1c8f0c50318c.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_2d07ed2671634c6c.apk`
