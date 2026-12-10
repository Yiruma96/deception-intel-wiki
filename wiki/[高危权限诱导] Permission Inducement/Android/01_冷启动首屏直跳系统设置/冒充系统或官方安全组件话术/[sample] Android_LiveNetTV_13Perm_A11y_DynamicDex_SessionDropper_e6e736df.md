# [sample] 仿冒免费直播软件 LiveNetTV（`e6e736df`）无障碍权限与 PackageInstaller 会话静默投放木马样本剖析

* **攻击类型**：高危权限诱导 · Android 盗版 IPTV 直播软件伪装、无障碍权限滥用与 `PackageInstaller$Session` 二阶段木马静默投放
* **活跃时间与地区**：2021-02-12 首次捕获（MalwareBazaar 收录 `LiveNetTV_4.7.4_Release.apk`）· 面向通过第三方网站侧载安装免费电视直播软件的 Android 用户群体，具体感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：`LiveNetTV`（原始文件名 `LiveNetTV_4.7.4_Release.apk`，随机双段十六进制包名 `com.cff4fcb7fa3ebdc13f.c8b4069c84dcba20f7`，体积 `1,341,795` 字节）
  * **签名证书**：泄露的 AOSP 公开测试密钥
  * **恶意家族**：`LiveNetTV-Trojan-Dropper`
  * **高危组件与权限**：Manifest 实测声明 19 项权限（旧档案摘要记为 13 项精简权限模型），集中覆盖 `BIND_ACCESSIBILITY_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`；DEX 明文包含 `AccessibilityService`、`AccessibilityNodeInfo`、动态 DEX 加载与 `PackageInstaller$Session` 投放原语
  * **SHA-256**：`e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/LiveNetTV-Trojan-Dropper_e6e736df1923_e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/LiveNetTV-Trojan-Dropper_e6e736df1923c47f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版直播站点侧载引流与精简权限伪装

* **行为序列与强迫交互**：
  1. 攻击者将木马重打包为热门第三方免费 IPTV 电视直播应用 `LiveNetTV`（交付文件名 `LiveNetTV_4.7.4_Release.apk`），通过第三方直播下载站向已习惯侧载安装 APK 的用户分发。
  2. 包名采用随机双段十六进制字符串 `com.cff4fcb7fa3ebdc13f.c8b4069c84dcba20f7`，仅申请核心必要的精简权限集合（实测清单 19 项权限），以减少安装前期的权限告警阻力。
* **真实诱骗原话 / 界面文案**：原文未披露下载落地页具体推广文案。

#### 阶段 2：运行时高敏权限放行与无障碍服务诱导授权

* **行为序列与强迫交互**：
  1. 样本启动后触发权限确认交互，在深黑背景上展示系统权限选择框，将 `Files and media`（文件与媒体）与 `SMS`（短信收发与读取）开关默认开启，诱导用户点击底部 `Continue` 放行。
  2. 随后攻击者以电视遥控操作或直播切源优化等工具功能借口，诱导受害者前往系统设置开启该应用的 `AccessibilityService`（无障碍服务）权限。
* **真实诱骗原话 / 界面文案**：

> **【真机运行时权限授权弹窗（真机实拍提取）】**
> * `"Choose what to allow LiveNetTV to access"`（选择允许 LiveNetTV 访问的内容）
> * 默认开启条目：`Files and media (access photos, media, and files on your device)`、`SMS (send and view SMS messages)`，底部按钮为 `Cancel` 与 `Continue`。
>
> **【原文转述话术】**
> * 样本诱导用户开启无障碍服务时，对外宣称用于直播遥控操作或切源优化。

![阶段 2 实景（本机实拍）：纯黑背景上弹出 LiveNetTV 权限授权界面，默认勾选 Files and media 与 SMS 两项高敏权限开关并引导点击右下角 Continue 放行](../../../../assets/samples/android/e6e736df1923_emu_step1.png)

#### 阶段 3：动态 DEX 加载与 PackageInstaller 会话静默投放二阶段木马

* **行为序列与强迫交互**：
  1. 取得无障碍服务（`AccessibilityService` / `AccessibilityNodeInfo`）与安装包权限（`REQUEST_INSTALL_PACKAGES`）后，样本通过 `dynamic_dex_loader` 在运行期加载加密或外置核心载荷逻辑。
  2. 木马调用 `PackageInstaller$Session` 创建应用安装会话投放二阶段银行或远控木马 APK，并借助已获授的无障碍服务自动检索并点击系统包安装器（PackageInstaller）界面的安装确认按钮，在无需用户手动干预的情况下完成二阶段载荷静默落地，同时利用已取得的 `READ_SMS`、`RECEIVE_SMS` 与 `SYSTEM_ALERT_WINDOW` 权限展开短信窃取与覆盖层欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段木马运行期界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **容器与字节明文特征**：标准未加壳 APK（体积 `1,341,795` 字节），含 1 个未加密 `classes.dex`（`891,632` 字节），无商用加壳器命中特征。
* **伪装与签名异常**：包名使用双段随机十六进制串 `com.cff4fcb7fa3ebdc13f.c8b4069c84dcba20f7`，应用图标与名称却冒充 `LiveNetTV`，并使用公开泄露的 AOSP 测试密钥签发。
* **关键权限与 API 原语**：
  * `AndroidManifest.xml` 声明 19 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`。
  * DEX 明文命中 `AccessibilityService`、`AccessibilityNodeInfo`、`dynamic_dex_loader` 与 `package_installer_session`（`PackageInstaller$Session`），形成“动态代码加载 + 会话安装 + 无障碍自动点选确认”的完整投放链路。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 收录实样静态与真机实测剖析；关联父级事件见同目录 `[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md`）
* **真实下载样本**：
  * SHA-256：`e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a`（原始文件名 `LiveNetTV_4.7.4_Release.apk`）
  * 样本总库归档：[LiveNetTV-Trojan-Dropper_e6e736df1923...zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/LiveNetTV-Trojan-Dropper_e6e736df1923_e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a.zip) / [LiveNetTV-Trojan-Dropper_e6e736df1923c47f.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/LiveNetTV-Trojan-Dropper_e6e736df1923c47f.apk)
  * Corpus 归档：[e6e736df1923c47f...apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e6e736df1923c47f/e6e736df1923c47f6624dab18bf6a341995b5e756395256aa0b3f4c43594481a.apk)
