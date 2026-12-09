# [sample] Mamont（334f4374）：2025-08 零无障碍俄语战事名单诱饵 `CBO Списки [2024-2025]` 与冒充 MAX 信使通知监听样本

* **攻击类型**：Android 高危权限诱导与银行木马 · 社会热点高焦虑情绪诱饵 + 零无障碍通知监听与默认短信角色劫持
* **活跃时间与地区**：2025-08-14 捕获 · 主要针对俄语地区受众（利用俄语战事人员名单话题传播，具体感染量未披露）
* **涉事软件与样本**：伪装应用名 `CBO Спиcки [2024-2025]`（混排拉丁字母 `C`/`B`/`O`/`c` 与西里尔字母；运行图标显示 `ZА РОССИЮ`） · 包名 `io.dlhvtcbide.sqtqvrx54` · 恶意家族 `Mamont` · 冒充通知服务类名 `ru.messenger.max.NotificationService`（伪冒俄罗斯通讯应用 MAX） · 签名证书 `Common Name: 7W8F3Fxs, Organizational Unit: MuDeSLyp, Organization: PvtGFNMM, Locality: Iw51BRzH, State/Province: oOR8XV2B, Country: ni` · SDK 范围 `minSdk=25 -> targetSdk=29`（声明 `23` 项权限，零无障碍） · 内嵌 WebView 访问 URL `https://200.zona.media/` · 原生库 `libwsclient.so` · APK SHA-256 `334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372`（`3,176,841` 字节） · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mamont_334f43745236_334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mamont_334f437452363ad5.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：战事名单高焦虑话题诱饵与同形字混淆投递

* **行为序列与强迫交互**：
  1. 2025 年 8 月中旬，攻击者针对俄语用户关切的战事人员名单议题，将木马 APK 伪装为 `'CBO Спиcки [2024-2025]'`（意为「特别军事行动名单 [2024-2025]」），配合带有军事宣传字样（`ZА РОССИЮ`）的圆形图标，在社交群组与私信中传播，利用紧迫与焦虑心理促使受害者侧载安装。
  2. 为规避基于字符精确匹配的应用名检测，攻击者在西里尔词汇中刻意混入外观相近的拉丁字符 `C`/`B`/`O` 与小写 `c`，并采用随机字符串包名 `io.dlhvtcbide.sqtqvrx54` 与随机生成签名证书（`CN=7W8F3Fxs`）。
* **真实诱骗原话 / 界面文案**：

> **【应用安装显示名称（同形字混淆诱饵）】**
> * `"CBO Спиcки [2024-2025]"`（特别军事行动名单 [2024-2025]——在西里尔词中混排拉丁字符 `C`/`B`/`O`/`c`）

#### 阶段 2：冷启动加载新闻站点并强迫切换默认短信应用与通知使用权

* **行为序列与强迫交互**：
  1. 样本安装启动后，底层 WebView 尝试加载外部网址 `https://200.zona.media/`（在离线模拟器实测环境下背景页呈现 `Webpage not available` / `net::ERR_INTERNET_DISCONNECTED`）。
  2. 应用完全不申请无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）及设备管理器权限，而是立即弹出系统默认短信应用切换对话框，诱导用户将 `СВО Списки [2024-2025]` 设为默认短信应用；同时在应用内弹出俄语提示框，假借「接收来自 Telegram 及其他应用的通知」为由，调用 `notif_listener_jump` 引导用户进入系统设置授予「通知使用权」。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Telegram 通知授权弹窗（静态提取俄语原话）】**
> * 标题：`"Требуется доступ к уведомлениям"`（需要通知访问权限）
> * 正文：`"Для получения уведомлений от Telegram и других приложений необходимо предоставить..."`（为接收来自 Telegram 及其他应用的通知，必须授予……）
>
> **【系统默认短信应用切换弹窗（真机/模拟器实拍原话）】**
> * `"Set CBO Списки [2024-2025] as your default SMS app?"`（是否将 CBO Списки [2024-2025] 设为您的默认短信应用？）
> * 选项列表：`"СВО Списки [2024-2025]"` / `"Messages (Current default)"`（信息 · 当前默认）
> * 操作按钮：`"Cancel"` / `"Set as default"`（取消 / 设为默认）

![阶段 2 实景（本样本模拟器实拍）：`334f43745236` 启动后底层 WebView 请求 `https://200.zona.media/`，前景弹出系统默认短信应用劫持框请求将 `CBO Списки [2024-2025]` 设为默认短信应用](../../../../assets/samples/android/334f43745236_emu_step1.png)

#### 阶段 3：伪冒官方信使通知服务与短信/通话全量收割

* **行为序列与强迫交互**：
  1. 获得授权后，木马通过 `BIND_NOTIFICATION_LISTENER_SERVICE` 配合 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS` 与 `PROCESS_OUTGOING_CALLS` 等全套通讯权限，全量截留短信验证码、通知栏消息及通话动态。
  2. 其通知监听组件类名刻意伪装为俄罗斯新兴官方信使 MAX 的服务名称 `ru.messenger.max.NotificationService`，结合原生 WebSocket/网络库 `libwsclient.so` 维持后台信令通信与窃密数据外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 结构与 NP 控制流混淆加固**：
  * 本地实测 APK 体积 `3,176,841` 字节（约 `3.18 MB`），ZIP 容器含 `826` 个条目，包含 `16` 个 DEX 文件及原生库 `libwsclient.so`。
  * 资产目录存在 `assets/protected_by_np/ApkControlFlowConfusion_8.0_*.txt` 标记，实证其使用 NP Manager 8.0 控制流混淆加固；同时 `AndroidManifest.xml` 条目存在加密保护（`password required`），导致标准无密码工具在离线复核中无法直接读取清单明文。
* **同形字混淆与伪冒服务声明**：
  * 应用名 `'CBO Спиcки [2024-2025]'` 混合拉丁字母与西里尔字母，规避纯单语种字符规则。
  * 通知监听服务类名伪冒为 `ru.messenger.max.NotificationService`，权限组合包含 `BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`PROCESS_OUTGOING_CALLS`，无无障碍服务与设备管理器权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部权威网页报告（本案基于在野捕获样本本地静态逆向与模拟器实测归档）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（MalwareBazaar 在野捕获 Android 样本，捕获时间 `2025-08-14`）
  * APK SHA-256：`334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mamont_334f43745236_334f437452363ad5e58d84d13861521e6ce52d36232094a1db2f6a5229305372.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mamont_334f437452363ad5.apk`
