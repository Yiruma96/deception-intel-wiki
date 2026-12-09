# [事件] Android官方粘性广播（Sticky Broadcasts）风险规范披露仅凭自动授予权限即可跨包窃听、篡改与阻断系统与应用状态广播

* **攻击类型**：高危权限诱导与跨应用 IPC 劫持 · 粘性广播（Sticky Broadcasts）跨包窃听、无感权限伪造注入、粘性缓存数据覆写及高优先级有序广播截断
* **活跃时间与地区**：Android 5.0（API level 21）正式弃用 sticky broadcasts API，相关兼容性历史风险持续受规范追踪（文档归档时间节点：2024-09） · 全球 · 规范归类于 OWASP `MASVS-PLATFORM: Platform Interaction`
* **涉事软件与样本**：使用粘性广播的 Android 应用/系统组件及第三方低权限恶意应用（无特定单一样本哈希）；涉及权限 `android.permission.BROADCAST_STICKY`（安装期自动授予），核心 API 包括 `sendStickyBroadcast`、`sendStickyOrderedBroadcast()`、`registerReceiver()`、`setPackage()`、`setResultData()` 与 `abortBroadcast()`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：静默获取自动授予权限并安装驻留

* **行为序列与强迫交互**：
  1. 攻击者将恶意应用伪装为普通工具并诱导用户在终端安装；恶意应用仅需在清单中声明 `android.permission.BROADCAST_STICKY` 权限。
  2. 由于 `android.permission.BROADCAST_STICKY` 属于安装时自动授予（granted automatically when the app is installed）的权限，整个安装与运行过程无需触发任何危险权限运行时弹窗或用户显式审批，恶意应用即刻获得向系统粘性缓存发送及读取粘性广播的基础能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：绕过包名过滤窃听粘性缓存敏感数据

* **行为序列与强迫交互**：
  1. 目标合法应用或系统组件发出粘性广播后，即使发送方原本在 `Intent` 上调用了 `setPackage("com.example.myapp")` 试图将接收范围限定在指定包名内，发送完成后的 `Intent` 对象仍会继续保留在系统粘性缓存（sticky cache）中。
  2. 恶意应用调用 `registerReceiver()` 注册匹配相同 `IntentFilter` 的广播接收器。由于系统从粘性缓存重放广播时**不会应用 `Intent` 的包名过滤器（package name filter isn't applied）**，且无法将粘性广播限定为仅特定权限的接收方可见，粘性缓存中所有匹配过滤器的敏感 `Intent` 会无视包名限制被重放给恶意应用的接收器，造成跨包敏感信息泄露。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造发送、覆写缓存与有序广播截断篡改

* **行为序列与强迫交互**：
  1. **伪造广播发送与权限校验失效**：恶意应用凭借自动授予的 `BROADCAST_STICKY` 权限，可向任意接收器发送伪造的粘性 `Intent`。尽管接收器通常可配置发送方权限限制，但若接收器需要接收来自系统粘性缓存的重放广播，则不能要求发送方权限——因为粘性缓存重放的广播不携带任何应用身份上下文，也不附带任何权限。
  2. **覆写粘性缓存载荷**：当一个新发送的粘性 `Intent` 与缓存中已有 `Intent` 具有相同的 `action`、`data`、`type`、`identifier`、`class` 和 `categories` 时，新 `Intent` 会直接替换缓存中的旧实例。攻击者借此发送同特征 `Intent` 轻松覆写合法应用留在粘性缓存中的 `Extra` 数据，使后续注册的合法接收器收到被投毒的数据。
  3. **高优先级拦截与阻断有序粘性广播**：对于通过 `sendStickyOrderedBroadcast()` 发出的有序粘性广播（按接收器优先级逐一投递），恶意应用通过注册高优先级接收器抢先消费该广播，随后调用 `setResultData()` 篡改传递给下一跳接收器的结果数据，或直接调用中止方法（`abortBroadcast`）丢弃广播，彻底阻止后续合法接收器收到该事件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：状态欺骗、未授权行为触发与拒绝服务

* **行为序列与强迫交互**：
  1. 受害应用的后续组件或状态依赖模块接收到恶意应用伪造、覆写或篡改后的粘性广播及结果数据，导致敏感数据暴露、数据被篡改或在受害应用内部以未授权方式触发非预期业务行为。
  2. 当恶意高优先级接收器持续丢弃关键有序粘性广播时，合法应用无法获取应有的事件通知，引发应用功能失效或拒绝服务（Denial of Service）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers《Sticky Broadcasts》安全风险规范剖析了包名过滤在粘性缓存重放场景下的失效代码模式：

1. **无效的包名限定模式**：
   * 在普通非粘性广播中，调用 `setPackage()` 可将接收方限制为特定包名；但在粘性缓存重放场景下，通过 `registerReceiver()` 注册的任意第三方包均可收到匹配滤波器的缓存广播，且粘性广播本身自 Android 5.0（API level 21）起已被官方弃用：
```kotlin
val intent = Intent("com.example.NOTIFY").apply {
    setPackage("com.example.myapp")
}
applicationContext.sendBroadcast(intent)
```
```java
Intent intent = new Intent("com.example.NOTIFY");
intent.setPackage("com.example.myapp");
getApplicationContext().sendBroadcast(intent);
```
2. **有序粘性广播的四大攻击原语**：
   * 权限边界缺失：`android.permission.BROADCAST_STICKY` 安装即自动授予，且粘性缓存重放不保留发送方身份与权限上下文。
   * 缓存替换条件：`action`、`data`、`type`、`identifier`、`class` 与 `categories` 完全一致即触发缓存中前序 `Intent` 的 `Extra` 数据被覆盖。
   * 有序链路劫持：`sendStickyOrderedBroadcast()` 暴露给高优先级 `BroadcastReceiver`，允许通过 `setResultData()` 修改下游结果或终止广播传播。
   * 替代缓解架构：应完全弃用粘性广播，改为使用非粘性广播（配合权限或 `setPackage()`）结合本地数据库查询当前状态，或对应用内组件通信使用实现观察者模式的 `LiveData`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sticky Broadcasts | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/sticky-broadcast)
