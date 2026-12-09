# [事件] SpyAgent伪装政务银行与流媒体应用诱授相册权限并用OCR窃助记词

* **攻击类型**：Android 间谍窃密木马（`SpyAgent`；钓鱼短信与社媒私信引流 + 高仿政务/银行/流媒体/实用工具伪装 + 诱导授予存储/短信/通讯录权限 + 全量上传相册图片并经服务端 OCR 识别加密货币钱包助记词）
* **活跃时间与地区**：2024 年 1 月起在韩国大规模活跃，随后向英国扩散（McAfee Labs 2024 年 9 月披露），累计发现逾 280 款伪装恶意应用（另关联阿拉伯语在野实样 `yps.eton.application`）。
* **涉事软件与样本**：
  * **恶意家族**：`SpyAgent`
  * **伪装载体**：逾 280 款假冒韩国及英国银行、贷款、政务服务（如仿冒 `gov24`）、电视流媒体、邮政快递（如 `aepost` 行动）、实用工具乃至讣告通知的 Android 应用；关联本地实样 `yps.eton.application` 伪装为阿拉伯语来电号码与姓名识别工具 `كشف رقم واسم المتصل المجهول`（并在 `res/raw` 内嵌诱饵应用 `كشف المتصل المجهول_8.0_apk-dl.com`）
  * **钓鱼与 C2 域名**：`ahd.lat`、`allsdy999.org`、`etr.lat`、`gf79.org`、`goodapps.top`、`gov24.me`、`gov24.top`、`krgoodapp.top`、`krgov24.top`、`like1902.xyz`、`make69.info`、`messtube999.info`、`mtube888.info`、`mylove777.org`、`oktube999.info`、`top1114.online`、`ytube888.info`；关联实样 `0277b538` 外联 C2 为 `samire[.]ddns[.]net:2020`
  * **C2 指令与服务端组件**：WebSocket / HTTP C2 指令集包括 `ack_contact`、`ack_sms`、`ack_image`、`sound_mode_update`、`send_sms`；服务端基于 Python 与 JavaScript 运行光学字符识别（OCR）引擎解析受害者相册截图，且管理面板已出现 `"iPhone"` 菜单项
  * **高危权限**：存储/相册文件读取、短信收发与读取、通讯录读取、后台运行；关联实样 `yps.eton.application` 声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 等 33 项权限
  * **样本哈希（SHA-256）**：
    * McAfee 报告披露 20 个样本 SHA-256：`5b634ac2eecc2bb83c0403edba30a42cc4b564a3b5f7777fe9dada3cd87fd761`、`4cf35835637e3a16da8e285c1b531b3f56e1cc1d8f6586a7e6d26dd333b89fcf`、`3d69eab1d8ce85d405c194b30ac9cc01f093a0d5a6098fe47e82ec99509f930d`、`789374c325b1c687c42c8a2ac64186c31755bfbdd2f247995d3aa2d4b6c1190a`、`34c2a314dcbb5230bf79e85beaf03c8cee1db2b784adf77237ec425a533ec634`、`f7c4c6ecbad94af8638b0b350faff54cb7345cf06716797769c3c8da8babaaeb`、`94aea07f38e5dfe861c28d005d019edd69887bc30dcc3387b7ded76938827528`、`1d9afa23f9d2ab95e3c2aecbb6ce431980da50ab9dea0d7698799b177192c798`、`19060263a9d3401e6f537b5d9e6991af637e1acb5684dbb9e55d2d9de66450f2`、`0ca26d6ed1505712b454719cb062c7fbdc5ae626191112eb306240d705e9ed23`、`d340829ed4fe3c5b9e0b998b8a1afda92ca257732266e3ca91ef4f4b4dc719f8`、`149bd232175659434bbeed9f12c8dd369d888b22afaf2faabc684c8ff2096f8c`、`f9509e5e48744ccef5bfd805938bf900128af4e03aeb7ec21c1e5a78943c72e7`、`26d761fac1bd819a609654910bfe6537f42f646df5fc9a06a186bbf685eef05b`、`0e778b6d334e8d114e959227b4424efe5bc7ffe5e943c71bce8aa577e2ab7cdb`、`8bbcfe8555d61a9c033811892c563f250480ee6809856933121a3e475dd50c18`、`373e5a2ee916a13ff3fc192fb59dcd1d4e84567475311f05f83ad6d0313c1b3b`、`7d346bc965d45764a95c43e616658d487a042d4573b2fdae2be32a0b114ecee6`、`1bff1823805d95a517863854dd26bbeaa7f7f83c423454e9abd74612899c4484`、`020c51ca238439080ec12f7d4bc4ddbdcf79664428cd0fb5e7f75337eff11d8a`
    * 关联本地实样（`SpyAgent` `yps.eton.application`）SHA-256：`0277b5385bcc033e01966990d356dc643814828e23c4a51be3bc7d1629545c5c`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyAgent_0277b5385bcc033e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼短信、社媒私信与“亲友讣告”诱导访问高仿站点并侧载 APK

