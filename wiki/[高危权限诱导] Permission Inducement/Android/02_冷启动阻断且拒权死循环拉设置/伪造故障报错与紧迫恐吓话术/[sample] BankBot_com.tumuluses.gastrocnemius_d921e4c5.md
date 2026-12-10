# [sample] BankBot 加壳伪装 Music Downloader 借双通知背书与拒权循环诱开无障碍样本剖析（d921e4c5）

* **攻击类型**：高危权限诱导（Android 无障碍服务滥用 + 强加壳反静态混淆 + 伪官方商店空通知背书 + 拒权死循环重拉）
* **活跃时间与地区**：2026 年 · 英语界面（MalwareBazaar 实测在野样本 `MB_111`，面向英语系或通用移动端用户）
* **涉事软件与样本**：
  * **恶意家族**：`BankBot`（归属母事件：`[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据`）
  * **伪装应用与别名**：桌面显示名 `Music Downloader`（`meta-data app_name="g969.do2.boew.ilq"`）；启用别名 `saccharimetry`（`enabled=true`，`Music Downloader`）与休眠换壳别名 `consolute`（`enabled=false`，独立标题 `@7F0E001F` 与图标 `@7F0C0003`）
  * **包名与靶向目标**：`com.tumuluses.gastrocnemius`（生僻医学词汇随机拼接）；Target SDK 28
  * **无障碍与诱导组件**：诱导页面 `com.tumuluses.gastrocnemius/precordial`；无障碍服务 `com.tumuluses.gastrocnemius.tappable`（`canRetrieveWindowContent=True`、`canPerformGestures=True`、全局通配、完全省略 `android:description`）
  * **壳层与签名特征**：`NPManager` 加壳与 `NPStringFog` 字符串加密；主 `classes.dex` 仅 `81,152` 字节；含 700 余个阿拉伯变音符同形单字符方法名（`n.ۥ` / `ۥ۟`）；解密器入口 `pmdm.hyn.r6y7.dc1#attachBaseContext`；根目录加密载荷 `od3KUaQxbf`（XOR `0x4F` 加密，解壳后载荷口径为 `9,626,284` 字节）；`assets/` 含 101 个随机长名加密二进制文件；证书 `META-INF/APKEASYT.RSA` 留有 APK Easy Tool 重打包痕迹
  * **声明权限**：精简声明 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`FOREGROUND_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * **样本哈希与体积**：SHA-256 `d921e4c59b048aa4085712054c1fa0cac28994f8857b519f27a297b8f2c5d77d`；APK 磁盘实测总计 `5,212,446` 字节
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_d921e4c59b048aa4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高强度加壳伪装下载器落地与内存动态脱壳

* **行为序列与强迫交互**：
  1. 样本伪装为 `Music Downloader`（包名 `com.tumuluses.gastrocnemius`），在静态层面叠加 `NPManager` 加壳、`NPStringFog` 字符串加密、700 余个不可读阿拉伯变音符同形单字符方法名，以及 101 个随机长名加密 `assets/` 资源文件，并将清单高危权限压低至极简组合，使常规静态扫描几乎无法提取任何明文 C2 或 UI 文本。
  2. 应用安装并启动后，壳入口 `pmdm.hyn.r6y7.dc1#attachBaseContext` 在内存中动态解密根目录 XOR `0x4F` 加密的 `od3KUaQxbf` 载荷，并实时修复刻意损坏的 DEX 头字段（`class_defs_off`、`data_off`、`map_off`），加载真正的无障碍诱导与银行窃密模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用分发渠道或安装前的外部引流文案。

#### 阶段 2：冷启动直弹无业务功能单按钮 `ALLOW` 强制诱导页

* **行为序列与强迫交互**：
  1. 脱壳完成进入主界面后，`Music Downloader` 未提供任何音乐播放、搜索或下载功能，而是直接拉起仅含 3 个界面元素、73 个字符的极简强制诱导页 `com.tumuluses.gastrocnemius/precordial`。
  2. 界面中部为大片空白，底部提示用户必须授予权限才能运行应用，并放置唯一醒目的深红色按钮 `ALLOW`（`id=button`），彻底剥离取消、跳过或稍后再说选项；按钮文案刻意与 Android 系统授权按钮 `ALLOW` 同名以制造操作惯性。
  3. 用户点击 `ALLOW` 后，通知栏同步弹出 `Music Downloader` 催权横幅，同时跳转至系统无障碍设置列表。
* **真实诱骗原话 / 界面文案**：

> **【主诱导页 `precordial` 界面文案（真机实采）】**
> * 正文提示：`"Please grant the permission shown above for the application to run."`（请授予上方所示权限以运行此应用程序。）
> * 唯一按钮：`"ALLOW"`（允许）

![阶段 2 实景（本机实拍）：Music Downloader 冷启动直接进入 precordial 强制诱导页，顶部状态栏驻留空白正文伪 Play Store 通知，底部仅显示 "Please grant the permission shown above for the application to run." 与唯一红色 "ALLOW" 按钮](../../../../assets/samples/android/d921e4c59b04_raw_frame.png)

