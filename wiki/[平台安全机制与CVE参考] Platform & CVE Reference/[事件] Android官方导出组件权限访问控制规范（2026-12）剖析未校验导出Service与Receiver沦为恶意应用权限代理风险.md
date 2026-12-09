# [事件] Android官方导出组件权限访问控制规范（2026-12）剖析未校验导出Service与Receiver沦为恶意应用权限代理风险

* **攻击类型**：高危权限诱导与跨应用权限代理（Permission Proxying） · 未受访问控制保护的导出组件（Exported Components）越权滥用（OWASP `MASVS-PLATFORM`：平台互动）
* **活跃时间与地区**：2026年12月（Android Developers 官方安全风险规范文档，采集于 2026-12-08；规范溯及 Android 12 / API 级别 31 起 `android:exported` 默认行为变更及 Android Studio IDE Lint 规则） · 全球 Android 应用生态 · 明确界定 Android 三级权限风险模型（`普通`、`危险`、`签名`）与导出组件沦为「权限代理」的 4 项充要条件
* **涉事软件与样本**：
  * **受影响 Android 组件类型**：四大应用组件（`Activity`、广播接收器 `Receiver`、内容提供程序 `ContentProvider`、`Service`）
  * **官方规范示例实体与权限标识**：示例包名 `com.example.myapp`、示例导出服务 `.MyExportService`（`MyExportBinder`）、示例组件 `.MyActivity`、危险级敏感权限 `android.permission.READ_CONTACTS`、自定义签名级权限 `my_custom_permission_name`（`android:protectionLevel="signature"`）
  * **关键平台与校验机制**：`AndroidManifest.xml` 属性 `android:exported` 与 `android:permission`、运行时调用方校验 API `enforceCallingPermission`、Android 12（API 级别 31）`android:exported` 默认设为 `false` 机制、Android Studio IDE Lint 检查（「导出的 PreferenceActivity 不应导出」「导出的接收器不需要权限」「导出的服务不需要权限」）
  * **样本与域名归档**：本信源为 Android Developers 官方架构与安全风险指导规范，未披露特定在野恶意软件家族、包名、域名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零敏感权限恶意应用安装落地

* **行为序列与强迫交互**：
  1. 恶意应用进入 Android 设备时，不在自身 `AndroidManifest.xml` 中申请需用户在运行时明确批准的「危险（Dangerous）」权限（如通讯录读取 `android.permission.READ_CONTACTS` 等），仅以无敏感权限或低风险「普通（Normal）」权限（安装时自动授予）形态驻留。
  2. 由于未主动索取高敏运行时权限，恶意应用在安装及启动阶段不会触发任何系统高危权限授权弹窗，从而规避用户的安全警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：枚举机内已获高危权限的合法应用导出组件

* **行为序列与强迫交互**：
  1. 恶意应用在本地检索并定位已由用户批准过危险权限（如已获 `READ_CONTACTS` 权限）的第三方合法应用。
  2. 筛选出同时满足以下四项漏洞条件的导出组件（`Activity`、`Receiver`、`ContentProvider` 或 `Service`）：
     * 该组件未在 `AndroidManifest.xml` 中关联任何 `android:permission`；
     * 该组件执行需要用户已批准权限的敏感任务；
     * 该组件处于已导出状态（`android:exported="true"`，或在 API 级别 31 之前未显式关闭导出）；
     * 该组件在代码实现中未执行任何手动（清单级或代码级）调用方权限检查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跨进程调用漏洞导出组件实施「权限代理」

* **行为序列与强迫交互**：
  1. 恶意应用无需向终端用户弹出任何二次授权或诱导提示，直接构造跨应用请求（如绑定脆弱的导出 `Service` 或向未校验的 `Receiver` 发送请求）触发目标导出组件。
  2. 因存在漏洞的合法组件既未配置清单 `android:permission` 限制，又未在 `onBind()` 等入口调用 `enforceCallingPermission` 对调用方进行身份与权限校验，合法应用自身持有的高危权限被直接「代理（Permission Proxying）」给零权限恶意应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：借合法应用权限零弹窗访问敏感资源或执行特权操作

* **行为序列与强迫交互**：
  1. 存在漏洞的组件以自身已获授权的上下文代为执行敏感操作（如读取受保护的通讯录、日历或访问其他受限用户数据）。
  2. 恶意应用通过返回的 `IBinder` 接口或响应数据获取敏感资源结果，在全程绕过 Android 运行时（危险）权限审批弹窗的情况下完成越权窃密与滥用；官方指出其具体危害取决于存在漏洞的组件上下文及其所持有的权限集合。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 清单级权限绑定配置（防止导出 `Service` / `Receiver` 成为权限代理）**：
  * 官方规范要求凡导出执行敏感权限任务的组件时，必须在 `AndroidManifest.xml` 为传入请求声明对等权限（Android Studio IDE 针对接收器和服务提供相应 Lint 审计规则）：
```xml
<manifest ...>
    <uses-permission android:name="android.permission.READ_CONTACTS" />
    <application ...>
        <service
            android:name=".MyExportService"
            android:exported="true"
            android:permission="android.permission.READ_CONTACTS" />
    </application>
</manifest>
```

* **2. 代码级调用方权限强制校验（`enforceCallingPermission`）**：
  * 若未在清单声明静态限制，必须在服务绑定（`onBind`）或组件入口处显式调用 `enforceCallingPermission` 拦截未授权调用方（以下为官方提供的 Kotlin 与 Java 实现特征）：
```kotlin
class MyExportService : Service() {
    private val binder = MyExportBinder()

    override fun onBind(intent: Intent): IBinder? {
        // Enforce calling app has the required permission
        enforceCallingPermission(
            Manifest.permission.READ_CONTACTS,
            "Calling app doesn't have READ_CONTACTS permission."
        )
        // Permission is enforced, proceed with export logic
        return binder
    }

    // Inner class for your Binder implementation
    private inner class MyExportBinder : Binder() {
        // Permission is enforced, proceed with export logic
    }
}
```
```java
public class MyExportService extends Service {
    @Override
    public IBinder onBind(Intent intent) {
        // Enforce calling app has the required permission
        enforceCallingPermission(
            Manifest.permission.READ_CONTACTS,
            "Calling app doesn't have READ_CONTACTS permission."
        );
        return binder;
    }

    // Inner class for your Binder implementation
    private class MyExportBinder extends Binder {
        // Permission is enforced, proceed with export logic
    }
}
```

* **3. 禁止非必要导出与签名级权限隔离（API 31+ 基线与同源共享）**：
  * 除非绝对必要，应显式关闭组件导出（自 Android 12 / API 级别 31 起默认设为 `false`）；若仅在同开发者或受控多应用间共享敏感数据，应采用基于签名的自定义权限（`protectionLevel="signature"`，无需用户交互确认即可依据证书签名密钥校验调用方），并遵循「单任务端点（关注点分离）」原则拆分如日历与通讯录等不同权限作用域的服务端点：
```xml
<activity
    android:name=".MyActivity"
    android:exported="false" />
```
```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.myapp">
    <permission
        android:name="my_custom_permission_name"
        android:protectionLevel="signature" />
</manifest>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Permission-based Access Control to Exported Components - Android Developers](https://developer.android.com/privacy-and-security/risks/access-control-to-exported-components?hl=zh-cn)
