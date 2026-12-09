# [事件] Android隐式Intent权限标志透传致任意内容提供者越权（Oversecured）

* **攻击类型**：高危权限诱导与跨应用权限继承越权 · `setResult` 原始 Intent 回传及隐式 Intent 中 `FLAG_GRANT_READ_URI_PERMISSION` / `FLAG_GRANT_WRITE_URI_PERMISSION` 权限标志透传
* **活跃时间与地区**：2021 年 1 月 15 日公开披露 · 全球 · Oversecured 在公开靶场应用 OVAA（`oversecured.ovaa`）及真实应用（文中明确提及 TikTok 因任意 Content Provider 访问最终导致任意代码执行）中验证的三类高危 URI 授权越权链路
* **涉事软件与样本**：
  * **实证靶场与典型漏洞组件**：OVAA（`oversecured.ovaa`，`oversecured/ovaa/activities/DeeplinkActivity.java`）、示例包名 `com.victim`（`com.victim.VulnerableActivity`、`com.victim.ContentProvider`、`com.victim.ProcessImageActivity`）及受影响真实案例 TikTok
  * **高危权限与系统目标**：`android.permission.READ_CONTACTS`、`ContactsContract.RawContacts.CONTENT_URI`、受保护非导出内容提供者 `com.victim.provider`（`exported="false"`、`grantUriPermissions="true"`）
  * **关键 Intent 与授权标志**：`Intent.FLAG_GRANT_READ_URI_PERMISSION`、`Intent.FLAG_GRANT_WRITE_URI_PERMISSION`、`MediaStore.ACTION_IMAGE_CAPTURE`、`oversecured.ovaa.action.GRANT_PERMISSIONS`、深链 `oversecured://ovaa/grant_uri_permissions`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标应用导出组件与 `grantUriPermissions` 权限面识别

* **行为序列与强迫交互**：
  1. 在 Android 机制中，若组件 A 本身无权访问某 Content Provider，即使为其 Intent 设置 `FLAG_GRANT_READ_URI_PERMISSION`，系统也会忽略该标志；但一旦**自身拥有该 Content Provider 访问权的高权限应用**将带有该标志的 Intent 转发或通过 `Activity.setResult(code, intent)` 回传给组件 B，系统便会将对应的临时读写权限授予组件 B。
  2. 攻击者定位存在以下三类配置之一的目标应用（自身无须申请敏感权限，或仅作为一个普通低权限 App 安装在同机）：
     * **模式一（导出中转 Activity 直接回传输入 Intent）**：目标应用拥有 `exported="true"` 的 `com.victim.VulnerableActivity`，内部存在 `exported="false"` 但声明了 `android:grantUriPermissions="true"` 的私有内容提供者 `com.victim.provider`，或该应用本身已获得用户授予的高危系统权限（如 `android.permission.READ_CONTACTS`）。
     * **模式二（导出 Activity 携带外部 URI 发起隐式 `startActivityForResult`）**：目标应用导出 `com.victim.ProcessImageActivity`，读取外部传入的 `getIntent().getData()` 后直接拼装隐式 Intent（如 `MediaStore.ACTION_IMAGE_CAPTURE`）并附带 `FLAG_GRANT_READ_URI_PERMISSION` 向外发出。
     * **模式三（可浏览深链 Activity 转发隐式选择器返回结果）**：如 OVAA 中的 `oversecured.ovaa.activities.DeeplinkActivity`（同时配置了 `BROWSABLE` 深链 `oversecured://ovaa`），在处理 `/grant_uri_permissions` 路径时会发出隐式 Intent `"oversecured.ovaa.action.GRANT_PERMISSIONS"` 并在 `onActivityResult` 中原样执行 `setResult(resultCode, data)`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：同机恶意应用构造定向 URI 载荷或抢占隐式 Intent 接收端

* **行为序列与强迫交互**：
  1. **针对模式一（直接主动调用越权反弹）**：零权限恶意应用在其 `onCreate()` 中构造一条 Intent，将 `data` 设为目标应用私有内容提供者 URI `"content://com.victim.provider/secret_data.txt"` 或系统通讯录提供者 `ContactsContract.RawContacts.CONTENT_URI`，显式加上 `Intent.FLAG_GRANT_READ_URI_PERMISSION` 标志，并通过 `startActivityForResult()` 拉起 `com.victim.VulnerableActivity`。
  2. **针对模式二与模式三（抢占隐式 Intent 接收端）**：恶意应用在清单中注册高优先级 `InterceptActivity`（`android:priority="999"`），分别匹配 `android.media.action.IMAGE_CAPTURE`（精确匹配 `scheme="content"`、`host="com.victim.provider"`、`path="/secret_data.txt"`）或 OVAA 自定义动作 `oversecured.ovaa.action.GRANT_PERMISSIONS`。随后由恶意应用的 `MainActivity` 主动拉起目标导出组件 `ProcessImageActivity` 或 `DeeplinkActivity`（触发路径 `/grant_uri_permissions`），迫使宿主应用向系统发出携带敏感动作的隐式 Intent。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：权限标志透传与系统级临时授权自动颁发

