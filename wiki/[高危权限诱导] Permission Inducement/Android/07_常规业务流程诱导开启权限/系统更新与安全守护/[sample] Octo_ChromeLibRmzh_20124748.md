# [sample] Octo_ChromeLibRmzh_20124748（Android Octo 样本假冒 Chrome 结合 Native 库 libRmzh.so 运行期解密载荷与无障碍诱导案）

* **攻击类型**：Android 高危权限诱导 · 品牌冒充型恶意 Dropper、Native `.so` 载荷解密与无障碍“保护设备”泛化话术诱骗（`Octo` / `Coper` 家族）
* **活跃时间与地区**：2023 年在野活跃（2026-12-06 收录归档 · MalwareBazaar 样本池） · 面向 Android 移动端用户
* **涉事软件与样本**：
  * **恶意家族**：`Octo`（`Coper / Octo` 家族）
  * **伪装应用名称 / 包名**：桌面显示名 `Chrome` / 系统无障碍服务名 `Chrome`（复用 `@string/a`） / 包名 `com.freeroad11`（与 Google Chrome 无关）
  * **APK 文件与体积**：`Octo__2012474848.apk`（557,526 字节，外层仅 1 个极简 DEX 7,188 字节）
  * **核心解密组件**：Native 动态库 `libRmzh.so`（运行期解密约 450 KB 高熵二阶段载荷）
  * **SHA-256 哈希**：`201247484840a2db692f6f3011312e0b1ff74d31c55ac23f71d149b8c6f0e2b3`
  * **关键高危权限（Manifest 共声明 30 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_201247484840a2db.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：壳应用投递与 Native 解密隐匿

* **行为序列与强迫交互**：
  1. 样本以假冒 `Chrome` 浏览器外观落盘安装，包名为 `com.freeroad11`，外层 `classes.dex` 体积被压榨至仅 7,188 字节以规避纯 DEX 静态规则分析。
  2. 真实的引导 WebView、银行控屏及无障碍操作逻辑全部封装在高熵二进制数据块中，在运行期由 Native 库 `libRmzh.so` 动态解密约 450 KB 载荷后接管执行。
* **真实诱骗原话 / 界面文案**：外层静态资产仅以 `Chrome` 标识进行身份伪装，动态界面文案于运行期解密生成。

#### 阶段 2：电池优化豁免与常驻通知催权

* **行为序列与强迫交互**：
  1. 应用启动后在顶部弹出白色常驻通知栏卡片 `"Enable service / Chrome"`，并同步显示 Toast 提示 `"Enable Chrome service"`。
  2. 随后触发系统级电池优化豁免请求对话框（`RequestIgnoreBattery`），借助 `Chrome` 名义要求用户点击 `Allow` 放行后台常驻运行。
* **真实诱骗原话 / 界面文案**：

> **【常驻通知卡片与 Toast 催权文案（真机 UTG 实采原话）】**
> * `"Enable service"` / `"Chrome"`（启用服务 / Chrome）
> * `"Enable Chrome service"`（启用 Chrome 服务）
>
> **【系统电池优化豁免弹窗文案（真机 UTG 实采原话）】**
> * `"Let app always run in background?"`（允许应用始终在后台运行吗？）
> * `"Allowing Chrome to always run in the background may reduce battery life."`（允许 Chrome 始终在后台运行可能会缩短电池续航。）
> * `"You can change this later from Settings > Apps & notifications."`（您可以稍后在“设置 > 应用和通知”中更改此设置。）
> * `"Deny"` / `"Allow"`（拒绝 / 允许）

![阶段 2 实景（真机实拍原图）：Octo 样本运行期请求电池优化豁免，顶部常驻 Enable service Chrome 通知并叠加 Enable Chrome service Toast 提示](../../../../assets/samples/android/201247484840_raw_frame.png)

#### 阶段 3：应用内 WebView 引导跳转与“保护设备”无障碍授权诱导

