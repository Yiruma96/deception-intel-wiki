# [事件] Android StrandHogg任务亲和性劫持（taskAffinity与allowTaskReparenting）零权限偷换目标银行登录页案

* **攻击类型**：Android 多任务栈与任务亲和性劫持（StrandHogg Attack / Task Affinity Vulnerability，OWASP `MASVS-PLATFORM: Platform Interaction`） · 通过操纵 `taskAffinity` 与 `allowTaskReparenting` 配合 Intent 劫持实施零权限界面顶替与凭据钓鱼
* **活跃时间与地区**：最早于 USENIX Security '15 学术论文披露，后由 Promon 安全团队扩展揭示（StrandHogg）；Android 系统分别于 2019 年 3 月（初始版本补丁）及 2020 年 9 月（更全面的 StrandHogg 2.0 变体补丁）发布修复，Android 11（SDK 30 及以上）内置完整系统级防护 · 全球 Android 平台 · 原文未披露具体发案数或涉案金额
* **涉事软件与样本**：攻击载体为在清单中配置恶意 `taskAffinity` 与 `allowTaskReparenting` 的第三方 Android 应用（模型示例记为 `App B`），目标为合法高价值应用（模型示例记为 `App A`，如银行或需用户输入凭据的应用）；攻击本身无需申请高危权限，涉及的关键配置属性为 `taskAffinity`、`allowTaskReparenting` 及系统防护基准 `android:minSdkVersion="30"`；原文未披露具体涉案包名、开发者、C2 或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意应用声明伪装任务亲和性与任务重归属属性

* **行为序列与强迫交互**：
  1. 恶意应用（`App B`）在安装前即在其组件配置中将某一恶意 Activity 的 `taskAffinity` 属性设置为目标合法应用（`App A`）的 `packageName`。
  2. 同时，`App B` 将 `allowTaskReparenting` 设为 `true`，打破“Activity 一旦启动即在整个生命周期内固定绑定于原任务栈”的默认限制，使其具备被重新归属（re-parent）到目标应用新建“原生”任务栈的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：受害者正常启动目标应用触发任务栈重归属或返回栈劫持

* **行为序列与强迫交互**：
  1. 受害者无察觉安装恶意应用后，照常点击启动目标合法应用（`App A`）。
  2. 由于 Android 多任务处理中对传入任务栈 Activity 缺乏清晰校验，恶意应用结合 Intent 劫持与任务重归属设计缺陷，使系统在用户下次启动 `App A` 时同步拉起 `App B` 并将其 Activity 置顶显示在 `App A` 之上；或者在 `App A` 的某一 Activity 执行完成后，将返回栈重定向至 `App B` 的 Activity 栈（亦可将恶意 Activity 移入或移出受害者任务栈）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐蔽跨应用界面顶替诱导凭据输入与操作劫持

* **行为序列与强迫交互**：
  1. 从目标应用（`App A`）向恶意应用（`App B`）的界面切换对受害者完全隐藏，屏幕上无任何跨应用切换提示。
  2. 受害者误以为自己仍正在操作原本点击打开的合法应用，从而在恶意应用伪造的界面中输入账号凭据，或使其原本面向合法应用的交互操作遭到劫持。
  3. 官方建议将应用 `android:minSdkVersion="30"`（Android 11+）作为根本缓解条件：StrandHogg 1.0 虽可通过单应用配置部分缓解，但 StrandHogg 2.0 变体只能依赖 Android SDK 30 及以上版本包含的操作系统补丁彻底阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键 Manifest 清单配置与系统补丁边界（源自 Android Developers 官方安全指南）**：
  * **任务亲和性伪装**：恶意应用将自身 Activity 的 `android:taskAffinity` 设为目标应用的 `packageName`，借此与目标应用任务栈建立关联。
  * **强制跨任务重归属**：通过设置 `android:allowTaskReparenting="true"` 解除 Activity 与初始任务栈的生命周期绑定，允许恶意 Activity 被重归属至目标应用任务栈或篡改返回栈。
  * **平台修复版本基准**：
    ```xml
    android:minSdkVersion="30"
    ```
    （对应 2019 年 3 月与 2020 年 9 月两轮系统补丁合入后的 Android 11 及更高版本，用以抵御包括 StrandHogg 2.0 在内的任务栈重归属劫持。）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [StrandHogg Attack / Task Affinity Vulnerability - Android Developers](https://developer.android.com/privacy-and-security/risks/strandhogg)
