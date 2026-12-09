# [事件] Android官方android与exported风险规范（2026-11更新）系统界定组件意外导出导致的零权限跨应用调用与界面劫持面

* **攻击类型**：高危权限诱导 / 清单组件导出配置缺失或错误暴露（`android:exported`）导致的跨应用未授权组件拉起、功能篡改、拒绝服务、敏感数据泄露与上下文代码执行（OWASP 分类：`MASVS-PLATFORM: Platform Interaction`）
* **活跃时间与地区**：2026 年 11 月（规范更新） · 全球（Android 生态跨组件交互通用风险；在 API 级别 16（Android 4.1.1）及更低版本中 `<provider>` 元素默认 `android:exported` 为 `true`，不同组件类型及 Android 版本的默认值逻辑亦存在历史差异；官方规范未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：Android 清单组件属性 `android:exported`（涉及 Activity、Service、BroadcastReceiver、ContentProvider `<provider>`）；原文为官方平台安全风险规范，未指向单一特定恶意家族、包名、签名证书、域名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标应用未显式声明或误配组件导出属性

* **行为序列与强迫交互**：
  1. 目标应用的开发者在清单文件（`AndroidManifest.xml`）中配置内部组件（Activity、Service、BroadcastReceiver、ContentProvider 等）时，误将 `android:exported` 设为 `true`，或因未显式设置该属性而依赖系统默认值。
  2. 由于 `android:exported` 的默认取值随组件类型与 Android 系统版本变化而不同（例如在 API 级别 16 / Android 4.1.1 及更低版本中 `<provider>` 元素默认为 `true`），未显式声明该属性会在不同设备上导致非预期的默认导出行为，进而意外暴露内部应用组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：同机恶意应用探测并定位暴露的内部组件

* **行为序列与强迫交互**：
  1. 同设备上的其他恶意应用无需同应用身份、同 UID 或系统特权，即可枚举或识别出目标应用中处于导出状态（`android:exported="true"`）的组件。
  2. 当属性值为 `true` 时，设备上的任意应用均可直接访问该组件（区别于 `false` 仅允许同应用组件、同 UID 应用或特权系统组件启动）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：按精确类名直接跨应用拉起内部受限组件

* **行为序列与强迫交互**：
  1. 恶意应用无需经过目标应用的正常前置入口，直接通过精确类名（exact class name）访问并启动目标应用暴露出的 Activity、Service 或其他内部组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：篡改内部功能、窃取数据、发起 DoS 或在宿主上下文执行代码

* **行为序列与强迫交互**：
  1. 根据暴露组件的功能与处理逻辑，恶意应用可引发多种高危后果：发起拒绝服务攻击（Denial of Service）。
  2. 恶意应用不当访问内部组件，修改受害应用的内部功能逻辑。
  3. 触发敏感数据泄露（Leaking of sensitive data），或在易受攻击应用的权限上下文中实现任意代码执行（Code execution in the context of the vulnerable application）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **组件可见性边界与历史默认值陷阱**：
  * `android:exported="true"`：设备上的**任意应用**均可通过精确类名访问并启动该组件。
  * `android:exported="false"`：仅同一应用的组件、共享相同 User ID（UID）的应用，或特权系统组件可以启动该组件。
  * 在 API 级别 16（Android 4.1.1）及以下版本中，`<provider>` 默认 `android:exported="true"`；依赖隐式默认值会在不同系统版本或设备之间引发组件意外暴露。
* **官方规范披露的强制安全配置要求**：
  * 对所有组件（Activity、Service、BroadcastReceiver、ContentProvider）**始终显式设置 `android:exported` 属性**，消除不同 Android 版本与组件类型下的默认值歧义，明确声明组件对外可见性意图。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [android:exported | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/android-exported)
