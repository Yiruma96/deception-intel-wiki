# [sample] Android DroidJack（SandroRAT）仿意大利国家税务局「AgenziaEntrate」借低 SDK 声明 23 项监控权限窃密案

* **攻击类型**：高危权限诱导 · Android 商业化远控木马（Zero-A11y RAT）、仿冒政府税务机构身份与低 `targetSdk` 静态权限打包索取
* **活跃时间与地区**：2023 年 3 月 27 日首次归档（`live_malwarebazaar` 样本池） · 意大利（定向仿冒意大利国家税务局 `Agenzia delle Entrate`） · 未加壳标准 APK，体积 `260,479` 字节（单一 `classes.dex` 体积 `545,008` 字节，包内共 12 个条目）
* **涉事软件与样本**：
  * **伪装应用名 / 原始交付文件名 / 包名**：`AgenziaEntrate` / `infofs.apk` / `net.droidjack.server`（保留 DroidJack 家族原生包名，`targetSdkVersion=17`）
  * **签名证书**：复用印尼第三方开发者测试证书 `META-INF/CERT.RSA`（`lorenz@londatiga.net, Bandung, ID`）
  * **恶意家族**：`DroidJack (SandroRAT)`
  * **回连配置说明**：APK 静态字符串中无硬编码 HTTP/HTTPS URL（回连端点需动态或解码后提取）
  * **声明高危权限（Manifest 实测 23 项系统权限，原统计口径 24 项；零 `BIND_ACCESSIBILITY_SERVICE` 声明）**：`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`WRITE_CONTACTS`、`CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG`、`WRITE_CALL_LOG`、定位及电话状态管理等全套敏感监控权限
  * **样本 SHA-256**：`21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DroidJack_(SandroRAT)_21d178e0688af591.apk`；原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/DroidJack_(SandroRAT)_21d178e0688a_21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒意大利国家税务局「AgenziaEntrate」政务通知诱导侧载

* **行为序列与强迫交互**：
  1. 攻击者使用商业化 Android 远控套件 `DroidJack`（又名 `SandroRAT`）生成定向政务诱饵安装包（投递文件名 `infofs.apk`），将桌面显示名设为意大利国家税务局官方名称 `AgenziaEntrate`。
  2. 以意大利税务局退税、欠税或税务核验通知短信等政务话术诱导目标用户下载安装该 APK。样本直接保留恶意家族原始包名 `net.droidjack.server` 并使用第三方测试证书签名，与意大利税务局官方应用身份完全背离。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面显示名称（`AndroidManifest.xml` `application@android:label`）】**
> * `"AgenziaEntrate"`（仿冒意大利国家税务局名称）

#### 阶段 2：借低 `targetSdk=17` 绕过运行时分级弹窗，触发旧版全量权限一键授权

* **行为序列与强迫交互**：
  1. 该样本未在 `AndroidManifest.xml` 中声明任何 `AccessibilityService` 或 `BIND_ACCESSIBILITY_SERVICE`，而是刻意将 `targetSdkVersion` 设为 `17`（Android 4.2），借低目标 SDK 特性绕过现代 Android 运行时逐项授权机制，将短信、通话、录音、定位等 23 项高危隐私权限打包在安装与首启阶段一次性索取。
  2. 在现代 Android 真机/模拟器运行实采中，由于 `targetSdk` 过低，系统在首次启动时自动弹出兼容模式权限总览页 `"Choose what to allow AgenziaEntrate to access"`，将 `SMS`、`Microphone`、`Files and media`、`Phone`、`Location`、`Camera`、`Contacts`、`Call logs` 全部 8 组开关默认置于开启状态，用户点击 `"Continue"` 即一次性放行全部敏感监控权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内自定义诱骗文案（界面为系统针对低 SDK 应用自动呈现的权限汇总确认页）。

![阶段 2 实景（本机实拍）：AgenziaEntrate（DroidJack）因 targetSdk 过低触发系统兼容权限汇总页，默认全开 SMS、Microphone、Phone、Location、Camera、Contacts、Call logs 等全部 8 类权限开关](../../../../assets/samples/android/21d178e0688a_emu_step1.png)

#### 阶段 3：不依赖无障碍的敏感权限与系统能力组合接管（含同类型权限诱导参照）

* **行为序列与强迫交互**：
  1. 不同于依赖无障碍模拟点击的新型银行木马，本实样完全依靠传统运行时敏感权限组合（短信收发与读取、通讯录读写、通话记录读写、后台录音与拍照、GPS 定位）直接接管用户通讯与身份认证通道。
  2. 在同类“非无障碍型”恶意权限诱导样本中，攻击者常在常规敏感权限授权后进一步引导用户进入「通知使用权」（`Notification access`）等系统特殊访问页以补充拦截 OTP 验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本样本本阶段应用内自定义话术。

![阶段 3 实景（同机制系统界面参照）：非无障碍恶意样本依次请求通讯录、电话运行时权限，并跳转系统「Notification access（通知使用权）」列表页诱导授权参考流转](../../../../assets/samples/android/162ee177dea9_utg_storyboard.png)

#### 阶段 4：远控端静默截获短信验证码、环境录音与实时位置回传

* **行为序列与强迫交互**：
  1. 授权完成后，木马在后台静默连接 `DroidJack` 控制端，无需弹出任何界面或额外无障碍确认即可持续读取与转发短信（包括银行与政务一次性验证码）、提取通讯录与通话记录。
  2. 同时可执行远程静默拍照、麦克风环境录音及实时 GPS 定位追踪，完成对受害者通信隐私与个人行踪的全面监控（具体远控 C2 回连地址在静态明文 URL 字符串中未直接显露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **家族原始命名空间与政务身份背离**：
  * `AndroidManifest.xml` 直接保留商业远控包名 `net.droidjack.server`，但将 `android:label` 设为意大利国家税务局 `"AgenziaEntrate"`。
  * 签名文件为 `META-INF/CERT.RSA`，复用印尼开发者测试证书（`lorenz@londatiga.net, Bandung, ID`），无任何意大利官方机构签名特征。
* **低 SDK 静态权限打包与 DEX 静态特征**：
  * APK 共 12 个内部条目，包含单一未加壳 `classes.dex`（`545,008` 字节）。
  * Manifest 实测声明 23 项高危权限，全面覆盖 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`WRITE_CONTACTS`、`CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG`、`WRITE_CALL_LOG` 等监控能力；未声明 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService`（仅在 DEX 字节码中存在 `AccessibilityNodeInfo` 类字符串引用）。
  * `urls` 提取结果为空，远控服务器回连基础设施在静态未解密字符串层不可见。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 在野实样静态逆向与真机实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`live_malwarebazaar` 样本池）
  * 样本 SHA-256：`21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DroidJack_(SandroRAT)_21d178e0688af591.apk`
  * 本地原始压缩归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/DroidJack_(SandroRAT)_21d178e0688a_21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip`
