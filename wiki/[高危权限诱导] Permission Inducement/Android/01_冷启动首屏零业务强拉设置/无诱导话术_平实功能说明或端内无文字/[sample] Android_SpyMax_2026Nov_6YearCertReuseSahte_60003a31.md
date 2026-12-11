# [sample] Android_SpyMax_2026Nov_6YearCertReuseSahte_60003a31（2026-11-16 跨越六年证书复现实样 spymax：2026 年在野构建沿用 2020 年土耳其占位证书 sahte@gmail.com 与默认包名 package.name.suffix）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与远控木马（跨越六年复用构建器默认签名证书 + 缺 XML 元数据无障碍服务 + 动态 DEX 加载）
* **活跃时间与地区**：2026-11-16 首次捕获（`MalwareBazaar_Live_2026` 收录，原始交付文件名 `ready.apk`；签名证书与模板可追溯至 2020 年同类构建）· 签名证书含土耳其语占位字段（`sahte@gmail.com`、`ST=SANANE`、`C=rb`），具体受害地区与感染量未在单包档案中披露
* **涉事软件与样本**：伪装显示名 `spymax`（构建器默认占位包名 `package.name.suffix`，`targetSdk=22`）；恶意家族 `SpyMax`（`SpyNote / SpyMax` 家族）；签名证书主题 `Email Address: sahte@gmail.com, Common Name: Benim ismim, Organizational Unit: Benim Firmam, Organization: Benim Firmam, Locality: Antan, State/Province: SANANE, Country: rb`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`（清单实测声明 28 项权限 / 报告统计 29 项权限；`a11y=1`、`admin=0`、`vpn=0`）；APK SHA-256 `60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd`（归档 ZIP SHA-256 `7612c39e012aeaf82ee21283c0293f0f6eeda52d8fa6c1efc858a09ac3501a64`；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_60003a3160ae4fe9.apk` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_60003a3160ae_60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：默认构建器模板投递与全量敏感权限集中索取

* **行为序列与强迫交互**：
  1. 攻击者于 2026-11-16 在野投递名为 `ready.apk`（体积 `35,324` 字节）的 `SpyMax` 远控安装包，未修改地下构建器默认配置，直接保留占位包名 `package.name.suffix` 与默认显示名 `spymax`，并复用与 2020 年 `corona live 1.1`（`8b48c125`）完全一致的土耳其语占位签名证书。
  2. 由于样本将 `targetSdkVersion` 设低至 `22`，在高版本 Android 真机安装并启动后，系统会先弹出旧版应用权限复核页（`Choose what to allow spymax to access`），将短信（`SMS`）、通话记录（`Call logs`）、通讯录（`Contacts`）、文件与媒体（`Files and media`）、相机（`Camera`）、麦克风（`Microphone`）、位置（`Location`）和电话（`Phone`）共 8 组敏感权限开关全部默认置为开启状态，底部提供 `Cancel` 与 `Continue` 按钮，诱导用户直接点击 `Continue` 一次性放行。
* **真实诱骗原话 / 界面文案**：

> **【默认构建器应用命名（`AndroidManifest.xml`）】**
> * `"spymax"`（直接沿用地下生成器默认应用显示名与占位包名 `package.name.suffix`，未提供任何合法业务说明文案）

![阶段 1 实景（本机实拍）：SHA-256 前缀 60003a3160ae 真机运行实采画面，系统权限复核页显示 Choose what to allow spymax to access，短信、通话记录、联系人、文件与媒体、相机、麦克风、位置与电话权限开关全部默认开启](../../../../assets/samples/android/60003a3160ae_emu_step1.png)

#### 阶段 2：静默注册无元数据无障碍服务与系统全权控制授权

* **行为序列与强迫交互**：
  1. 样本在清单文件中声明了绑定 `BIND_ACCESSIBILITY_SERVICE` 权限的 `AccessibilityService` 服务组件，但刻意省略无障碍配置 XML 元数据，不向用户展示服务用途说明。
  2. 用户在运行期或受外部社工引导进入系统「无障碍（Accessibility）」已下载服务列表并点开该条目开关后，系统弹出完全控制警告框（提示可查看并控制屏幕、查看并执行操作），一旦点击授权，木马即可接管屏幕读取与自动点击能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内附加引导弹窗话术（属缺失 XML 元数据的静默无障碍服务注册模式）。

![阶段 2 实景（本机实拍 · 同机制系统无障碍授权目标页参照）：真机 UTG 7 帧流转参照，展示 Android 系统 Accessibility 服务列表及勾选后弹出的 Allow ... to have full control of your device? 系统级完全控制授权确认框（注：该参照图源自同机制样本 Protezione Cliente）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：动态 DEX 加载与全量隐私数据窃取

* **行为序列与强迫交互**：
  1. 在取得无障碍控制权及短信、通话记录、通讯录、麦克风等高危运行时权限后，木马可在后台持续窃取用户短信（含一次性验证码）、通话记录、联系人名单与环境录音。
  2. 样本 DEX 内置 `dynamic_dex_loader`（`DexClassLoader`）原语，支持在运行期动态加载扩展 DEX 载荷，并配合 `SYSTEM_ALERT_WINDOW` 悬浮窗与 `WRITE_SETTINGS` 修改系统设置权限实现跨应用覆盖与长期驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与明文可读性**：未加壳标准 APK，体积 `35,324` 字节，仅含 1 个未加密 DEX 文件（共 `43,876` 字节），无商用加壳特征。
* **清单权限与高危原语**：`AndroidManifest.xml` 实测声明 28 项权限（原归档统计含衍生权限共 29 项），明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；DEX 明文命中 `dynamic_dex_loader`。
* **跨六年构建器指纹与证书复用**：
  * 签名证书主题（Subject）硬编码为土耳其语戏谑占位字段：`Email Address: sahte@gmail.com`（土耳其语“假”）、`CN=Benim ismim`（“我的名字”）、`OU=Benim Firmam`、`O=Benim Firmam`、`L=Antan`、`ST=SANANE`（“关你什么事”）、`C=rb`。
  * 经与 2020 年捕获的同家族 `corona live 1.1`（SHA-256：`8b48c12522aad0a2125e71a08403e1c6590295de30a12b97e9c2404caba03d69`）逐字段比对，二者在跨越整整 6 年后仍完全复用同一地下生成器默认 keystore、默认包名 `package.name.suffix` 及省略 XML 元数据的无障碍服务模板。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立网页报告（本篇为 `MalwareBazaar_Live_2026` 收录单包实样逆向归档）
* **真实下载样本**：
  * `SpyMax` APK（SHA-256：`60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd`，归档 ZIP SHA-256：`7612c39e012aeaf82ee21283c0293f0f6eeda52d8fa6c1efc858a09ac3501a64`）：
    * 样本总库 Payload：[SpyMax_60003a3160ae4fe9.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyMax_60003a3160ae4fe9.apk)
    * 样本总库原始归档（密码 `infected`）：[SpyMax_60003a3160ae_60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyMax_60003a3160ae_60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.zip)
    * 调研语料解包样本：[60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/60003a3160ae4fe9/60003a3160ae4fe9419814290713ff87971a50e79ac4e4aeb4c2cfc9ef001bfd.apk)
    * 关联主事件档案：[SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/[事件]%20SpyMax衍生木马Craxs%20Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md)
