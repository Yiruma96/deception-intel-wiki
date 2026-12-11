# [sample] Android_SpyNote_2026Nov_WeChatPkgBlankLabel_800870d6（2026 年 11 月 SpyNote 仿冒微信包名与空白应用名样本分析）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（国民级超级应用包名仿冒 + 空白应用名视觉隐匿 + 降级 `targetSdk` 清单声明）
* **活跃时间与地区**：2026 年 11 月 19 日在野捕获（`MalwareBazaar_Live_2026` 收录）· 签名证书指向印度拉贾斯坦邦斋浦尔（`Locality: Jaipur, State/Province: Rajeshthan, Country: IN`）；具体受害人数与实际投放范围未披露
* **涉事软件与样本**：盗用微信官方包名 `com.tencent.mm`（`targetSdk=25`，原始交付文件名 `33adf4fbef55a950720aa96a757a816d.apk`，应用显示名 `app_name` 置为空字符串 `''`）；恶意家族 `SpyNote`；无障碍服务类 `genoms.filter.mega.ClassGen12`；签名证书 `Common Name: Astra sig, Organizational Unit: Hello , Organization: Sms I think , Locality: Jaipur, State/Province: Rajeshthan, Country: IN`（`META-INF/CERT.RSA`）；清单扫描命中高危权限与组件 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`CAPTURE_AUDIO_OUTPUT`、`ANSWER_PHONE_CALLS`（元数据记录全清单声明达 99 项权限，本地清单长列表截取段外部分未全展）；APK SHA-256 `800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79`（归档 ZIP SHA-256 `5330bbe0c37c50c1c7d094ec4989d9fb7ba941e284d5eee78f4e59f04521734f`；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_800870d676328641.apk`；原始加密归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_800870d67632_800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗用微信官方包名与降级版本打包交付

* **行为序列与强迫交互**：
  1. 样本以随机哈希名 `33adf4fbef55a950720aa96a757a816d.apk` 在野分发，其 `AndroidManifest.xml` 直接仿冒国民级即时通讯应用微信的官方包名 `com.tencent.mm`，企图在侧载安装或系统信息排查中借知名应用包名制造可信假象。
  2. 包内将 `targetSdkVersion` 刻意降级为 `25`（Android 7.1），用以规避新版 Android 系统对后台行为及高危权限的运行时收紧策略，并以明显手工填写的印度自签地下测试证书（`CN=Astra sig, O=Sms I think, L=Jaipur, ST=Rajeshthan, C=IN`）完成签名。
* **真实诱骗原话 / 界面文案**：

> **【清单伪装标识（`AndroidManifest.xml`）】**
> * 包名：`com.tencent.mm`（冒用微信官方包名）
> * 显示名称：`""`（`app_name` 置为空白，隐藏系统列表与桌面文字标题）

#### 阶段 2：空白应用名视觉隐匿与「登录 / 权限要求」引导框架

* **行为序列与强迫交互**：
  1. 由于应用显示名称 `app_name` 被刻意置为空字符串 `''`，安装后在桌面启动器及系统应用管理列表中几乎不呈现可辨识文字标题，提高普通用户识别与主动卸载的难度。
  2. 资源与清单扫描确认包内预置了登录界面 UI 字符串（`login UI`）以及 `SYSTEM_ALERT_WINDOW`（悬浮窗）、`REQUEST_INSTALL_PACKAGES`（安装未知应用）与短信读写权限，构成在端内触发强迫授权提示与登录墙协同引导的前置条件。
* **真实诱骗原话 / 界面文案**：原文未披露本包独立弹窗对白（本本地实样为无 `classes.dex` 的资源与清单壳体，仅可见空白 `app_name` 与登录界面标识）。

![阶段 2 实景（系统机制参照：同序列样本 21a682236b42 实拍）：演示同类权限滥用样本弹出“Permission required / Enable permission ... to continue”强迫提示框及拒权后循环重弹机制](../../../../assets/samples/android/21a682236b42_utg_storyboard.png)

#### 阶段 3：无障碍服务清单绑定与系统完全控制授权目标

* **行为序列与强迫交互**：
  1. 清单内注册了无障碍服务组件 `genoms.filter.mega.ClassGen12`，并声明 `BIND_ACCESSIBILITY_SERVICE` 权限。
  2. 当同类完整远控流程在端内驱动跳转至系统「Accessibility」（无障碍）列表时，受害者看到的条目仍缺失正常品牌解释文字；点击进入开启开关并确认系统完全控制警告框后，恶意服务即可获得全局界面监听与交互能力。
* **真实诱骗原话 / 界面文案**：原文未披露本包无障碍服务描述原文。

![阶段 3 实景（系统机制参照：同序列样本 0960616a0aeb 实拍）：展示 Android 系统 Accessibility 服务列表、无描述详情页及“Allow ... to have full control of your device?”授权确认弹窗](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：全量高危权限覆盖与本地零 DEX 静态边界

* **行为序列与强迫交互**：
  1. 清单层面密集声明了 `MANAGE_EXTERNAL_STORAGE`（全盘文件管理）、`CAPTURE_AUDIO_OUTPUT`（音频输出捕获）、`ANSWER_PHONE_CALLS`（接听电话）、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`、`QUERY_ALL_PACKAGES` 等高危权限，与常规仅声明 3–4 项权限的极简木马形成鲜明对比。
  2. 需严格注明实测边界：该本地落盘 APK（`3,101,291` 字节，714 个 ZIP 条目）内部实测 `dex_count=0`（不包含 `classes.dex` 可执行字节码），因此上述无障碍交互与远控窃密逻辑在该单包文件内尚未附带可逆向执行的 DEX 代码体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与零 DEX 实证边界**：APK 文件总大小 `3,101,291` 字节，ZIP 容器共包含 714 个条目及 `META-INF/CERT.RSA` 签名文件，但实测 `dex_count=0`（无 `classes.dex`），属于无可执行代码的清单/资源占位包，静态字节分析仅能确认清单与资源层证据。
* **清单高危声明命中**：`AndroidManifest.xml` 明确命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`（组件类 `genoms.filter.mega.ClassGen12`）、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`CAPTURE_AUDIO_OUTPUT`、`ANSWER_PHONE_CALLS` 以及登录界面字符串。
* **包名与证书强冲突特征**：包名冒用 `com.tencent.mm`（正版微信）且 `targetSdk=25`、`app_name=''`，但签名证书为完全无关的地下测试证书（`CN=Astra sig, OU=Hello , O=Sms I think , L=Jaipur, ST=Rajeshthan, C=IN`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 `MalwareBazaar_Live_2026` 收录单包实样清单级静态取证归档）
* **真实下载样本**：
  * `SpyNote` APK（SHA-256：`800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79`；归档 ZIP SHA-256：`5330bbe0c37c50c1c7d094ec4989d9fb7ba941e284d5eee78f4e59f04521734f`）：
    * 样本总库载荷归档：[SpyNote_800870d676328641.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_800870d676328641.apk)
    * 样本总库原始加密归档（密码 `infected`）：[SpyNote_800870d67632_800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_800870d67632_800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip)
    * 语料库解包实体：[800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/800870d676328641/800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.apk)
    * 语料库原始归档：[800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/800870d676328641/800870d67632864179c5198adfbb2ec959e420ca7a27482f14380ef39848cb79.zip)