#### 阶段 3：跳转系统无障碍设置与“伪 Play Store 空通知”双横幅背书

* **行为序列与强迫交互**：
  1. 应用跳转进入系统无障碍设置列表（`Settings$AccessibilitySettingsActivity`），`DOWNLOADED APPS` 下展示 `Music Downloader (Off)`；由于服务配置完全省略 `android:description`，进入详情页时仅显示 `"No description provided."`。
  2. 跳转后 `+0.8s` 与 `+2.0s` 的真机探针未发现页面叠放异源遮罩，却捕获通知栏同时驻留两条协同通知：一条是 `Music Downloader` 发出的催权横幅，另一条则是**仅显示标题 `Play Store` 而正文完全为空的伪商店通知**，利用状态栏的 Play Store 图标对用户正在进行的授权操作制造官方背书错觉，弱化系统弹出完全控制设备警告（`Allow Music Downloader to have full control of your device?`）时的防备心理。
* **真实诱骗原话 / 界面文案**：

> **【伴随催权通知横幅文案（真机实采）】**
> * `"Please grant accessibility permission to use the application."`（请授予无障碍权限以使用此应用程序。）
>
> **【伪官方商店背书通知文案（真机实采）】**
> * 通知标题：`"Play Store"`（正文完全为空）

#### 阶段 4：拒权返回死循环重拉与全屏手势接管准备

* **行为序列与强迫交互**：
  1. 若受害者在系统高危控制权限弹窗点击 `Deny` 拒绝授权并返回，应用在 `+2.0s` 内立刻重拉 `precordial` 强制诱导页并再次推送 `Music Downloader` 催权通知横幅。
  2. 在拒权后 `+5.5s` 与 `+10.5s` 的持续观测中，设备始终被锁死在 `precordial` 单按钮 `ALLOW` 诱导页，形成拒权死循环，持续施压逼迫用户开启支持 `canRetrieveWindowContent=True` 与 `canPerformGestures=True` 的全局无障碍控制权限。
* **真实诱骗原话 / 界面文案**：

> **【拒权重拉界面与通知复现文案】**
> * 诱导页重复锁定：`"Please grant the permission shown above for the application to run."`（唯一按钮：`"ALLOW"`）
> * 通知栏重复推送：`"Please grant accessibility permission to use the application."`

![阶段 4 实景（本机实拍 UTG 8 帧全链路流转图）：完整记录从 precordial 单按钮 ALLOW 诱导页跳转系统 Accessibility 列表（伴随 Music Downloader 催权横幅与伪 Play Store 空通知）、服务详情 "No description provided."、系统完全控制警告点击 Deny，直至 +2.0s 与 +10.5s 连续重拉回 precordial 页面的拒权死循环](../../../../assets/samples/android/d921e4c59b04_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **极简壳层与重度字符混淆**：
  * 主 `classes.dex` 体积仅 `81,152` 字节，静态 URL 与明文 UI 文本全空，采用 `NPManager` 加壳与 `NPStringFog` 字符串加密，并包含 700 余个不可读阿拉伯变音符同形单字符方法名（如 `n.ۥ` / `ۥ۟`）。
  * 签名证书 `META-INF/APKEASYT.RSA` 留有 APK Easy Tool 重打包工具痕迹。
* **动态内存加载与损坏 DEX 头**：
  * APK 根目录藏匿 XOR `0x4F` 加密载荷 `od3KUaQxbf`（解壳后口径 `9,626,284` 字节；整体压缩打包后 APK 为 `5,212,446` 字节），运行期由 `pmdm.hyn.r6y7.dc1#attachBaseContext` 在内存中解密并修复被故意损坏的 `class_defs_off`、`data_off` 与 `map_off` DEX 头字段。
  * `assets/` 目录下填充 101 个随机长名高熵加密二进制文件干扰特征提取。
* **双启动别名与隐匿无障碍配置**：
  * 声明双启动 `activity-alias`：活跃别名 `saccharimetry`（`enabled=true`，显示 `Music Downloader`）与休眠换壳别名 `consolute`（`enabled=false`，配置独立标题 `@7F0E001F` 与图标 `@7F0C0003`），为获权后的桌面换装伪装预留通道。
  * 无障碍服务 `com.tumuluses.gastrocnemius.tappable` 静态声明 `canRetrieveWindowContent=True`、`canPerformGestures=True`、全局通配监听，并完全省略 `android:description`；伴随权限仅保留 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`FOREGROUND_SERVICE` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页来源（本档案基于 MalwareBazaar 在野样本 `MB_111` 的静态拆壳取证与真机 `emulator-5558` 动态 UTG 破壳实测生成；关联母事件见 `[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据`）
* **真实下载样本**：
  * 完整 SHA-256：`d921e4c59b048aa4085712054c1fa0cac28994f8857b519f27a297b8f2c5d77d`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_d921e4c59b048aa4.apk`
  * 本地原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__d921e4c59b.apk`
  * 本地真机 UTG 实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__d921e4c59b`
