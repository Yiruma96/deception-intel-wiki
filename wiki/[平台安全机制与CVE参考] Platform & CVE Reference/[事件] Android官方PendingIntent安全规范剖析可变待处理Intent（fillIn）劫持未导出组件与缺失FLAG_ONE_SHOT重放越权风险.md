# [事件] Android官方PendingIntent安全规范剖析可变待处理Intent（fillIn）劫持未导出组件与缺失FLAG_ONE_SHOT重放越权风险

* **攻击类型**：跨应用令牌劫持与重放越权（可变待处理 Intent 篡改访问未导出组件及缺失 `FLAG_ONE_SHOT` 重复触发风险，归属 OWASP `MASVS-PLATFORM：平台互动`）
* **活跃时间与地区**：2023-12（档案首次追踪时间） · 全球 · 官方中文安全指南（适用于以 Android 6 / API 级别 23 及以上为目标平台的可变性指定要求，以及 Android 11 / API 级别 30 及以上的可变字段限定规则），未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉事系统类与标志位包括 `android.app.PendingIntent`、`PendingIntent.getActivity(...)`、`fillIn()`、`PendingIntent.FLAG_IMMUTABLE`、`PendingIntent.FLAG_ONE_SHOT`、`setClassName(packageName, className)`、`setComponent` 与 `setClass`；未披露具体恶意样本包名、钓鱼域名、C2 或 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用 A 构造并传递存在缺陷的 PendingIntent

* **行为序列与强迫交互**：
  1. 应用 A 创建 `PendingIntent`（对系统维护的令牌的引用）并将其传递至应用 B，允许应用 B 无论应用 A 是否仍在运行，均可代表应用 A 执行预定义操作。
  2. 当应用 A 未为 `PendingIntent` 指定 `PendingIntent.FLAG_IMMUTABLE` 不可变标记且未完整填充操作（action）、组件（component）和软件包（package），或未对单次执行操作设置 `FLAG_ONE_SHOT` 时，该令牌即存在被篡改或重放的风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意应用 B 截获系统令牌引用

* **行为序列与强迫交互**：
  1. 恶意应用 B 接收或捕获应用 A 发出的 `PendingIntent` 引用（在端侧交互场景中，可表现为诱导用户开启通知读取权限或通过跨应用组件接收该令牌）。
  2. 攻击者持有该系统令牌后，便获得了代表应用 A 发起组件调用的能力基础。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用 fillIn() 填充未限定字段或重复调用令牌

* **行为序列与强迫交互**：
  1. 若 `PendingIntent` 处于可变状态，应用 B 按照 `fillIn()` 文档所述逻辑更新用于指定操作的内部 `Intent`，修改其中的未填充字段以重新指定目标。
  2. 若 `PendingIntent` 创建时未设置 `FLAG_ONE_SHOT` 标志，恶意应用可在捕获后多次重复使用该 `PendingIntent` 发起触发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：绕过导出限制访问私有组件与重复执行敏感操作

* **行为序列与强迫交互**：
  1. 恶意应用借由应用 A 的身份上下文访问目标应用中原本不支持导出的私有组件，或重复执行本应只能执行一次的操作，具体危害取决于目标未导出组件及 intent 接收端的实际实现。
  2. 官方中文规范要求在创建时显式设定操作、组件与软件包，面向 Android 6（API 级别 23）及以上指定 `FLAG_IMMUTABLE`（Android 11 / API 级别 30 及以上必须明确指定可变字段），并为一次性操作附加 `FLAG_ONE_SHOT`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **操作/组件限定与 `FLAG_IMMUTABLE` 配置（摘自 Android 官方《待处理 intent》中文指南）**：
  * Kotlin 加固写法（设定 `intentAction`、`setClassName(packageName, className)` 及 `PendingIntent.FLAG_IMMUTABLE`）：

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

  * Java 写法对比（基础组件设定与显式设置 `PendingIntent.FLAG_IMMUTABLE`）：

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

* **防重放组合标记配置（`FLAG_IMMUTABLE` + `FLAG_ONE_SHOT`）**：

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
  * [PendingIntent Security Risks - Android Developers](https://developer.android.com/privacy-and-security/risks/pending-intent?hl=zh-cn)