* **行为序列与强迫交互**：
  1. 电池优化步骤结束后，应用打开内置 WebView 引导页 `p031x`，展示 `"Enable Accessibility Service"` 操作指引及蓝色 `Open Settings` 按钮；顶部假冒 `Chrome` 通知卡片保持常驻。
  2. 点击 `Open Settings` 跳转至系统「无障碍」设置列表页，在 `DOWNLOADED APPS` 下展示 `Chrome (Off)` 条目，由于无障碍服务标签与桌面应用名复用同一 `@string/a`，列表中不出现任何“无障碍/辅助”语义提示。
  3. 点开 `Chrome` 无障碍服务详情页后，界面列出 `Use Chrome` 开关及 `Chrome shortcut / Hold volume keys` 选项，下方服务说明套用泛化安全话术 `"Enable this service to protect your device"` 诱导用户开启。
  4. 若用户点击系统警告弹窗的 `Deny` 并返回（真机拒权测试 +2.0 秒至 +10.5 秒），该版本未直接强行死循环锁屏，而是退回系统桌面（可见桌面上的伪装 `Chrome` 图标），同时保持顶部 `"Enable service / Chrome"` 通知常驻等待再次触发。
* **真实诱骗原话 / 界面文案**：

> **【应用内 WebView 引导页文案（真机 UTG 实采原话）】**
> * `"Enable Accessibility Service"`（启用无障碍服务）
> * `"• Find 'Chrome'"`（• 找到 'Chrome'）
> * `"• Set switch ON"`（• 将开关设为开启）
> * `"Open Settings"`（打开设置）
>
> **【无障碍服务详情页伪装安全说明（真机 UTG 实采原话）】**
> * `"Use Chrome"`（使用 Chrome）
> * `"Chrome shortcut / Hold volume keys"`（Chrome 快捷方式 / 长按音量键）
> * `"Enable this service to protect your device"`（启用此服务以保护您的设备）

![阶段 3 实景（真机实拍 9 帧 UTG 序列图）：完整展示电池优化豁免、p031x 引导页、系统无障碍列表与“保护设备”详情页及拒权退回桌面后通知常驻的行为流转](../../../../assets/samples/android/201247484840_utg_storyboard.png)

#### 阶段 4：跨应用覆盖、短信窃取与反卸载驻留

* **行为序列与强迫交互**：
  1. 获授无障碍权限后，由 `libRmzh.so` 解密的二阶段载荷可读取全窗口界面节点并实施跨应用界面覆盖或自动化点击。
  2. 配合 Manifest 中声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 与 `BIND_DEVICE_ADMIN` 权限，实现短信验证码拦截窃密与设备管理员防卸载驻留。
* **真实诱骗原话 / 界面文案**：后台窃密阶段无新增界面文案披露。

---

### 真实样本静态逆向与代码对抗特征

* **Native 解密与极简外层 DEX 架构（确定性字节核验）**：
  * 标准未加壳 APK 体积 557,526 字节，外层 `classes.dex` 仅 7,188 字节，商用加壳特征命中为空。
  * 运行期依赖 Native 动态库 `libRmzh.so` 解密 450 KB 级别高熵二阶段载荷。
* **AndroidManifest.xml 关键权限与组件配置**：
  * 清单共声明 30 项权限，明文命中：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。
  * 明文引用系统类：`AccessibilityService`。
* **类名混淆与界面标签对抗特征**：
  * 无障碍服务标签复用 `@string/a` 与应用名同源（`Chrome`），包名 `com.freeroad11` 与品牌完全脱节。
  * Activity 名称全面短混淆为 `p024y`、`p091e`、`p041x` 等，并混入 20 余个随机字母类名进行干扰。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地实测在野样本逆向与真机 UTG 取证档案，无外部网页报告链接。
* **真实下载样本**：
  * SHA-256：`201247484840a2db692f6f3011312e0b1ff74d31c55ac23f71d149b8c6f0e2b3`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_201247484840a2db.apk`
