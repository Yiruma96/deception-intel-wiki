# [事件] Android官方PendingIntent可变意图劫持与重放风险手册（2026-11更新）：FLAG_IMMUTABLE强制不可变阻断恶意fillIn提权调用

* **攻击类型**：跨应用令牌劫持与组件提权（可变 `PendingIntent` 篡改与缺失 `FLAG_ONE_SHOT` 重放攻击，归属 OWASP `MASVS-PLATFORM`）
* **活跃时间与地区**：2026-11（原档案追踪更新于 2026-11-06） · 全球 · 官方安全风险手册（涉及 Android 6 / API Level 23 及以上可变性声明与 Android 11 / API Level 30 及以上可变字段约束），未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉事系统类与标志位包括 `android.app.PendingIntent`、`PendingIntent.getActivity(...)`、`Intent.fillIn()`、`PendingIntent.FLAG_IMMUTABLE`、`PendingIntent.FLAG_ONE_SHOT`、`setClassName(packageName, className)`、`setComponent` 与 `setClass`；未披露具体恶意样本包名、钓鱼域名、C2 或 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高权应用签发未受约束的 PendingIntent 令牌

* **行为序列与强迫交互**：
  1. 宿主应用 A 创建一个由系统维护的令牌引用 `PendingIntent`，并将其传递给应用 B（或经由系统通知、跨应用交互通道暴露），以允许应用 B 无论应用 A 是否仍处于存活状态，均可代表应用 A 执行预定义操作。
  2. 若应用 A 创建的 `PendingIntent` 未设置 `PendingIntent.FLAG_IMMUTABLE`（保持可变状态）且内部 `Intent` 未完整设置 `action`、`component` 与 `package`，或者本应仅执行一次的令牌未设置 `PendingIntent.FLAG_ONE_SHOT`，即在端侧暴露提权与重放攻击面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：第三方恶意应用截获令牌引用

* **行为序列与强迫交互**：
  1. 第三方恶意应用（文档以接收方“application B / malicious app”描述；在实际端侧场景中，包括通过引导用户开启通知读取权或接收跨应用广播等方式）获取应用 A 传递的 `PendingIntent` 令牌引用。
  2. 由于 `PendingIntent` 由系统代为维护授权身份，接收方持有该令牌后即可直接借用应用 A 的权限上下文发起后续调用，无需重新向用户请求新增运行时权限审批弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：调用 fillIn() 补填未限定字段或实施令牌重放

* **行为序列与强迫交互**：
  1. 针对可变 `PendingIntent`，恶意应用按照 `fillIn()` 文档规则修改或填充内部 `Intent` 的未填充字段，将其指向目标应用原本未导出的组件（non-exported components）。
  2. 针对未设置 `FLAG_ONE_SHOT` 的 `PendingIntent`，恶意应用捕获该令牌后可反复触发同一 `PendingIntent`，重复执行原本仅应触发一次的操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：以宿主身份越权访问未导出组件与重复敏感操作

* **行为序列与强迫交互**：
  1. 系统依据原发应用 A 的身份代表其执行被篡改或重放的意图，使恶意应用得以绕过组件导出限制访问应用 A 的未导出私有功能，或多次触发一次性敏感操作。
  2. 具体破坏后果取决于目标未导出组件及意图接收端的实际实现；官方手册明确要求显式设置 `action`、`component` 与 `package`，在目标 API Level 23+ 上默认配置 `FLAG_IMMUTABLE`（并在 API Level 30+ 中显式限定可变字段），对一次性操作叠加 `FLAG_ONE_SHOT`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **显式组件限定与不可变标志配置（摘自 Android 官方《Pending intents》手册）**：
  * Kotlin 推荐实现（设置 `intentAction`、`setClassName(packageName, className)` 及 `PendingIntent.FLAG_IMMUTABLE`）：

```kotlin
val intent = Intent(intentAction)
// Or other component setting APIs e.g. setComponent, setClass
intent.setClassName(packageName, className)
val pendingIntent = PendingIntent.getActivity(
    context,
    /* requestCode = */ 0,
    intent,
    /* flags = */ PendingIntent.FLAG_IMMUTABLE
)
```

  * Java 对照示例（未设 `FLAG_IMMUTABLE` 的基础组件限定写法与使用 `PendingIntent.FLAG_IMMUTABLE` 的加固写法）：

```java
Intent intent = new Intent(intentAction);
// Or other component setting APIs e.g. setComponent, setClass
intent.setClassName(packageName, className);
PendingIntent pendingIntent = PendingIntent.getActivity(
    getContext(),
    /* requestCode= */ 0,
    intent,
    /* flags= */ 0
);
```

```java
PendingIntent pendingIntent = PendingIntent.getActivity(
    getContext(),
    /* requestCode= */ 0,
    new Intent(intentAction),
    PendingIntent.FLAG_IMMUTABLE
);
```

* **叠加 `FLAG_ONE_SHOT` 防重放攻击配置**：
  * Kotlin 与 Java 均通过位或组合 `FLAG_IMMUTABLE` 与 `FLAG_ONE_SHOT` 阻断令牌二次触发：

```kotlin
val pendingIntent = PendingIntent.getActivity(
    context,
    /* requestCode = */ 0,
    Intent(intentAction),
    PendingIntent.FLAG_IMMUTABLE or PendingIntent.FLAG_ONE_SHOT
)
```

```java
PendingIntent pendingIntent = PendingIntent.getActivity(
    getContext(),
    /* requestCode= */ 0,
    new Intent(intentAction),
    PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_ONE_SHOT
);
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Pending intents | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/pending-intent)