* **行为序列与强迫交互**：
  1. 攻击者通过短信或社交媒体私信冒充受害者信任的机构或个人（涵盖贷款机构、韩国政务机构、银行、流媒体平台、邮政快递，后期进一步演变为冒充熟人发送“讣告通知”短信）投递恶意短链。
  2. 受害者点击链接后跳转至高度仿冒合法机构官网的钓鱼页面（如仿冒韩国政府网站 `gov24.me`、`krgov24.top` 等）。
  3. 钓鱼页面提示受害者下载并侧载安装伪装 APK 文件；该恶意活动在韩国已衍生超过 280 个伪装应用，并已向英国地区扩展本地化版本。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者冒充受害者信任的机构（银行、政府服务、邮政或贷款服务）或以熟人号码名义发送“讣告通知”钓鱼短信与社媒私信，诱导点击链接跳转至高仿官网并提示下载安装对应客户端 APK。

#### 阶段 2：以正常业务必要权限为由诱导授予相册、短信、通讯录与后台权限

* **行为序列与强迫交互**：
  1. 伪装应用安装启动后，直接弹出系统级或应用内权限申请页，以维持软件正常运行所必需的业务权限为幌子，集中请求读取存储/相册图片、短信内容、通讯录列表以及后台持续运行权限。
  2. 在关联在野实样 `yps.eton.application`（`0277b538`）中，应用冷启动后利用透明空 Activity（`Theme.Translucent.NoTitleBar`）隐藏自身界面并释放内嵌诱饵 APK（`كشف المتصل المجهول_8.0_apk-dl.com`），随后批量申请相机、文件与媒体、通话记录、短信、通讯录、麦克风、电话与位置 8 项权限，并直接串联拉起系统设备管理员授权页（索取清除全部数据与锁屏能力）；即使用户点击 `Cancel` 拒绝设备管理器，其回调逻辑仍无条件自禁用桌面图标并强制跳转至系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：

> **【关联实样 `0277b538` 权限批量授权页与设备管理员界面实录】**
> * `"Choose what to allow كشف رقم واسم المتصل المجهول to access: Camera / Files and media / Call logs / SMS / Contacts / Microphone / Phone / Location"`（“选择允许‘识别未知来电号码与姓名’访问的内容：相机 / 文件和媒体 / 通话记录 / 短信 / 通讯录 / 麦克风 / 电话 / 位置”）
> * `"Activating this admin app will allow the كشف رقم واسم المتصل المجهول app to perform the following operations: Erase all data / Lock the screen"`（“激活此管理应用将允许‘识别未知来电号码与姓名’应用执行以下操作：清除所有数据 / 锁定屏幕”）

![阶段 2 实景（本机实拍）：关联实样 SpyAgent（0277b538）冷启动后的 8 项高敏权限批量授权界面](../../../../assets/samples/android/0277b5385bcc_raw_frame.png)

![阶段 2 实景（本机实拍）：关联实样 SpyAgent（0277b538）从权限授权、设备管理器拒权到强行跳转并循环拉起系统无障碍设置页的完整流转](../../../../assets/samples/android/0277b5385bcc_utg_storyboard.png)

#### 阶段 3：以无限加载页与空白跳转掩护后台全量上传照片、短信与通讯录

