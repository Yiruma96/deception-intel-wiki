# [sample] SpyNote_SystemInfoTranslucent_1495da4f（2026 年假系统包名与全透明无界面直跳样本）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（假系统风格服务名 `systeminformation.android.app` + 全透明无界面 `onResume` 循环重跳 + 自藏图标）
* **活跃时间与地区**：2026 年（出自 `MalwareBazaar_2022_2026` 样本池；桌面采用俄语名称 `олях`，公开报告未披露具体受害地区及感染规模定量指标）
* **涉事软件与样本**：
  * **恶意家族**：SpyNote（SpyNote / SpyMax 系列）
  * **伪装身份 / 包名 / 服务名**：混淆包名为 `cmf0.c3b5bm90zq.patch`，桌面显示名为俄语 `олях`，系统无障碍列表服务名刻意伪装为系统包名样式 `systeminformation.android.app`（`@string/s`，未设置 `android:description`）
  * **高危权限与组件**：`AndroidManifest.xml` 声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 等
  * **SHA-256**：`1495da4ff455fceb8fc73f38b75d65be3435c649b2aaf014124e9c58da930c37`
  * **本地样本归档**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_1495da4ff455fceb.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非对称命名伪装与全透明无界面启动

* **行为序列与强迫交互**：
  1. 样本桌面应用名为俄语 `олях`，而无障碍服务标签却单独设置为看似 Android 系统组件的 `systeminformation.android.app`，形成桌面身份与权限列表中服务身份的错位。
  2. 入口 Activity 配置 `Theme.Translucent.NoTitleBar` 全透明主题且不加载任何布局视图，运行期不向用户或屏幕识别展示任何可读诱导文本。
* **真实诱骗原话 / 界面文案**：

> **【桌面与系统无障碍列表伪装名称】**
> * `олях`（桌面应用显示名）
> * `systeminformation.android.app`（系统无障碍列表服务名，伪装成系统信息组件，无描述文案）

#### 阶段 2：运行时集中索权与静默直跳无障碍设置

* **行为序列与强迫交互**：
  1. 启动后首先拉起系统权限审阅页（`ReviewPermissionsAct`），以 `олях` 名义批量索取相机、文件与媒体、通话记录、联系人、麦克风、短信、电话和位置权限，诱导点击 `Continue`。
  2. 样本随后读取硬编码开关位 `gp="11111"`，在冷启动及每次 `onResume` 时直接静默跳转至系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：

> **【样本伪装名触发的系统权限审阅页与兼容警告弹窗文案】**
> * `"Choose what to allow олях to access"`（请选择允许 олях 访问的权限）
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新，或联系开发者。）

![阶段 2 实景（本机实拍）：真机运行复现中样本以俄语名 олях 触发系统权限审阅页，集中索取 8 类高敏权限](../../../../assets/samples/android/1495da4ff455_raw_frame.png)

#### 阶段 3：零说明诱导授权与拒权循环重拉

* **行为序列与强迫交互**：
  1. 系统 `Accessibility` 设置页中未出现任何功能用途描述，用户面对空白说明及旧版兼容弹窗提示（同时通知栏驻留恶意包通知）。
  2. 当用户执行返回拒权（`Back_refuse`）退出后，样本于 2.0 秒内再次强制重开系统无障碍设置页（真机复现结论：`RELAUNCHED_A11Y_SETTINGS`），持续施压诱导开启。
* **真实诱骗原话 / 界面文案**：原文未披露额外的样本自制诱导文案，全部诱骗均通过透明 Activity 强跳与系统设置页重拉完成。

![阶段 3 实景（本机实拍）：5 帧真机运行序列图，记录 олях 权限审阅页、跳转无障碍设置页与旧版警告弹窗，以及拒权返回后再次自动重拉无障碍设置页的过程](../../../../assets/samples/android/1495da4ff455_utg_storyboard.png)

#### 阶段 4：获权自藏图标与远控驻留

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务授权，样本立即禁用自身桌面启动器图标以隐藏存在痕迹，并维持后台持久远控与敏感信息回传能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 基础特征**：标准未加壳 APK（本地体积 `862,380` 字节），内含 1 个未加壳 DEX（`586,436` 字节），无商用加壳特征。
* **零 UI 透明跳转与命名错位特征**：
  * **服务名伪系统包名**：无障碍服务 `android:label` 指向 `@string/s`（值为 `"systeminformation.android.app"`），刻意区别于桌面应用名 `олях`，且不配置 `android:description`。
  * **无布局透明入口**：应用主题设为 `Theme.Translucent.NoTitleBar`，启动 Activity 无视图加载代码，依赖 `gp="11111"` 硬编码开关在冷启动和 `onResume` 静默重拉系统设置，避免在应用内暴露诱导卡片文本。
* **明文命中核心 API 与权限**：`AndroidManifest.xml` 与 DEX 明文包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`AccessibilityService`、`AccessibilityNodeInfo`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报告（本篇基于本地实样逆向与真机运行取证整理，源自 `MalwareBazaar_2022_2026` 样本池，归属母事件 `[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马`）
* **真实下载样本**：
  * 样本 SHA-256：`1495da4ff455fceb8fc73f38b75d65be3435c649b2aaf014124e9c58da930c37`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_1495da4ff455fceb.apk`