* **行为序列与强迫交互**：
  1. **模式一反弹授权**：`VulnerableActivity.onCreate()` 未过滤直接执行 `setResult(-1, getIntent()); finish();`。Android 系统在校验到 `com.victim` 确实具备访问 `com.victim.provider` 或系统通讯录（因声明了 `READ_CONTACTS`）的合法权限后，认定了回传 Intent 中的 `FLAG_GRANT_READ_URI_PERMISSION`，立即将临时读取授权颁发给发起 `startActivityForResult()` 的恶意应用，整个过程用户不会看到任何新增权限弹窗。
  2. **模式二隐式劫持授权**：`ProcessImageActivity` 以自身身份构造 `new Intent(MediaStore.ACTION_IMAGE_CAPTURE, getIntent().getData())` 并附带 `FLAG_GRANT_READ_URI_PERMISSION` 启动；攻击者的 `InterceptActivity` 截获该隐式 Intent 后，直接继承宿主赋予该 URI 的读取权限。
  3. **模式三闭环双向透传**：OVAA 的 `DeeplinkActivity` 收到路径 `/grant_uri_permissions` 后发出隐式 Intent `"oversecured.ovaa.action.GRANT_PERMISSIONS"`（请求码 `1003`）；攻击者预先部署的 `InterceptActivity` 截获该请求并在 `setResult()` 中伪造返回一条包含 `content://com.victim.provider/secret_data.txt` 与 `FLAG_GRANT_READ_URI_PERMISSION` 的新 Intent；`DeeplinkActivity.onActivityResult()` 未做任何校验便执行 `setResult(resultCode, data)` 将该 Intent 原样转交回恶意应用 `MainActivity`，同样触发权限颁发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Oversecured 静态扫描报告检出 OVAA 应用 DeeplinkActivity.java 接收隐式 Intent 返回结果并直接通过 setResult 透传给调用方](../../assets/report_screenshots/p1_perm/oversecured-com-d574f74c25_8c9228db.png)

#### 阶段 4：跨应用读取私有文件与系统通讯录全量转储

* **行为序列与强迫交互**：
  1. 恶意应用在 `onActivityResult()` 或 `InterceptActivity.onCreate()` 中接收已被系统授予临时可读权限的 `Uri`。
  2. 若目标为宿主应用私有文件（`content://com.victim.provider/secret_data.txt`），恶意应用直接调用 `getContentResolver().openInputStream(uri)` 并借助 `IOUtils.toString(inputStream)` 将受保护的私有数据完整读出并记录或外传。
  3. 若目标为宿主具备权限的系统第三方提供者（如 `ContactsContract.RawContacts.CONTENT_URI`），本身未申请任何联系人权限的恶意应用直接调用 `getContentResolver().query(uri, null, null, null, null)` 遍历所有行列字段，静默完成全量通讯录窃取；而在存在读写授权与可执行文件暴露的复杂场景（如文中提及的 TikTok 案例）中，此类任意 Content Provider 访问最终可演进为任意代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **导出 Activity 原样 `setResult(getIntent())` 致私有与第三方 Provider 失守**：
   ```xml
   <activity android:name="com.victim.VulnerableActivity" android:exported="true" />
   <provider android:name="com.victim.ContentProvider"
       android:exported="false"
       android:authorities="com.victim.provider"
       android:grantUriPermissions="true" />
   ```
   ```java
   // VulnerableActivity.java：未过滤直接回传输入 Intent
   protected void onCreate(Bundle savedInstanceState) {
       super.onCreate(savedInstanceState);
       setResult(-1, getIntent());
       finish();
   }
   ```
   * **攻击端窃取通讯录载荷（自身无需 `READ_CONTACTS` 权限，仅需宿主持有该权限）**：
   ```java
   Intent intent = new Intent();
   intent.setData(ContactsContract.RawContacts.CONTENT_URI);
   intent.setFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
   intent.setClassName("com.victim", "com.victim.VulnerableActivity");
   startActivityForResult(intent, 0);
   ```
2. **携带外部 URI 发起隐式 `IMAGE_CAPTURE` 并叠加 `FLAG_GRANT_READ_URI_PERMISSION`**：
   ```java
   // ProcessImageActivity.java
   Intent intent = new Intent(MediaStore.ACTION_IMAGE_CAPTURE, getIntent().getData());
   intent.setFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
   startActivityForResult(intent, 0);
   ```
   ```xml
   <!-- 攻击端 AndroidManifest.xml 精准拦截指定 Content URI -->
   <activity android:name=".InterceptActivity">
       <intent-filter android:priority="999">
           <action android:name="android.media.action.IMAGE_CAPTURE" />
           <category android:name="android.intent.category.DEFAULT" />
           <data android:scheme="content"
               android:host="com.victim.provider"
               android:path="/secret_data.txt" />
       </intent-filter>
   </activity>
   ```
3. **OVAA `DeeplinkActivity.java` 隐式结果透传链**：
   * `AndroidManifest.xml` 第 8-15 行配置 `oversecured.ovaa.activities.DeeplinkActivity` 接收 `oversecured://ovaa`。
   * `DeeplinkActivity.java` 第 41-45 行对 `"/grant_uri_permissions"` 分支构造 `new Intent("oversecured.ovaa.action.GRANT_PERMISSIONS")` 并调用 `startActivityForResult(i, 1003)`；第 55-59 行在 `onActivityResult` 中判断 `if (resultCode == -1 && requestCode == 1003)` 后直接调用 `setResult(resultCode, data);`。
4. **官方修复范式（绝不完整重定向外部 Intent，仅抽取必要字段）**：
   ```java
   Intent intent = new Intent();
   intent.putExtra("value", getIntent().getStringExtra("value"));
   setResult(-1, intent);
   finish();
   ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Oversecured (2021-01-15) — Gaining Access to Arbitrary Content Providers](https://oversecured.com/blog/gaining-access-to-arbitrary-content-providers)
