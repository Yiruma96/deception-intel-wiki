# [sample] SpyNote_WeChatBlank_cdc1ac84（2026 年劫持微信包名与空白应用名的 99 项全权限远控样本）

* **攻击类型**：高危权限诱导 · Android 无障碍服务与全设备权限劫持（国民级应用包名伪冒 + 空白应用名隐身 + 无 DEX/SO 结构规避）
* **活跃时间与地区**：2026-11-19（捕获自 MalwareBazaar；公开样本情报未披露具体受害地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族**：SpyNote / CraxsRAT 系列
  * **伪装包名 / 桌面显示名**：劫持微信官方包名 `com.tencent.mm`，而应用展示名置空为 `""`（无标题隐身）
  * **签名证书（自签垃圾信息）**：`Common Name: Hello, Organizational Unit: Ydudid, Organization: Hdhd, Locality: However, State/Province: Gshsus, Country: MG`
  * **高危权限与配置**：`minSdk=16`、`targetSdk=28`；`AndroidManifest.xml` 声明多达 **99 项权限**，命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`CAPTURE_AUDIO_OUTPUT`、`ANSWER_PHONE_CALLS`、NFC、相机及通话记录等
  * **SHA-256**：`cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be`
  * **本地样本归档**：
    * APK 实体：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_cdc1ac840f30a0a4.apk`
    * 加密原始归档（密码 `infected`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_cdc1ac840f30_cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：国民级包名劫持与空白名称隐身

* **行为序列与强迫交互**：
  1. 样本直接冒用微信官方包名 `com.tencent.mm` 混淆安全检查与用户认知，但签名证书为随机生成的垃圾自签信息（`CN=Hello, C=MG`），与官方公钥完全冲突。
  2. 刻意将应用展示名置空（`""`），使样本在设备桌面及系统“已下载的应用 / 无障碍服务列表”中呈现为空白条目，降低用户察觉和定位卸载的概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（本样本主界面以空白应用名隐身为主；同类社交/通讯修复诱导机制在启动前置弹窗中常以恢复功能或查看消息为由强迫跳转权限页，见下方同序列机制参照图）。

![阶段 1 实景（同序列机制参照）：同类通讯修复诱导样本（Voicemail）在启动时弹出 Action Required (1/2) 前置阻断框，引导用户点击 OK 前往设置开启无障碍服务](../../../../assets/samples/android/36158735c544_emu_step1.png)

#### 阶段 2：压低目标 SDK 与 99 项极端权限集中声明

* **行为序列与强迫交互**：
  1. 样本将 `targetSdk` 刻意压低至 28（Android 9），并在清单中一次性铺满 99 项高敏权限，涵盖无障碍绑定、悬浮窗遮罩、短信读写、通话接听与音频输出捕获等全设备控制能力。
  2. 在系统设置或诱导交互链中，通常借由跨窗悬浮提示或后台白名单授权窗口与无障碍列表页并发叠加，驱使用户连续放行无障碍权限与后台驻留权限。
* **真实诱骗原话 / 界面文案**：原文未披露本样本独有的弹窗台词（下方参照图展示了同类 SpyNote 序列在无障碍设置页顶部叠加 `Update / Attention required` 通知卡并发弹出后台保活授权框的典型形态）。

![阶段 2 实景（同序列机制参照）：同类诱导样本在系统无障碍列表页上方并发显示顶部通知卡（Update / Attention required），同时中央弹出后台持续运行授权框（Let app always run in background?）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：无障碍授权与后台持久化驻留

* **行为序列与强迫交互**：
  1. 结合 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 与 `WRITE_SETTINGS` 等声明权限，样本在运行期引导或劫持用户进入系统设置完成无障碍与悬浮窗授权。
  2. 依托空白应用名及 99 项全权限基础，一旦获权即可在后台长期驻留并阻止用户回退撤权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全设备远控与隐私数据窃取

* **行为序列与强迫交互**：
  1. 凭借声明的无障碍服务、短信收发（`READ_SMS` / `SEND_SMS`）、通话接听（`ANSWER_PHONE_CALLS`）、音频捕获（`CAPTURE_AUDIO_OUTPUT`）及已安装应用查询（`QUERY_ALL_PACKAGES`）权限，实施短信拦截、通话录音与全设备远控操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地磁盘实测字节边界**：
  * 本地 APK 共包含 714 个 ZIP 条目，实测 `dex_count=0` 且无 `.so` 原生库文件，仅包含 `META-INF/CERT.RSA` 证书及 `AndroidManifest.xml` 等资源清单。
  * 注：早先情报记录中提及典型的自动化生成器无障碍类名 `genoms.filter.mega.ClassGen12` 以及经保护处理的 DEX 载荷形态，但经本地静态磁盘实测确认当前落盘样本无明文 DEX，因此类名级及代码实现细节无法通过静态 DEX 反编译复核，仅可依据清单与证书字节锚点确认其权限与伪装边界。
* **静态字节明确锚点**：
  * **包名-证书强冲突**：包名为 `com.tencent.mm` 但签名为自签垃圾字段（`CN=Hello, OU=Ydudid, O=Hdhd, L=However, C=MG`），应用展示名置空为 `""`。
  * **清单异常指标**：`minSdk=16`、`targetSdk=28`，声明 99 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`，界面文本相关字符串命中 `login` 字样。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报告（本篇基于 MalwareBazaar 2026-11-19 捕获实样与本地静动态证据整理，归属母事件 `[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **真实下载样本**：
  * 样本 SHA-256：`cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be`
  * 本地样本总库路径（APK）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_cdc1ac840f30a0a4.apk`
  * 本地样本总库路径（原始加密归档）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_cdc1ac840f30_cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.zip`
