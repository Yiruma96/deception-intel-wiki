# [事件] Android Intent重定向越权访问未导出组件与数据泄露（Ostorlab）

* **攻击类型**：高危权限诱导与跨组件代理越权 · Android Intent 重定向（Intent Redirection，混淆代理人问题）与可变 PendingIntent 重定向（PendingIntent Redirection，能力令牌滥用）
* **活跃时间与地区**：2025-08-31 至 2026-04-23（Ostorlab 发布深度技术分析与 AI 渗透测试验证案例）· 覆盖 Android 12（API 31）至 Android 16（API 36）生态 · 全球范围 · Google Play Console 已将其列为高危告警并强制要求限期修复，逾期未修复应用将被下架
* **涉事软件与样本**：涉及通用 Android 宿主应用中存在缺陷的导出组件（`Activity`、`Service`、`BroadcastReceiver`）、深链（Deep Link / `intent://`）与 WebView 跳转入口，以及使用 `FLAG_MUTABLE` 且包装隐式 Intent 的 `PendingIntent` 能力令牌；文内示例涉及 `RouterActivity`、`LeakyActivity`、`DeepLinkActivity`、`InternalSettingsActivity`、`FileProvider` 等模式；未绑定特定单包 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：识别存在代理转发或能力泄露的导出组件入口

* **行为序列与强迫交互**：
  1. 攻击者从目标应用的 `AndroidManifest.xml` 切入，排查所有标记为 `android:exported="true"`（或在目标版本低于 Android 12 时声明了 `<intent-filter>`）且未受 `android:permission`（特别是 `signature` 级权限）保护的导出组件。
  2. 定位两类脆弱入口：一是存在外部 Intent 输入路径的“代理组件”（读取嵌套 `Intent` 或拼装外部字段后直接转发）；二是存在能力令牌输出路径的组件（将可变、隐式的 `PendingIntent` 通过广播、通知动作、导出服务响应或回调 Intent 暴露给外部）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Android Intent 重定向攻击流示意图，展示攻击者应用向导出代理组件注入不可信输入并借受害应用身份越权触达未导出或权限受保护组件](../../assets/report_screenshots/p1_perm/blog-ostorlab-co-660e9fd1bd_02df1d75.png)

#### 阶段 2：投递特制嵌套 Intent、恶意深链或截获可变 `PendingIntent`

* **行为序列与强迫交互**：
  1. **经典 Intent 重定向路径**：外部低权限恶意应用向受害宿主导出组件发送外层 Intent，并在其中夹带恶意输入，常见载体包括：通过 `getParcelableExtra()` / `IntentCompat.getParcelableExtra()` 读取的序列化嵌套 `Intent`；通过 `Intent.parseUri(..., Intent.URI_INTENT_SCHEME)` 解析的 `intent://` 字符串（例如由网页或深链 `myapp://open?next=intent:#Intent;component=com.victim.app/.InternalActivity;end` 触发）；或由 `getStringExtra()` 传入类名、Action 与 URI 再拼接成的新 Intent。
  2. **反向 PendingIntent 重定向路径**：当受害应用使用 `PendingIntent.FLAG_MUTABLE`（或在 targetSdk <= 30 时省略标志默认可变）包装一个未设置 `component` 或 `package` 的隐式 Intent 并向外派发时，恶意应用接收该不透明 Binder 句柄（`PendingIntent`），随后调用 `send(context, 0, fillInIntent)` 借助 `Intent.fillIn()` 规则注入自定义 `action`、`data`、`package`、`extras` 及 URI 授权标志（若创建者启用了 `FILL_IN_COMPONENT` 还可覆盖目标组件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：PendingIntent 能力令牌安全模型示意图，展示创建方应用、system_server 内受保护的 PendingIntentRecord（含创作者 UID）以及接收方调用 send(fillIn) 触发越权分发的跨边界机制](../../assets/report_screenshots/p1_perm/blog-ostorlab-co-660e9fd1bd_be023727.png)

#### 阶段 3：借混淆代理人身份穿透组件隔离与 URI 授权边界

* **行为序列与强迫交互**：
  1. 受害宿主在未充分校验目标组件与标志位的情况下，以自身 UID 和权限调用 `startActivity()`、`startActivityForResult()`、`startService()`、`bindService()`、`startForegroundService()`、`sendBroadcast()`、`ActivityResultLauncher.launch()` 或 `setResult()` 转发攻击者控制的 Intent。
  2. 系统在权限检查时仅核验 `startActivity()` 的直接调用方（即受害宿主自身），导致宿主原本声明的 `android:exported="false"` 内部保护与权限声明被完全绕过；若宿主对目标执行 `setResult(RESULT_OK, getIntent())` 或转发带有 `FLAG_GRANT_READ_URI_PERMISSION`、`FLAG_GRANT_WRITE_URI_PERMISSION`、`FLAG_GRANT_PERSISTABLE_URI_PERMISSION`、`FLAG_GRANT_PREFIX_URI_PERMISSION` 标志的 Intent（包括 `ClipData`、`EXTRA_STREAM` 与 `MediaStore.EXTRA_OUTPUT` 中的 URI），系统还会代表宿主向攻击者组件授予对应 `content://` 私有数据的临时甚至持久化读写权限。
  3. 即便在 Android 16（API 36）默认启用嵌套 Intent 来源令牌校验后，对于应用基于外部字符串自行 `new Intent` 或 `Intent.parseUri()` 构造的 Intent，或开发者主动调用 `removeLaunchSecurityProtection()` 关闭保护的场景，依然会以宿主权限执行越权转发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：拉起未导出组件、窃取私有数据与劫持认证会话

