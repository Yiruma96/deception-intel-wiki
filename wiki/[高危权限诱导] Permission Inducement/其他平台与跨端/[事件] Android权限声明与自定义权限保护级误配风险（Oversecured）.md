# [事件] Android权限声明与自定义权限保护级误配风险（Oversecured）

* **攻击类型**：高危权限诱导与隐蔽提权 · Android 清单权限误配（遗漏 `protectionLevel`、跨应用未重声明、名称/属性拼写错误）及导出组件权限代理转发
* **活跃时间与地区**：2021-08-20 公开披露（文中提及此前已有内置三星应用因遗漏 `protectionLevel` 导致隐私泄露的真实漏洞） · 全球
* **涉事软件与样本**：文中示例应用与组件 `My Cool Cam`（`com.mycoolcam`、`.CoolCamActivity`、自定义权限 `com.mycoolcam.USE_COOL_CAMERA`、Action `com.mycoolcam.LAUNCH_COOL_CAM`）、`My Cool Reader`（`com.mycoolreader`、`.AllUserNotesContentProvider`、`content://com.mycoolreader.notes_provider`）、`com.exampleapp.contacts`（`.ContactsProvider`、`content://com.exampleapp.contacts`，代理访问 `ContactsContract.CommonDataKinds.Phone` / `content://com.android.contacts/data/phones`）；真实历史受影响实例提及某内置三星应用（built-in Samsung app，因未设 `protectionLevel` 致使其他应用可读取受害者通话记录与短信）；涉及系统机制与错误码 `android.permission.READ_CONTACTS`、`SecurityException: Permission Denial`、`ActivityNotFoundException`、`INSTALL_FAILED_DUPLICATE_PERMISSION`（无独立样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标应用权限声明与保护级配置缺陷形成（5 类常见开发错误）

* **行为序列与强迫交互**：
  1. **遗漏 `protectionLevel`（Forgotten `protectionLevel`）**：开发者在 `AndroidManifest.xml` 中定义 `<permission android:name="com.mycoolcam.USE_COOL_CAMERA" />` 时未显式指定 `android:protectionLevel`。Android 系统默认将其保护级别标记为 `normal`，任何应用均可声明并使用。Oversecured 指出，此前某内置三星应用的开发者即犯下同类错误，导致手机上的其他应用可读取受害者的通话记录（call history）和短信（SMS messages）等敏感数据。
  2. **生态跨应用未各自重声明（Ecosystem mistakes）**：开发者拥有同一生态的两款应用 `My Cool Cam`（`com.mycoolcam`）与 `My Cool Reader`（`com.mycoolreader`）。`My Cool Cam` 定义了 `protectionLevel="signature"` 的自定义权限 `com.mycoolcam.USE_COOL_CAMERA`，而 `My Cool Reader` 仅在清单中使用 `<uses-permission>` 并用该权限限制其导出的 `.AllUserNotesContentProvider`，却未在自身清单中重新声明该 `<permission>`。当受害者设备**仅安装 `My Cool Reader` 而未安装 `My Cool Cam`** 时，Android 系统无从知晓该权限定义，默认将其保护级别判定为 `normal`。
  3. **权限名称拼写错误（Typos in permission names）**：清单顶部声明了签名级权限 `com.mycoolcam.USE_COOL_CAMERA`，但在保护 `.CoolCamActivity` 时将属性误写为 `android:permission="com.mycoolcam.USE_COOL_CAM"`。最终系统将 `USE_COOL_CAMERA` 设为 `signature`，而将未声明的 `USE_COOL_CAM` 设为 `normal`。
  4. **组件限制属性名误写（Typos in component declarations）**：在 `<activity>` 声明中将设定访问权限的属性 `android:permission` 误写为 `android:uses-permission="com.mycoolcam.USE_COOL_CAMERA"`，等效于该导出组件完全没有任何权限保护。
  5. **未充分保护自身持有的高危权限（Insufficient protection of permissions）**：应用自身合法申请了 `android.permission.READ_CONTACTS` 危险权限，却在 `AndroidManifest.xml` 中将 `.ContactsProvider`（`authorities="com.exampleapp.contacts"`）设为 `android:exported="true"` 且未添加任何访问权限约束，而该 Provider 的 `query()` 直接代理查询系统的 `ContactsContract.CommonDataKinds.Phone.CONTENT_URI`（即 `content://com.android.contacts/data/phones`）。
* **真实诱骗原话 / 界面文案**：原文未披露具体诱导话术；报告配图展示了应用请求文件访问权限的典型界面文案（"Allow access to your files?" / "The app needs permission to scan selected files and prepare a secure report."）。

![阶段 1 实景（报告原图）：Oversecured 报告中展示的 Android 权限请求弹窗示意图（“Allow access to your files?”）](../../assets/report_screenshots/p1_perm/oversecured-com-8131005f58_25282b6b.png)

#### 阶段 2：第三方恶意应用静默安装与零显性授权绕过

