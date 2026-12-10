# [sample] Android 银行木马 Tordow 伪装系统安全更新冷启动秒藏图标与加密云端 DEX 加载实样分析（c86f3ea9）

* **攻击类型**：高危权限诱导 · 伪装 Android 系统更新冷启动自禁图标 + 高优先级广播拉取解密远端 DEX + 占位符无障碍描述与空壳反射代理操控
* **活跃时间与地区**：2016 年在野捕获（收录于 MalRadar 2014–2021 样本池，关联卡巴斯基 Securelist 披露的 Tordow 模块化银行木马） · 主要面向俄语及国际 Android 手机用户
* **涉事软件与样本**：
  * **恶意家族**：Tordow
  * **三套割裂伪装身份与包名**：包名 `com.example.raccoonapi2`（`targetSdkVersion=23`）；桌面显示名 `Android Security Update`；启动 Activity 标签 `Android Policy Monitor`；系统无障碍列表服务名 `com.API2.DummyAccessibility`（远端实际加载类 `com.raccoon.Accessibility`）
  * **签名证书**：`Common Name: Android Debug, Organization: Android, Country: US`
  * **C2 服务器与载荷路径**：`http://5.45.70.34/cryptocomponent.1` 及 `/cryptocomponent.1.md5`（解密落地文件 `DEX_API.apk`）
  * **高危权限与组件**：AndroidManifest 确定性核验声明 23 项权限（初始特征台账记录 24 项），命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`
  * **本地实样 SHA-256 与路径**：`c86f3ea9002ca83fdf1c8f2c9118c317999ab204d83bbaefc0d959850d49ba50`（未加壳单 DEX 共 `655,188` 字节 / 29 个类，APK 体积 `265,768` 字节；本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Tordow_c86f3ea9002ca83f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：三套割裂身份伪装与冷启动瞬间藏匿图标

* **行为序列与强迫交互**：
  1. 攻击者将应用包名伪装为测试性质的 `com.example.raccoonapi2`，对外桌面名称冒充 `"Android Security Update"`，启动 Activity（`com.API2.MainActivity`，设 `android:noHistory="true"`）标签则另称 `"Android Policy Monitor"`。
  2. 用户点击应用图标触发 `MainActivity.onCreate()` 后，应用不渲染任何引导 UI 或功能界面，而是立即调用 `PackageManager.setComponentEnabledSetting(this, COMPONENT_ENABLED_STATE_DISABLED(2), DONT_KILL_APP(1))` 禁用自身启动器组件，使桌面与应用抽屉图标彻底消失。
  3. 紧接着应用发送 `Intent(ACTION_MAIN, CATEGORY_HOME)` 将用户强制送回系统主屏，使用户无法再通过桌面图标找到或重新打开该应用。
* **真实诱骗原话 / 界面文案**：

> **【桌面图标与启动组件伪装名称（`AndroidManifest.xml`）】**
> * `"Android Security Update"`（「安卓安全更新」）
> * `"Android Policy Monitor"`（「安卓策略监控器」）

![阶段 1 实景（本机实拍）：`Tordow`（`c86f3ea9002c`）在应用抽屉中以「Android Security Update」（Android ...）图标呈现，冷启动禁用入口组件后无前置引导界面并停留在系统桌面与抽屉流转](../../../../assets/samples/android/c86f3ea9002c_utg_storyboard.png)

#### 阶段 2：高优先级广播保活与循环解密拉取云端 DEX 载荷

* **行为序列与强迫交互**：
  1. `MainActivity.onCreate()` 在隐藏图标的同时调用 `startService()` 启动后台服务 `com.API2.My2Service`；同时包内 `MyReceiver` 以最高优先级 `priority=1000` 注册 `BOOT_COMPLETED`、`CONNECTIVITY_CHANGE` 等 9 个系统广播，确保设备重启或网络状态变化时后台服务立即被拉起。
  2. `API2Service._onStartCommand()` 启动后台线程执行 `com.API2.Loader.run()`，向硬编码 C2 地址 `http://5.45.70.34` 循环请求 `/cryptocomponent.1` 与 `/cryptocomponent.1.md5`；若文件 MD5 校验不匹配则进入 `do-while` 死循环无限重下。
  3. 下载校验通过后，`API2Service$ST.run`、`API2Receiver$RT.run` 及 `DummyAccessibility.onServiceConnected` 等入口调用 `com.API2.Reflector.loadClass()`，经 `CryptoUtil.decrypt()` 将载荷解密为 `DEX_API.apk`，使用 `dalvik.system.DexClassLoader` 动态加载核心恶意类 `com.raccoon.Accessibility` 后立即删除磁盘上的明文 `DEX_API.apk`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地一阶段 `classes.dex` 不含任何引导弹窗或设置页跳转代码，完整交互逻辑位于远端解密 DEX 中）。

#### 阶段 3：无障碍空壳占位描述与预置掩护页渲染准备

