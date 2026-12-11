# [sample] Octo_ChromeAESProtect_5f3ccbc1（Android Octo 样本冒充 Chrome 壳应用结合 AES 加密二阶段 DEX 与无障碍强迫循环诱导案）

* **攻击类型**：Android 高危权限诱导 · 品牌冒充型恶意 Dropper、无障碍服务（Accessibility Service）跨窗催权与拒权循环拦截（`Octo` / `Coper` 家族）
* **活跃时间与地区**：2023 年在野活跃（2026-12-06 收录归档 · MalwareBazaar 样本池） · 面向 Android 移动端用户
* **涉事软件与样本**：
  * **恶意家族**：`Octo`（`Coper / Octo` 家族）
  * **伪装应用名称 / 包名**：桌面显示名 `Chrome` / 系统无障碍服务名 `Chrome`（均指向 `@string/a=Chrome`） / 包名 `com.earlysince27`（与 Google Chrome 官方包名无关）
  * **APK 文件与体积**：`Octo__5f3ccbc143.apk`（2,381,042 字节，内含 1 个未加壳 DEX 文件 4,834,232 字节）
  * **SHA-256 哈希**：`5f3ccbc143370c214b2afcbbb3d54a0f9cdc8e9e09f266800700ea0532353957`
  * **关键高危权限（Manifest 共声明 34 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_5f3ccbc143370c21.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装伪造与壳应用落地

* **行为序列与强迫交互**：
  1. 样本以假冒 Google `Chrome` 浏览器的安装包形态投递至受害者 Android 设备，包名使用随机字符串 `com.earlysince27`，但应用桌面标签与系统无障碍服务名称均硬编码为 `@string/a=Chrome`。
  2. 外层 APK 未采用商用整体加壳，但将真实控屏与诱导执行代码通过 AES 加密藏于十六进制 MD5 命名的资产文件（如 `src/AF5EE28C7D99D788F1E2B8A0F...`）中，运行期再动态解密加载二阶段 DEX。
* **真实诱骗原话 / 界面文案**：安装包静态元信息中仅以品牌名称冒充系统/官方浏览器，独立引导文案在运行期解密呈现。

#### 阶段 2：冷启动常驻通知与电池优化豁免请求

* **行为序列与强迫交互**：
  1. 应用冷启动后立即在系统状态栏与下拉通知栏常驻置顶黑色/深色提示卡片，催促用户启用 `"Chrome"` 服务，同时在屏幕下方弹出 Toast 提示 `"Enable Chrome service"`。
  2. 第一步先调用系统电池优化豁免弹窗（`RequestIgnoreBattery`），以 `"Chrome"` 名义诱导用户点击 `Allow` 允许其在后台持续运行，为后续持久化与高危无障碍控屏铺路。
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

![阶段 2 实景（真机实拍原图）：Octo 样本运行期冷启动界面，顶部常驻 Enable service Chrome 通知卡片，前台弹出电池优化豁免确认框并叠加 Enable Chrome service 提示](../../../../assets/samples/android/5f3ccbc14337_raw_frame.png)

#### 阶段 3：端内无障碍引导、泛化安全话术与拒权死循环拦截

* **行为序列与强迫交互**：
  1. 跳过或完成电池优化弹窗后，应用立即弹出空白标签 Activity（`com.earlysince27.p040j`，`android:label` 为空串）承载的引导页 `"Enable Accessibility Service"`，指示用户寻找 `'Chrome'` 并开启开关，提供蓝色 `Open Settings` 按钮。
  2. 点击 `Open Settings` 后直接跳转系统「无障碍（Accessibility）」设置列表页，此时在 `DOWNLOADED APPS` 栏目下出现冒充官方浏览器的 `Chrome (Off)` 条目，而顶部 `"Enable service / Chrome"` 通知卡片全程常驻。
  3. 点进服务详情页后，页面显示 `"Use Chrome"` 与 `"Chrome shortcut / Hold volume keys"` 选项，无障碍服务说明文字采用泛化设备保护话术 `"Enable this service to protect your device"`，掩盖其实际申请读取全屏内容与控件 ID 的最高权限。
  4. **拒权回环机制**：真机动态测试（点按系统警告弹窗中的 `Deny` 或返回退出）显示，用户拒绝授权返回后 2.0 秒至 10.5 秒内，样本立即重新拉起同一 `Enable Accessibility Service` 诱导页面并伴随 `"Enable Chrome service"` Toast 提示，持续阻断正常退出（`RELAUNCHED_LURE_DIALOG`）。