* **行为序列与强迫交互**：
  1. 受害者授予权限并进入应用后，伪装应用故意展示无休止的加载动画、意外跳转页面或短暂空白屏幕以分散受害者注意力，掩盖后台窃密行为。
  2. 木马在后台连接远程 C2 服务器（早期使用 HTTP，后续升级为 WebSocket 双向实时通信以规避传统 HTTP 检测），秘密提取并上传受害者的全部通讯录、全部收发短信（含双因素认证验证码）、设备操作系统版本与手机号信息，以及设备相册中存储的全部图片文件（回传确认指令包括 `ack_contact`、`ack_sms`、`ack_image`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意应用通过无休止的加载画面、突发性页面重定向或短暂空白屏拖延并分散受害者注意力，以掩盖后台批量读取并上传相册照片、短信及通讯录的操作。

#### 阶段 4：服务端 OCR 自动扫描识别加密货币助记词，并借通讯录发短信横向扩散

* **行为序列与强迫交互**：
  1. 攻击者在其控制面板（Admin Page）后端部署基于 Python 与 JavaScript 的光学字符识别（OCR）处理流水线，将受害者上传至 `uploads` 目录的海量图片自动转换为文本，定向检索并提取其中包含的 12 词加密货币钱包助记词截图，进而窃取受害者加密资产。
  2. 攻击者同时可通过管理面板向受控设备下发 `sound_mode_update`（修改铃声静音状态）与 `send_sms` 指令，劫持受害者手机向其通讯录中提取的亲友联系人发送附带钓鱼链接的短信（如伪装亲友发出的讣告通知），利用熟人号码背书大幅提升横向传播命中率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体交互文案（服务端自动 OCR 提取助记词，管理端按 `"iPhone"` 与 Android 受害设备列表管控并下发 `send_sms` 横向扩散指令）。

---

### 真实样本静态逆向与代码对抗特征

* **`SpyAgent` 报告样本对抗演进特征**：
  * **通信协议升级**：从初期的明文 HTTP 请求升级为基于 WebSocket 的双向长连接，以绕过传统基于 HTTP 特征的网络流量监测。
  * **代码混淆**：采用字符串编码、插入大量无用冗余代码（junk code）以及重命名类/方法/变量名等混淆手段延缓逆向分析。
  * **C2 指令与服务端暴露面**：控制指令含 `ack_contact`、`ack_sms`、`ack_image`、`sound_mode_update`、`send_sms`；部分 C2 因配置不当暴露根目录与 `uploads` 目录及后台 OCR 详情页。
* **关联本地实样（`yps.eton.application` / SHA-256 `0277b5385bcc...`）静态逆向特征**：
  * **零引导文案与透明跳转链**：入口 `yps.eton.application.M` 声明 `Theme.Translucent.NoTitleBar` 且不调用 `setContentView()`，全包无诱导对话框或 WebView；冷启动后台线程 `M$1` 从 `res/raw` 释放安装内嵌合法诱饵 APK（`كشف المتصل المجهول_8.0_apk-dl.com`）。
  * **设备管理员拒权无效强跳转**：`M.onCreate` 拉起系统 `ADD_DEVICE_ADMIN`（`ADD_EXPLANATION=""`），而在 `M.onActivityResult` 中不论用户授权还是点 `Cancel`（`if (resultCode == -1) a(); else a();`），均无条件调用 `M#a()` 禁用桌面入口并直跳 `ACTION_ACCESSIBILITY_SETTINGS`。
  * **无能力位声明下的全量键盘记录**：无障碍服务类 `yps.eton.application.k` 不声明 `accessibility-service` XML 与描述文本（`canRetrieveWindowContent=False`），却在 `onAccessibilityEvent` 中抓取控件文本按 `"Package Name:= %s ... Text:= %s ... ###--- End ---###"` 与 `"key_loggerfxf0x4x4x0fxfonlinec0c1c3a2c0c1c"` 格式回传至 `res/values/strings.xml` 硬编码的 `host=samire[.]ddns[.]net,2020`。
  * **包结构校验**：全包 `2,493,422` 字节，含 1 个未加壳 DEX（`651,600` 字节），`AndroidManifest.xml` 声明 33 项权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Android SpyAgent Campaign Steals Crypto Credentials via Image Recognition - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/new-android-spyagent-campaign-steals-crypto-credentials-via-image-recognition)
* **真实下载样本**：
  * 关联在野实样 `SpyAgent_0277b5385bcc033e`（`yps.eton.application`）| SHA-256：`0277b5385bcc033e01966990d356dc643814828e23c4a51be3bc7d1629545c5c` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyAgent_0277b5385bcc033e.apk`
