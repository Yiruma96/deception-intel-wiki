# [sample] Mamont（c68b29ef）：SDK 35 零无障碍 `Photo (9 штук)` 混排诱饵与通知定向过滤窃密样本

* **攻击类型**：Android 高危权限诱导与银行木马 · 零无障碍权限 + Android 15 通知过滤元数据滥用与默认短信角色劫持
* **活跃时间与地区**：2025–2026 年 · 面向俄语用户群体（社会化媒体私信分发，具体感染数量未披露）
* **涉事软件与样本**：伪装应用名 `Photo (9 штук)`（含拉丁/西里尔字符混排） · 包名 `ru.putisha.gay` · 恶意家族 `Mamont` · 签名证书 `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`（`META-INF/CERT.RSA`） · SDK 范围 `minSdk=25 -> targetSdk=35`（共声明 `21` 项权限，零无障碍） · 内嵌 WebView 访问 URL `https://photricity.com/flw/ajax/` · APK SHA-256 `c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0`（`2,340,236` 字节） · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mamont_c68b29ef6a0f_c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mamont_c68b29ef6a0f8d49.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：俄语相册文件伪装与私信诱导安装

* **行为序列与强迫交互**：
  1. 攻击者通过即时通讯私信发送看似照片合集的 APK 安装包，应用名称使用拉丁与西里尔字母混排的 `'Photo (9 штук)'`（意为「照片（9 张）」），配合彩色相册图标，诱导受害者误认为是别人发来的 9 张照片合集而下载侧载。
  2. 样本包名采用随机域名格式 `ru.putisha.gay`，使用加固工具常见测试签名证书（`CN=np, L=南京, ST=江苏, C=中国`）签发，面向最高 `targetSdk=35`（Android 15）环境运行，完全不申请无障碍权限以避免触发新版本系统的「受限设置」拦截。
* **真实诱骗原话 / 界面文案**：

> **【应用安装显示名称（混排文件诱饵）】**
> * `"Photo (9 штук)"`（照片（9 张）——利用拉丁与西里尔跨脚本混排对抗基于应用名的简单关键字检测）

#### 阶段 2：启动加载 WebView 并发起默认短信角色抢占与通知监听引导

* **行为序列与强迫交互**：
  1. 受害者打开 `Photo (9 штук)` 后，应用后台/底层尝试在 WebView 中加载远端网页 `https://photricity.com/flw/ajax/`（在断网模拟器实测环境下背景页显示 `Webpage not available` / `net::ERR_INTERNET_DISCONNECTED`）。
  2. 与此同时，木马在前台立即弹出 Android 系统级默认短信应用切换对话框，强制要求用户将 `Photo (9 штук)` 设为默认短信应用；此外在代码与 Manifest 路径中调用 `notif_listener_jump` 引导用户开启「通知使用权（NotificationListener）」。
* **真实诱骗原话 / 界面文案**：

> **【系统默认短信应用切换弹窗（真机/模拟器实拍原话）】**
> * `"Set Photo (9 штук) as your default SMS app?"`（是否将 Photo (9 штук) 设为您的默认短信应用？）
> * 选项列表：`"Messages (Current default)"`（信息 · 当前默认） / `"Photo (9 штук)"`
> * 操作按钮：`"Cancel"` / `"Set as default"`（取消 / 设为默认）

![阶段 2 实景（本样本模拟器实拍）：`c68b29ef6a0f` 启动后底层 WebView 请求 `https://photricity.com/flw/ajax/`，前景弹出系统默认短信应用劫持框请求将 `Photo (9 штук)` 设为默认短信应用](../../../../assets/samples/android/c68b29ef6a0f_emu_step1.png)

#### 阶段 3：Android 15 通知定向过滤与银行/聊天 OTP 窃取

* **行为序列与强迫交互**：
  1. 一旦受害者授予默认短信权限或开启通知监听服务，木马即可绕开 Android 15 对无障碍权限的严格限制，直接接管所有入站短信与高价值通知。
  2. 根据原有静态提取记录，样本在 Manifest 通知监听服务元数据中专门配置 `default_filter_types="ongoing|conversations|alerting"` 并排除 `silent|system`，过滤掉低价值静音或系统通知，精准截留银行交易短信验证码及即时通讯对话 OTP（注：在离线静态复核工具对压缩包的二次解析中因压缩方式不被支持未能重新展开 Manifest 字节原文）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 结构与压缩对抗**：
  * 本地实测 APK 体积 `2,340,236` 字节，ZIP 容器共 `810` 个条目，包含单 DEX（`classes.dex`）与签名文件 `META-INF/CERT.RSA`。
  * 归档内包含非标准压缩标记，导致标准静态分析脚本在解析 `AndroidManifest.xml` 与 DEX 时出现 `That compression method is not supported` 报错，构成针对自动化静态扫描器的对抗特征。
* **清单元数据与关键配置特征**：
  * 适配范围：`minSdk=25 -> targetSdk=35`，声明 `21` 项权限，零无障碍权限（`PERM_NO_A11Y`）。
  * 通知监听过滤元数据：`default_filter_types="ongoing|conversations|alerting"`（排除 `silent|system`）。
  * DEX 敏感特征命中：`default_sms_change`、`notif_listener_jump`、`a11y_find_by_text`。
  * 签名证书指纹：`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`（典型 NP Manager 加固测试证书）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部权威网页报告（本案基于在野捕获样本本地静态逆向与模拟器实测归档）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（MalwareBazaar 在野捕获 Android 样本）
  * APK SHA-256：`c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mamont_c68b29ef6a0f_c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mamont_c68b29ef6a0f8d49.apk`
