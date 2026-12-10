# [sample] Ermac 银行木马冷启动自隐藏桌面入口并借全屏 Base64 WebView 与 JS 桥诱骗无障碍权限案（SelfHideJSBridge / fe1be052）

* **攻击类型**：高危权限诱导 · 冷启动自隐藏入口 + 系统级全屏 Base64 WebView JS 桥无障碍诱骗
* **活跃时间与地区**：2024 年（MalwareBazaar 捕获，属 ERMAC 安卓银行木马集群样本；单包档案未单独披露受害地区与感染量）
* **涉事软件与样本**：桌面显示名 `HookAPP`，宣称伪装品牌 `Chrome Update Service`（假 Chrome 更新服务），另内建 10 个静态 `enabled=false` 的 `activity-alias` 备用伪装身份（Facebook、Google Play、Gmail、WhatsApp、YouTube、Instagram、TikTok、Telegram、Contacts、Chrome）；包名 `com.dewoleyulucobazu.mowesi`；无障碍服务名 `HookAPPService`；恶意家族 `Ermac`；Manifest 声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS` 等，DEX 明文命中 `MediaProjection`）；SHA-256 `fe1be052250f53b52017499744451c614e4771a392efa37afeb1b4774d861df0`；样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_fe1be052250f53b5.apk`（原归档本地实体路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ermac__fe1be05225.apk`，`1,497,143` 字节）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动瞬间自藏桌面图标并透明退出

* **行为序列与强迫交互**：
  1. 受害者启动 `HookAPP` 后，其主入口 Activity 采用 `Theme.Translucent.NoTitleBar` 透明主题，页面布局仅放置一个内容为单个空格的 `TextView`，界面近乎完全隐形。
  2. 冷启动零步阶段，样本立即调用 `setComponentEnabledSetting` 禁用自身桌面 Launcher 入口并执行 `finish()` 退出，使受害者在尚未授权任何权限前便无法在桌面找到原应用图标进行卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主入口界面仅含单个空格字符的透明占位控件）。

#### 阶段 2：系统级全屏 Base64 WebView 悬浮窗假冒 Chrome 更新与 JS 桥引导

* **行为序列与强迫交互**：
  1. 入口自隐藏后，样本立即拉起系统级全屏 WebView 悬浮窗覆盖桌面，加载运行期由 Base64 解密还原的本地 HTML 页面，冒充 `"Chrome Update Service"` 要求开启相关服务。
  2. 网页内通过 JS 桥接交互引导用户跳转至无障碍设置开启服务，同时顶部通知栏持续显示 `"HookAPP"` / `"Enable Chrome Update Service"` 通知横幅。
* **真实诱骗原话 / 界面文案**：

> **【全屏 WebView 伪装品牌与常驻通知横幅】**
> * `"Chrome Update Service"`（直译：Chrome 更新服务）
> * `"Enable Chrome Update Service"`（直译：启用 Chrome 更新服务）

#### 阶段 3：跳转无障碍详情页、伪造工具标记与拒权返回滞留

* **行为序列与强迫交互**：
  1. 引导流程跳转至系统无障碍列表页，在 `DOWNLOADED APPS` 栏展示 `HookAPPService (Off)`，进入详情页后呈现 `Use HookAPPService` 开关与 `HookAPPService shortcut`（`Hold volume keys`）快捷选项。
  2. 无障碍服务描述文案诱导用户若权限已开启则先关闭再重新开启；同时该服务在配置中伪造 `isAccessibilityTool=true` 冒充辅助工具。
  3. 真机 UTG 实测用户拒绝授权返回桌面后（`+2.0s` 与 `+10.5s` 采样），桌面启动器上仍持续驻留 `HookAPP` / `"Enable Chrome Update Service"` 通知横幅。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页说明文案】**
> * `"If accessibility permission has been on, please turn off then turn on."`（直译：如果无障碍权限已开启，请先关闭然后再开启。）

![阶段 3 实景（本机实拍）：系统无障碍列表页出现 HookAPPService (Off)，顶部叠加 HookAPP 通知横幅“Enable Chrome Update Service”](../../../../assets/samples/android/fe1be052250f_raw_frame.png)

![阶段 3 实景（本机实拍）：7 步真机 UTG 完整流转图，展示无障碍列表、HookAPPService 详情页“turn off then turn on”诱导文案及拒绝授权返回桌面后通知横幅持续驻留](../../../../assets/samples/android/fe1be052250f_utg_storyboard.png)

#### 阶段 4：隐蔽潜伏与高敏能力接管

* **行为序列与强迫交互**：
  1. 结合冷启动自隐藏桌面入口与多品牌 `activity-alias` 伪装机制，样本在获权后可借助无障碍服务、`BIND_DEVICE_ADMIN` 设备管理权及 `MediaProjection` 等能力持续潜伏并实施屏幕内容捕获与跨应用交互劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础结构**：标准未加壳 APK，含 1 个明文 DEX（`1,992,004` 字节，`packer_hits` 为空），Manifest 声明 35 项权限。
* **自隐藏与空白透明界面**：入口 Activity 使用 `Theme.Translucent.NoTitleBar` + 仅含单个空格的 `TextView`，启动即调用 `setComponentEnabledSetting` 禁用自身 Launcher 组件并 `finish()`，实现授权前图标自隐藏。
* **多别名伪装与白名单伪造**：Manifest 注册 10 个静态 `enabled=false`、携带官方品牌图标的 `activity-alias`（Facebook、Google Play、Gmail、WhatsApp、YouTube、Instagram、TikTok、Telegram、Contacts、Chrome），支持运行期按需启用切换身份；无障碍服务 `HookAPPService` 显式伪造 `android:isAccessibilityTool="true"`。
* **敏感 API 与组件命中**：Manifest 与 DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS` 及 Base64 解密 WebView JS 桥接。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页链接（本篇为本地静态取证与真机 UTG 实测单包档案，关联母事件 `wiki/[高危权限诱导] Permission Inducement/[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案.md`）
* **真实下载样本**：
  * 样本 SHA-256：`fe1be052250f53b52017499744451c614e4771a392efa37afeb1b4774d861df0`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_fe1be052250f53b5.apk`
  * 原归档本地实体与真机 UTG 目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ermac__fe1be05225.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__fe1be05225`
