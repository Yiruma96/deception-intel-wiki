# [sample] 2026年12月 Ajina 乌兹别克相册诱饵西里尔同形字混淆窃密实样（mеning rаsmlаrim，816b10d7）

* **攻击类型**：Android 银行木马 / 短信窃密木马（免无障碍同形字社工诱骗）
* **活跃时间与地区**：2026-12-06 实时在野捕获（MalwareBazaar）；面向乌兹别克斯坦及中亚地区用户，通过 Telegram / WhatsApp 群组传播，感染量与涉案金额原文未披露。
* **涉事软件与样本**：
  * **恶意家族**：`Ajina`（中亚银行与短信窃密木马家族）
  * **原始交付文件名 / 显示名**：`Mening_Rasmlarim_AjinaBanker_816b10d7a92f.apk` / `mеning rаsmlаrim`（乌兹别克语“我的照片”，名称混入西里尔与拉丁同形异义字符）
  * **包名与目标版本**：`kak.menya.zaebal`（含俄语粗口词组；`targetSdk=33`）
  * **签名证书**：原档案记载由泄露的 AOSP 测试密钥（`CN=Android, E=android@android.com, L=Mountain View`）签发（离线压缩条目核验中证书条目列表为空）
  * **外链资源**：`hxxps://i[.]gifer[.]com/OVTb[.]gif`（虚假相册加载遮罩动图）
  * **高危权限与敏感 API（13 项权限，零无障碍服务声明）**：`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`DUMP` 等；DEX 命中 `AccessibilityNodeInfo`、`MediaProjection` 与锁屏状态检查原语（`keyguard_pin_check`）
  * **文件体积与哈希**：APK 体积 `2,656,019` 字节（共 692 个条目，单 `classes.dex` 约 `2,557,300` 字节）；SHA-256 `816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Ajina_816b10d7a92f_816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ajina_816b10d7a92f6149.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒群组投递“我的照片”同形字诱饵

* **行为序列与强迫交互**：
  1. 攻击者通过 Telegram、WhatsApp 群组向乌兹别克语及中亚地区用户投递名为 `mеning rаsmlаrim`（意为“我的照片”）的安装包 `Mening_Rasmlarim_AjinaBanker_816b10d7a92f.apk`（`2,656,019` 字节），利用查看私密相册的社工诱饵诱导受害者下载侧载。
  2. 应用显示名称刻意混排西里尔字母与拉丁字母同形字，以规避基于纯拉丁词表的家族文本匹配。
* **真实诱骗原话 / 界面文案**：

> **【应用名称同形字伪装文案】**
> * `"mеning rаsmlаrim"`（乌兹别克语“我的照片”，刻意混合西里尔与拉丁同形字符）

#### 阶段 2：运行时高敏权限请求与虚假加载动图掩护

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中不声明 `AccessibilityService`（无障碍声明数为零）、设备管理器或 VPN，避免触发无障碍服务专项拦截。
  2. 启动后，应用直接请求包括通讯录（`READ_CONTACTS`）、短信读写与接收（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）、拨打电话（`CALL_PHONE`）与系统转储（`DUMP`）在内的 13 项权限，同时内嵌外链动图 `hxxps://i[.]gifer[.]com/OVTb[.]gif` 作为虚假加载遮罩拖延用户操作。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统运行时权限弹窗文案（本机实拍实景）】**
> * `"Allow mening rasmlarim to access your contacts?"`（是否允许 mening rasmlarim 访问您的通讯录？，选项：`Allow` / `Deny`）

![阶段 2 实景（本机实拍）：灰色背景上浮出系统运行时权限对话框，询问“Allow mening rasmlarim to access your contacts?”，诱导授予通讯录等敏感权限](../../../../assets/samples/android/816b10d7a92f_emu_step1.png)

#### 阶段 3：后台静默窃取短信 OTP 与锁屏监测

* **行为序列与强迫交互**：
  1. 获得权限后，木马在虚假相册加载画面掩护下于后台静默运行。
  2. 攻击载荷利用短信读取与接收权限自动抓取并外传银行与数字钱包一次性验证码（OTP），同时结合 `MediaProjection` 与锁屏状态检测（`keyguard_pin_check`）支撑后续屏幕数据与凭据窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Unicode 同形字混淆与包名特征**：应用名称 `mеning rаsmlаrim` 同时混用 `CYRILLIC` 与 `LATIN` 字符集（混合可混淆字符）；包名为俄语粗口拼写 `kak.menya.zaebal`，目标版本为 `targetSdk=33`。
* **清单权限与 DEX 原语特征**：APK 含 692 个条目与单个未加壳 `classes.dex`（`2,557,300` 字节）。`AndroidManifest.xml` 声明 13 项权限（含 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`DUMP`），未声明 `AccessibilityService` 或 `BIND_ACCESSIBILITY_SERVICE`；DEX 字节中命中 `AccessibilityNodeInfo`、`MediaProjection` 以及锁屏检测原语 `keyguard_pin_check`（`a11y_find_by_text`）。
* **资源与构建流水线特征**：原档案记载 ARSC 资源表使用 MT Manager 混淆键 `MT_Bin cp2lvJQE`（映射到 `Accessibility Service` 文案）及外链动态图 `hxxps://i[.]gifer[.]com/OVTb[.]gif`，并由泄露的 AOSP 测试密钥（`CN=Android, E=android@android.com, L=Mountain View`）签发（离线静态提取核验未检出商用加壳器，且压缩包证书文件列表为空），与同日捕获的 `MyGov.uz` 变种（`df42eaee`）呈现相近构建线索。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地落盘实样静态逆向与动态观测的独立样本档案，无外部独立网页报告。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（首次捕获：`2026-12-06`），SHA-256：`816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1`
  * 本地解包样本：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ajina_816b10d7a92f6149.apk`
  * 本地加密归档包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Ajina_816b10d7a92f_816b10d7a92f614960eb5d2a9ffd78c9a2343a4b5af6fc44b4e59fb585cc13c1.zip`