* **真实诱骗原话 / 界面文案**：

> **【应用内无障碍引导页文案（真机 UTG 实采原话）】**
> * `"Enable Accessibility Service"`（启用无障碍服务）
> * `"• Find 'Chrome'"`（• 找到 'Chrome'）
> * `"• Set switch ON"`（• 将开关设为开启）
> * `"Open Settings"`（打开设置）
>
> **【无障碍服务详情页伪装安全说明（真机 UTG 实采原话）】**
> * `"Use Chrome"`（使用 Chrome）
> * `"Chrome shortcut / Hold volume keys"`（Chrome 快捷方式 / 长按音量键）
> * `"Enable this service to protect your device"`（启用此服务以保护您的设备）

![阶段 3 实景（真机实拍 9 帧 UTG 序列图）：完整记录从电池优化弹窗、p040j 引导页、系统无障碍列表与服务详情页“保护设备”话术到拒权返回后重复拉起诱导页的循环过程](../../../../assets/samples/android/5f3ccbc14337_utg_storyboard.png)

#### 阶段 4：窃密、短信拦截与设备管理防卸载

* **行为序列与强迫交互**：
  1. 一旦用户被循环催权诱导打开无障碍开关，二阶段 AES 解密载荷即可依托 `AccessibilityService` 与 `AccessibilityNodeInfo` 能力读取前景屏幕内容与控件节点，实施跨应用遮罩、银行凭证窃取或自动点击授权。
  2. 结合 Manifest 声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 权限截获短信验证码，并借助 `BIND_DEVICE_ADMIN` 设备管理器权限与 `WRITE_SETTINGS` 实现防卸载及持久驻留。
* **真实诱骗原话 / 界面文案**：后台窃密与拦截阶段无新增独立诱骗文案披露。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 静态结构（确定性字节核验）**：
  * 未加壳标准 APK（体积 2,381,042 字节），包含 1 个主 DEX（4,834,232 字节），商用加壳特征命中为空。
  * 真实引导与控屏逻辑以 AES 加密二阶段 DEX 形态存放在以 MD5 十六进制命名的资产文件中（如 `src/AF5EE28C7D99D788F1E2B8A0F...`）。
* **AndroidManifest.xml 关键权限与组件配置**：
  * 清单共声明 34 项权限，明文命中：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。
  * DEX 代码明文命中核心无障碍类：`AccessibilityService`、`AccessibilityNodeInfo`。
* **类名混淆与界面标签对抗特征**：
  * 应用名称与无障碍服务名称均绑定至同一字符串资源 `@string/a="Chrome"`，造成桌面图标与系统无障碍列表条目同名混淆。
  * 引导页 Activity `com.earlysince27.p040j` 的 `android:label` 刻意设为空字符串以隐藏页面标题栏标识。
  * 大量自有类与包路径被混淆为无意义短串，如 `siAq`、`QBMyedEjW`、`com.earlysince27.p085d` 等。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地实测在野样本逆向与真机 UTG 取证档案，无外部网页报告链接。
* **真实下载样本**：
  * SHA-256：`5f3ccbc143370c214b2afcbbb3d54a0f9cdc8e9e09f266800700ea0532353957`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_5f3ccbc143370c21.apk`