* **行为序列与强迫交互**：
  1. 针对上述被系统默认降级为 `normal` 的自定义权限（遗漏 `protectionLevel`、未安装权限定义方导致的生态缺口、权限名拼写差异），恶意应用只需在自身 `AndroidManifest.xml` 中加入对应的 `<uses-permission>` 声明（例如 `<uses-permission android:name="com.mycoolcam.USE_COOL_CAM" />`）。由于 `normal` 权限对用户“不可见”，系统在安装时自动静默授予，完全不会向用户展示确认弹窗。
  2. 针对 `android:uses-permission` 属性误写或未保护的代理 `ContactsProvider`，恶意应用甚至无需申请任何额外权限即可在安装后直接触达目标组件，大幅降低在应用商店审核与用户授权环节的可见度。
  3. 此外，Oversecured 在 FAQ 中指出：若目标应用已安装，签名不同的第三方应用尝试重声明同名权限以覆盖定义时，系统会抛出 `INSTALL_FAILED_DUPLICATE_PERMISSION` 安装失败错误；因此“补全重声明”仅适用于同证书签名的生态内多应用协同场景。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：后台无感调用导出组件与权限代理跨应用窃密

* **行为序列与强迫交互**：
  1. 恶意应用无需用户交互或运行时危险权限弹窗，直接通过显式 Intent（或查询 ContentProvider URI）调用目标应用暴露的组件（例如触发 `.CoolCamActivity`、查询 `content://com.mycoolreader.notes_provider` 获取用户笔记，或向存在权限误配的系统预置应用读取短信与通话记录）。
  2. 在权限代理场景中，虽然直接查询 `content://com.android.contacts/data/phones` 需要持有 `android.permission.READ_CONTACTS`，但恶意应用只需查询零权限保护的 `content://com.exampleapp.contacts`，即可借脆弱应用作为“代理”间接拖取全部联系人电话数据。
  3. Oversecured 补充说明不同组件在无权访问时的系统行为差异：使用显式 Intent 访问受保护组件会直接抛出 `SecurityException: Permission Denial`；使用隐式 Intent 启动受保护 Activity 会抛出 `ActivityNotFoundException`；广播接收器会忽略无权广播；服务无法通过隐式 Intent 启动。一旦权限或组件保护配置失误，上述系统拦截机制即宣告失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 遗漏 `protectionLevel`（系统默认降级为 `normal`）**

```xml
<permission android:name="com.mycoolcam.USE_COOL_CAMERA" />
```

* **2. 生态跨应用未重声明（仅安装 `My Cool Reader` 时 `USE_COOL_CAMERA` 退化为 `normal`）**

```xml
<!-- My Cool Cam (com.mycoolcam) 清单：定义了 signature 权限 -->
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.mycoolcam">
    <permission
        android:name="com.mycoolcam.USE_COOL_CAMERA"
        android:protectionLevel="signature" />
    <uses-permission android:name="com.mycoolcam.USE_COOL_CAMERA" />
    <application android:label="My Cool Cam">
        <activity
            android:name=".CoolCamActivity"
            android:exported="true"
            android:permission="com.mycoolcam.USE_COOL_CAMERA">
            <intent-filter>
                <action android:name="com.mycoolcam.LAUNCH_COOL_CAM" />
                <category android:name="android.intent.category.DEFAULT" />
            </intent-filter>
        </activity>
    </application>
</manifest>

<!-- My Cool Reader (com.mycoolreader) 清单：未重声明 <permission> -->
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.mycoolreader">
    <uses-permission android:name="com.mycoolcam.USE_COOL_CAMERA" />
    <application android:label="My Cool Reader">
        <provider
            android:name=".AllUserNotesContentProvider"
            android:authorities="com.mycoolreader.notes_provider"
            android:exported="true"
            android:permission="com.mycoolcam.USE_COOL_CAMERA" />
    </application>
</manifest>
```

* **3. 权限名称拼写错误与组件属性拼写错误**

```xml
<!-- 错误 A：声明 USE_COOL_CAMERA，但组件误引用 USE_COOL_CAM -->
<permission
    android:name="com.mycoolcam.USE_COOL_CAMERA"
    android:protectionLevel="signature" />

<activity
    android:name=".CoolCamActivity"
    android:exported="true"
    android:permission="com.mycoolcam.USE_COOL_CAM">
    ...
</activity>

<!-- 错误 B：将 android:permission 误写为 android:uses-permission -->
<activity
    android:name=".CoolCamActivity"
    android:exported="true"
    android:uses-permission="com.mycoolcam.USE_COOL_CAMERA">
    ...
</activity>
```

* **4. 未保护的 `ContactsProvider` 权限代理转发（无需 `READ_CONTACTS` 即可查询通讯录）**

```xml
<!-- AndroidManifest.xml -->
<uses-permission android:name="android.permission.READ_CONTACTS" />
<provider
    android:name=".ContactsProvider"
    android:authorities="com.exampleapp.contacts"
    android:exported="true" />
```

```java
// ContactsProvider.java
public Cursor query(Uri uri, String[] projection, String selection,
                    String[] selectionArgs, String sortOrder) {
    return getContext().getContentResolver().query(
        ContactsContract.CommonDataKinds.Phone.CONTENT_URI,
        projection,
        selection,
        selectionArgs,
        sortOrder
    );
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Oversecured (2021-08-20) — Common Mistakes When Using Permissions in Android](https://oversecured.com/blog/common-mistakes-when-using-permissions-in-android)
