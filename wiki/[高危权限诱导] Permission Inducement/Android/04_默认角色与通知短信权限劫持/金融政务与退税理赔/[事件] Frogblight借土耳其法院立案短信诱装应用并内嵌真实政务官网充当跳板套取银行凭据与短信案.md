# [事件] Frogblight借土耳其法院立案短信诱装应用并内嵌真实政务官网充当跳板套取银行凭据与短信案

* **攻击类型**：高危权限诱导 · 短信钓鱼（Smishing）诱装侧载应用 + 真政务官网 WebView 跳板与 JavaScript 注入窃密 + 短信劫持（Android 银行木马与间谍软件）
* **活跃时间与地区**：2025 年 8 月首次发现，2025 年 9 月持续迭代更新（2025 年 12 月由 Kaspersky Securelist 公开披露） · 主要针对**土耳其**个人用户（遥测数据显示绝大多数受害者位于土耳其；部分变体集成地理围栏检测，识别到美国地区或模拟器环境即自动退出） · 原文未披露具体感染设备总数与涉案金额（研究人员曾访问其中一处钓鱼下载站管理后台，但下载计数统计功能尚未完善，仅显示攻击者自身测试下载数据）
* **涉事软件与样本**：
  * **恶意家族与检出名**：`Frogblight`（因控制面板出现 `"fr0g"` 标识而命名；Kaspersky 检出为 `HEUR:Trojan-Banker.AndroidOS.Frogblight.*`、`HEUR:Trojan-Banker.AndroidOS.Agent.eq`、`HEUR:Trojan-Banker.AndroidOS.Agent.ep`、`HEUR:Trojan-Spy.AndroidOS.SmsThief.de`）
  * **伪装应用名称与载体**：初期伪装为通过官方政府网页查阅法院案件卷宗的客户端（并在后续版本于 Android 12 以上系统启动后将桌面名称篡改为 `"Davalarım"`，更低版本系统则隐藏桌面图标）；后续变体扩展至伪装官方社会救助申领应用（`08a3b1fb2d1abbdbdd60feb8411a12c7`）及更通用的 **Chrome 浏览器**（`d7d15e02a9cd94c8ab00c043aef55aff`）
  * **关键组件与服务名**：`com.capcuttup.refresh.PersistentService`（前台持久化服务）、`capcuttup.refresh.AccessibilityAutoClickService`（早期样本用于防卸载与劫持目标应用启动，后续版本移除）、`capcuttup.refresh.BootReceiver`（开机自启调度）、`com.puzzlesnap.quickgame.CustomKeyboardService`（后续版本新增的自定义输入法键盘记录服务）
  * **钓鱼分发域名与开源仓库**：`https://farketmez37[.]cfd/e-ifade.apk`、`https://farketmez36[.]sbs/e-ifade.apk`、`https://e-ifade-app-5gheb8jc.devinapps[.]com/e-ifade.apk`；钓鱼站源码 GitHub 仓库 `https://github[.]com/eraykarakaya0020/e-ifade-vercel`（适配 Vercel 快速部署）；关联 GitHub 账号 `https://github[.]com/Chromeapk`（同时托管 Frogblight 与 Coper 恶意 APK）
  * **C2 域名与 IP**：`1249124fr1241og5121.sa[.]com`、`froglive[.]net`、`45.138.16.208[:]8080`
  * **高危权限**：`MANAGE_EXTERNAL_STORAGE`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`QUERY_ALL_PACKAGES`、`BIND_ACCESSIBILITY_SERVICE`、`DISABLE_KEYGUARD`、`RECEIVE_BOOT_COMPLETED`、`QUICKBOOT_POWERON`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SCHEDULE_EXACT_ALARM`、`USE_EXACT_ALARM`、`READ_PHONE_STATE`、`POST_NOTIFICATIONS`、`FOREGROUND_SERVICE`、`FOREGROUND_SERVICE_DATA_SYNC`、`RECEIVE_MMS`、`RECEIVE_WAP_PUSH`
  * **涉案 APK 文件 MD5 哈希**：`9dac23203c12abd60d03e3d26d372253`（早期法院卷宗伪装样本）、`d7d15e02a9cd94c8ab00c043aef55aff`（假 Chrome 浏览器变体）、`115fbdc312edd4696d6330a62c181f35`（含反模拟器与地理围栏样本）、`08a3b1fb2d1abbdbdd60feb8411a12c7`（WebSocket 通信与社会救助伪装样本）、`8483037dcbf14ad8197e7b23b04aea34`、`105fa36e6f97977587a8298abc31282a`、`e1cd59ae3995309627b6ab3ae8071e80`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：涉诉恐吓短信引流与钓鱼下载页投递

* **行为序列与强迫交互**：
  1. 攻击者向土耳其本地用户群发钓鱼短信（Smishing），谎称收件人已被卷入司法诉讼案件，附带外部下载链接诱导其点击查阅案件卷宗。
  2. 受害者点击短信链接后跳转至部署在 Vercel 或临时域名下的仿冒网页（如 `e-ifade` 主题钓鱼站），页面提示需点击按钮下载专用客户端以查阅涉案卷宗。
  3. 受害者手动下载并侧载安装名称与涉案文件同名的恶意 APK（后期变体亦通过假冒社会救助申领客户端或假 Chrome 浏览器诱装）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼下载页面正文与按钮文案（报告实景截图）】**
> * `"Mahkeme dosyanızı görüntülemek için lütfen aşağıdaki bağlantıya tıklayın"`（请点击下方链接查看您的法院卷宗）
> * `"e-İfade (Dosyaları görüntülemek için tıklayınız)"`（电子笔录 / e-İfade（请点击查看文件））
>
> **【原文转述话术（钓鱼短信内容）】**
> * 钓鱼短信向收件人声称其正涉及一起法院诉讼案件，并提供链接诱导用户自行下载所谓“通过官方政府网页查阅法院案件卷宗”的应用程序。

![阶段 1 实景（报告原图）：Frogblight 钓鱼分发站点移动端页面，以查看法院卷宗为由诱导点击「e-İfade」按钮下载恶意 APK](../../../../assets/report_screenshots/p1_perm/securelist-com-776310543a_2cfc33d5.png)

#### 阶段 2：启动索取短信与全盘存储高危权限并伪装图标

* **行为序列与强迫交互**：
  1. 恶意应用安装并启动后，立即向受害者索取发送与读取短信（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`）以及读写设备存储（`MANAGE_EXTERNAL_STORAGE` 等）的高危权限。
  2. 完成初始启动与授权后，木马根据系统版本采取隐藏或伪装策略：若设备系统高于 Android 12，应用将自身名称修改为 `"Davalarım"`；若为 Android 12 及以下版本，则直接隐藏桌面应用图标以逃避察觉。
  3. 在早期样本中，恶意应用同时包含无障碍服务 `capcuttup.refresh.AccessibilityAutoClickService`，用于阻止受害者手动卸载应用并在目标应用启动时拉起受控 WebView 页面。
