# [sample] 2025年9月 AhMyth 原版远控实样（Ahmyth.s.apk · 15项权限与裸IP 42474端口直连，0c485d9c）

* **攻击类型**：Android 移动远控木马（RAT） / 免无障碍低 SDK 权限规避与窃密
* **活跃时间与地区**：2025-09-13 首次在野捕获（MalwareBazaar）；明文 C2 直连阿里云 IP 段 `182[.]92[.]96[.]11:42474`（与同批样本 `cdd0d2e6` 共用同一 C2 基础设施），感染量与涉案金额原文未披露。
* **涉事软件与样本**：
  * **恶意家族**：`AhMyth`
  * **原始交付文件名 / 显示名**：`Ahmyth.s.apk` / `AhMyth`
  * **包名与目标版本**：`ahmyth.mine.king.ahmyth`（原档案记载 `targetSdk=18`）
  * **签名证书**：`META-INF/CERT.RSA`（原档案记载由泄露的 AOSP 测试密钥 `android@android.com` 签发）
  * **C2 服务器**：`hxxp://182[.]92[.]96[.]11:42474?model=`
  * **高危权限（15 项，零无障碍声明）**：相机、文件与媒体、短信（`SMS`）、电话（`Phone`）、通话记录（`Call logs`）、麦克风（`Microphone`）、位置（`Location`）、通讯录（`Contacts`）等
  * **文件体积与哈希**：APK 体积 `269,776` 字节（仅 12 个条目、无 `.so` 原生库；单 `classes.dex` 约 `508,912` 字节）；SHA-256 `0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_0c485d9cbf8a_0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_0c485d9cbf8aae82.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向社工或物理接触侧载

* **行为序列与强迫交互**：
  1. 攻击者通过定向社工投递或物理接触目标设备的方式，侧载安装原始开源远控安装包 `Ahmyth.s.apk`（`269,776` 字节）。
  2. 样本未修改默认开源标识，桌面与系统权限框内直接显示原始名称 `AhMyth` 及默认 Android 机器人图标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：低 TargetSDK 权限规避与运行时集中授权

* **行为序列与强迫交互**：
  1. 样本在清单中未声明任何 `AccessibilityService`（无障碍命中为零），原档案记载其配置极低 `targetSdk=18`，借此在旧版或兼容性模式下规避 Android 6+ 运行时逐项敏感权限弹出限制，一次性获取全套隐私访问权。
  2. 在较新 Android 环境下启动时，系统会弹出集中权限确认界面（默认勾选或列出全部 8 组高敏权限开关），引导受害者点击 `Continue` 一次性放行相机、文件、短信、电话、通话记录、麦克风、位置及通讯录权限。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统集中权限授权界面文案（本机实拍实景）】**
> * `"Choose what to allow AhMyth to access"`（选择允许 AhMyth 访问的内容）
> * `"Camera - take pictures and record video"`（相机 - 拍摄照片和录制视频）
> * `"Files and media - access photos, media, and files on your device"`（文件和媒体 - 访问设备上的照片、媒体和文件）
> * `"SMS - send and view SMS messages"`（短信 - 发送和查看短信）
> * `"Phone - make and manage phone calls"`（电话 - 拨打和管理通话）
> * `"Call logs - read and write phone call log"`（通话记录 - 读取和写入通话记录）
> * `"Microphone - record audio"`（麦克风 - 录制音频）
> * `"Location - access this device's location"`（位置 - 访问此设备的位置信息）
> * `"Contacts - access your contacts"`（通讯录 - 访问您的通讯录）

![阶段 2 实景（本机实拍）：Android 系统集中权限授权界面（Choose what to allow AhMyth to access），一次性列出相机、文件与媒体、短信、电话、通话记录、麦克风、位置及通讯录全部开关与 Cancel/Continue 按钮](../../../../assets/samples/android/0c485d9cbf8a_emu_step1.png)

#### 阶段 3：裸 IP 长连接建立与后台窃密

* **行为序列与强迫交互**：
  1. 完成权限放行后，木马静默连接硬编码的阿里云 IP 段明文端点 `hxxp://182[.]92[.]96[.]11:42474?model=`，携带设备型号参数上报上线。
  2. 远控端通过长连接持续实施环境音频窃听、短信收割、通话记录读取、文件浏览与定位追踪。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简包结构与无原生库**：整个 APK 仅包含 12 个文件条目，不含任何 `.so` 原生库；内嵌单个明文可读的 `classes.dex`（约 `508,912` 字节）。
* **权限集与零无障碍边界**：清单声明 15 项隐私权限且零 `AccessibilityService` 声明，包名保留 `ahmyth.mine.king.ahmyth`（原档案记载 `targetSdk=18`）；包内 UI 相关敏感字符串主要为 `password`、`login`、`signin`、`credential` 等通用凭据关键词。
* **C2 基础设施共享与签名线索**：硬编码明文 C2 地址 `hxxp://182[.]92[.]96[.]11:42474?model=`，与同日捕获的 `hhh.apk`（SHA-256 `cdd0d2e6639bfb11299b168748c77bced8821075c6cb04ed4b1f888a369228fd`）复用同一 C2 主机与端口；签名文件为 `META-INF/CERT.RSA`（原档案记载为泄露的 AOSP 测试证书 `android@android.com`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地落盘实样静态逆向与动态观测的独立样本档案，无外部独立网页报告。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（首次捕获：`2025-09-13`），SHA-256：`0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed`
  * 本地解包样本：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_0c485d9cbf8aae82.apk`
  * 本地加密归档包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_0c485d9cbf8a_0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.zip`