* **行为序列与强迫交互**：
  1. 一旦远端载荷 `com.raccoon.Accessibility` 在运行时动态触发 `ACTION_ACCESSIBILITY_SETTINGS` 或叠加诱导遮罩，用户在系统设置→无障碍服务列表中看到的条目名称仅为 Manifest 类名 `com.API2.DummyAccessibility`（与桌面名 `"Android Security Update"` 完全不对应）。
  2. 更加隐蔽的是，该服务在 `res/xml/accessibilityservice.xml` 引用的 `android:description`（`@string/description_that_shows_on_the_accessibility_page`）仅填入无意义的英文占位词 `"description"`，在系统无障碍详情页几乎呈空白说明，刻意弱化用户对高危权限的警惕。
  3. 包内同时预置了未在本地 DEX 引用、专为远端反射模块 `inflate` 渲染的 UI 布局：其中 `res/layout/agreement.xml` 顶部标题硬编码为 `"Android Security Update"`，正文填充整段 GNU GPL 开源协议文本充当合规掩护，底部仅设单一 `"Accept"` 按钮（无拒绝按钮），诱导或强迫点击确认。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表占位描述（`res/values/strings.xml`）】**
> * `"description"`（「描述」——无实际功能说明的占位符）
>
> **【预置法律免责掩护页原话（`res/layout/agreement.xml`）】**
> * 标题：`"Android Security Update"`（「安卓安全更新」）
> * 正文节选：`"The GNU General Public License is a free, copyleft license for software and other kinds of works."`（「GNU 通用公共许可证是一种自由的、保留版权的软件及其他作品许可证。」——硬编码整段 GPL 全文）
> * 唯一按钮：`"Accept"`（「接受」）

![阶段 3 实景（同序列系统机制参照）：系统无障碍列表页顶部并发叠加跨窗通知引导卡及后台运行授权对话框流转参照](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：空壳无障碍事件反射转发与俄语全屏通话浮层窃密

* **行为序列与强迫交互**：
  1. 当无障碍服务被启用后，`com.API2.DummyAccessibility` 作为空壳代理，在 `onServiceConnected()`、`onInterrupt()` 与 `onAccessibilityEvent()` 中将系统传回的所有窗口变化、点击及界面节点事件无过滤地通过反射转发给远端类 `com.raccoon.Accessibility`，由云端下发模块接管界面操控与点击劫持。
  2. 结合 `SYSTEM_ALERT_WINDOW` 权限及包内预置的俄语全屏白色浮层模板 `res/layout/info.xml`（用于通话界面覆盖），以及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`CAMERA` 等权限，恶意载荷可进一步实施来电拦截、短信窃取、银行凭据覆盖与后台远控。
* **真实诱骗原话 / 界面文案**：

> **【本地预置俄语通话覆盖浮层与静态资源模板（`res/layout/info.xml` / `assets/page2.xml`）】**
> * `"Номер телефона звонящего"`（「来电者电话号码」）
> * `"Закрыть"`（「关闭」）
> * `"Это страница 2!"`（「这是第 2 页！」）
> * `"Привет мир!"`（「你好，世界！」）

---

### 真实样本静态逆向与代码对抗特征

* **本地一阶段空壳反射架构（29 类明文可读）**：
  * 本地 `classes.dex`（`655,188` 字节，无商用加壳）完全不含 `ACTION_ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 调用字符串，所有诱导与点击执行代码均通过云端加密载荷下发：
    * `com.API2.MainActivity.onCreate`：执行 `setComponentEnabledSetting(..., 2, 1)` 隐藏桌面图标、跳转 `CATEGORY_HOME` 并启动 `My2Service`。
    * `com.API2.API2Service._onStartCommand` & `com.API2.Loader.run`：从 `com.API2.Config#server`（`http://5.45.70.34`）下载 `/cryptocomponent.1` 并轮询校验 `.md5`。
    * `com.API2.Reflector.loadClass` & `com.API2.CryptoUtil.decrypt`：解密生成 `DEX_API.apk`，以 `DexClassLoader` 加载 `com.raccoon.Accessibility` 后立即删除明文文件。
    * `com.API2.DummyAccessibility`：将 `onServiceConnected`、`onAccessibilityEvent`、`onInterrupt` 全数反射代理至 `com.raccoon.Accessibility`；静态清单中 `canRetrieveWindowContent`、`canPerformGestures`、`isAccessibilityTool` 均置为 `False` 且未限定 `packageNames`，由远端载荷主导后续交互。
    * `DummyActivity`（`onCreate`/`onResume` 纯反射转发）与空反编译类 `ActivityTwo` 配合预置布局（`agreement.xml`、`info.xml`、`page2.xml` + `style.css`），专供远端模块动态渲染。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky Securelist: The banker that can steal anything (Tordow)](https://securelist.com/the-banker-that-can-steal-anything/76101/)
* **真实下载样本**：
  * [MalwareBazaar: c86f3ea9002ca83f](https://bazaar.abuse.ch/sample/c86f3ea9002ca83fdf1c8f2c9118c317999ab204d83bbaefc0d959850d49ba50/) | SHA-256: `c86f3ea9002ca83fdf1c8f2c9118c317999ab204d83bbaefc0d959850d49ba50` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Tordow_c86f3ea9002ca83f.apk`