* **真实诱骗原话 / 界面文案**：

> **【系统桌面伪装应用名称】**
> * `"Davalarım"`（我的案件）
>
> **【原文转述话术（权限申请借口）】**
> * 应用启动后以“需要展示与用户相关的法院案件卷宗”为由，诱导受害者授予发送、读取短信以及读写设备存储空间的权限。

#### 阶段 3：内嵌真实政府电子政务官网充当信任跳板并强切网银认证

* **行为序列与强迫交互**：
  1. 在获得所需权限后，Frogblight 在应用内置的 `WebView` 中直接打开**真实的土耳其官方政府电子政务网页**（用于查询法院案件卷宗），提示受害者登录身份。
  2. 该真实政务门户提供多种身份验证方式，其中包含“通过网上银行登录（online banking）”选项——用户选定对应商业银行后，将跳转至该银行官方网站的真实登录表单完成核验。
  3. 由于银行网银登录环节正是攻击者的窃密目标，无论受害者在政务登录页面选择了哪种验证方式，Frogblight 均在等待 **2 秒**后强制打开网上银行登录路径，促使受害者在看似完全合法的政务—银行联合流程中输入银行卡号与网银凭据。
* **真实诱骗原话 / 界面文案**：
* 原文未披露该阶段恶意弹窗自绘文案（此阶段核心欺骗依托真实合法的土耳其政府官网及银行官方登录页面本身的交互界面建立信任）。

#### 阶段 4：WebView 脚本注入截获凭据与全量设备间谍回传

* **行为序列与强迫交互**：
  1. 针对 `WebView` 中加载完成的每一个网页，Frogblight 自动注入恶意 JavaScript 代码，实时监听并捕获用户在真实银行网页表单中输入的各类凭据与交互数据。
  2. 捕获的网银输入数据通过 REST API（`saveInjection`、`reportHijackSuccess`、`sendTelegramMessage`）或新版 WebSocket 接口持续上传至 C2 服务器，连带回传设备 IP、页面 URL、标题与权限状态。
  3. 与此同时，后台服务借助已获批的短信与存储权限截获并上传全部收发短信（含银行双因素动态验证码），并按 C2 指令执行任意短信发送（含群发）、枚举已安装应用列表、遍历设备文件目录及生成上传图片缩略图、窃取通讯录与通话记录及篡改联系人等操作；后续版本还通过 `CustomKeyboardService` 将按键记录写入本地文件实现键盘记录窃密。