* **行为序列与强迫交互**：
  1. **越权启动内部特权组件**：低权限应用成功拉起宿主未导出的内部页面或系统功能（如内部设置页、账户管理、配置修改或应用内购回调），并可结合多应用深链串联（Deep Link Chaining）作为跳板触达更高价值目标。
  2. **私有 ContentProvider 窃密**：攻击者利用获授的 `FLAG_GRANT_READ_URI_PERMISSION` 访问受害应用未导出但配置了 `android:grantUriPermissions="true"` 或 `FileProvider` 的私有文件；若对应 Provider 存在基于 URI 构建 SQL 查询的缺陷，还可能被进一步利用读取更多内部数据。
  3. **会话与认证令牌劫持**：当导出组件转发内部登录流程结果并通过 `setResult(res, data)` 回传时，恶意调用方可直接在结果回调中截获内部认证令牌或会话凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **典型漏洞代码模式（报告披露的三类核心缺陷写法）**
   * **未校验直接转发嵌套 Intent**：
     ```kotlin
     class RouterActivity : AppCompatActivity() {
         override fun onCreate(savedInstanceState: Bundle?) {
             super.onCreate(savedInstanceState)
             val target = intent.getParcelableExtra<Intent>("target")
             target?.let { startActivity(it) } // 未做任何校验
             finish()
         }
     }
     ```
   * **经 `setResult()` 向恶意调用方回传内部数据**：
     ```java
     public class LeakyActivity extends AppCompatActivity {
         @Override
         protected void onCreate(Bundle savedInstanceState) {
             super.onCreate(savedInstanceState);
             Intent next = getIntent().getParcelableExtra("next");
             startActivityForResult(next, 1001);
         }
         @Override
         protected void onActivityResult(int req, int res, Intent data) {
             super.onActivityResult(req, res, data);
             setResult(res, data); // 将内部返回数据直接透传回外部调用方
             finish();
         }
     }
     ```
   * **Deep Link 参数未经校验直接经 `Intent.parseUri()` 构造并启动**：
     ```kotlin
     val next = intent.data?.getQueryParameter("next") ?: return
     val redirect = Intent.parseUri(next, Intent.URI_INTENT_SCHEME)
     startActivity(redirect)
     ```
   * **向外部暴露可变隐式 `PendingIntent`**：
     ```java
     Intent intent = new Intent(); // 隐式 Intent，未绑定 component/package
     PendingIntent pi = PendingIntent.getActivity(
         this, 0, intent,
         PendingIntent.FLAG_MUTABLE | PendingIntent.FLAG_UPDATE_CURRENT
     );
     Intent deliver = new Intent("com.victim.HAND_OUT_TOKEN");
     deliver.putExtra("token", pi);
     sendBroadcast(deliver);
     ```

2. **审计误区与无效校验特征**
   * 仅校验 `action`、仅判断 `getCallingActivity() != null`，或依赖可由调用方在 `Intent.EXTRA_REFERRER` 中自由伪造的 `getReferrer()`，均无法阻断 Intent 重定向；应使用 `signature` 级权限、比对 `getCallingActivity()`/`getCallingPackage()` 预期包名，或使用 Android 14+ 提供的 `getLaunchedFromUid()`/`getLaunchedFromPackage()`（需发起方通过 `ActivityOptions.setShareIdentityEnabled(true)` 显式共享身份）。

3. **系统级防护与修复对照（Android 12–16 与 AndroidX）**
   * **运行时与静态检测**：Android Lint 内置 `UnsafeIntentLaunch` 检查；Android 12+ 可开启 `StrictMode.VmPolicy.Builder().detectUnsafeIntentLaunch().penaltyLog().build()` 捕获 `UnsafeIntentLaunchViolation`；CodeQL 提供 `java/android/intent-redirection` 查询规则。
   * **Android 16 退出防护高危 API 审计**：Android 16 默认拦截跨应用嵌套 Intent 越权启动，代码审阅需重点排查显式关闭防护的调用 `iSublevel?.removeLaunchSecurityProtection()`。
   * **规范加固方案**：对无需外部调用的组件显式设置 `android:exported="false"` 或绑定 `signature` 权限；使用 `resolveActivity(packageManager)` 结合严格目标组件白名单校验；使用 `androidx.core` 1.9.0+ 的 `IntentSanitizer` 过滤并显式剥离四大 URI 授权标志（`FLAG_GRANT_READ_URI_PERMISSION`、`FLAG_GRANT_WRITE_URI_PERMISSION`、`FLAG_GRANT_PERSISTABLE_URI_PERMISSION`、`FLAG_GRANT_PREFIX_URI_PERMISSION`）；使用 `PendingIntent.FLAG_IMMUTABLE` 搭配显式目标组件替代嵌套 Intent 传参。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ostorlab (2026-04-23) — Android Intent Redirection](https://blog.ostorlab.co/android-intent-redirection.html)