* **真实诱骗原话 / 界面文案**：
* 原文未披露本阶段具体话术（此阶段在后台静默或依托 WebView 注入脚本完成数据收割，同时支持由 C2 下发自定义标题与正文的任意通知展示）。

---

### 真实样本静态逆向与代码对抗特征

* **核心组件与持久化机制（样本 `9dac23203c12abd60d03e3d26d372253` 等）**：
  * `capcuttup.refresh.PersistentService`：核心前台持久化服务，应用在前台运行期间每 **2 秒**向 C2 发送一次心跳并在无报错时调用 `fetchOutbox` 与 `getFileCommands`；屏幕点亮、服务启动或收到新短信时触发相应回传接口。
  * `capcuttup.refresh.BootReceiver`：监听 `RECEIVE_BOOT_COMPLETED` 与 `QUICKBOOT_POWERON`，在设备重启后通过闹钟与作业调度重建持久化任务。
  * `capcuttup.refresh.AccessibilityAutoClickService`：存在于早期分析样本中，负责阻止应用被删除并在目标应用启动时于 `WebView` 打开指定网站；在后续版本中已被移除。
  * `com.puzzlesnap.quickgame.CustomKeyboardService`：在假 Chrome 变体（`d7d15e02a9cd94c8ab00c043aef55aff`）中新增的自定义输入法服务，用于将用户按键记录写入文件。
* **反分析与地理围栏（样本 `115fbdc312edd4696d6330a62c181f35`）**：
  * 启动阶段检测设备型号等运行环境特征，一旦发现处于模拟器环境或设备位于**美国**即自动终止运行。
* **REST API 通信接口（Retrofit 实现，早期样本）**：
  * 包括 `pingDevice`、`updateDevice`、`updatePermissionStatus`、`savePermission`、`saveAppList`、`getAllPackages`、`getPackageUrl`、`reportHijackSuccess`、`saveInjection`、`sendTelegramMessage`、`sendSms`、`fetchOutbox`、`ackOutbox`、`getFileCommands`（支持 `download`、`generate_thumbnails`、`list`、`thumbnail`）、`uploadFile`、`uploadFileList`、`uploadFileListLog`、`uploadBatchThumbnails`、`uploadThumbnailLog`；后期假 Chrome 样本新增 `getContactCommands`（`ADD_CONTACT`、`DELETE_CONTACT`、`EDIT_CONTACT`）、`sendCallLogs`、`sendNotificationLogs`。
* **WebSocket JSON 指令协议（样本 `08a3b1fb2d1abbdbdd60feb8411a12c7`）**：
  * 后期版本放弃 REST API 改为使用带专用密钥鉴权的 WebSocket 通信（密钥与 Web 管理后台登录密钥一致，印证其 MaaS 运营模式），指令模板如下：

```json
{
  "id": <command ID>,
  "command_type": <command name>,
  "command_data": <command data>
}
```

* 主要 WebSocket 指令覆盖设备注册与保活（`connect`、`connection_success`、`update_device`、`health_check`、`health_check_command`、`reconnect`、`disconnect`、`auth_error`、`connect_error`）、短信收发与窃取（`sms_send_command`、`bulk_sms_command`、`message_list_request`）、联系人增删改查（`get_contacts_command`、`contact_list`、`add_contact_command`、`contact_add`、`contact_delete`、`delete_contact_command`、`contact_edit`）、文件管理（`get_files_command`、`file_list`、`file_download`、`file_thumbnail`、`file_thumbnails`、`file_upload_command`、`file_download_command`、`download_file_command`）、应用与注入控制（`get_app_list_command`、`package_list_response`、`new_webview_data`、`new_injection`、`notification_send`、`get_call_logs_command`、`get_notifications_command`、`take_screenshot_command`、`get_permissions_command`、`commands_list`、`pong_device`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Frogblight Banking Trojan Uses Official Government Websites as Intermediary to Steal Banking Credentials - Securelist](https://securelist.com/frogblight-banker/118440)
* [Kaspersky Uncovers Frogblight: New Android Banking Trojan Targeting Turkiye via Fake Court Case Viewer, Social Support & Chrome APKs - Kaspersky](https://www.kaspersky.com/about/press-releases/kaspersky-uncovers-frogblight-a-new-android-banking-trojan-targeting-turkiye)
