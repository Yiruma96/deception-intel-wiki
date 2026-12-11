# [事件] TangleBot借疫苗预约与电网断电短信伪造播放器更新连续九道弹窗骗取无障碍与网络权限案

* **攻击类型**：高危权限诱导 / 短信钓鱼（Smishing）+ 伪造插件更新侧载 + 全权限无障碍（Accessibility）与覆盖层窃密银行木马
* **活跃时间与地区**：2021 年 9 月初起持续活跃（另有 2026 年捕获的关联在野变体样本）；2021 年主活动定向针对美国与加拿大 Android 移动用户，2026 年在野 IPTV 变体面向土耳其与意大利用户
* **涉事软件与样本**：
  * **2021 年北美短信钓鱼活动（Proofpoint / Cloudmark 披露）**：伪装应用名 `Flash Player`（桌面图标伪装为 `YouTube`）；安装包 `Flash_Player.apk`；包名 `com.ltjkqj.erfycvar`、`com.ltrmht.nfzyqttg`（主入口 `com.ltjkqj.erfycvar.MainActivity`）；钓鱼域名示例 `https://vaccine-appointment.[已打码]`；恶意家族 `TangleBot`（与 `Medusa` 存在部分相似行为）；C2 服务端 `sock.godforgiveuss.live:20027`、`172.107.133.201:20027`（辅以 Telegram 频道隐蔽下发 C2 配置）；MD5：`5E176F2514481137618DB5592FD84D13`、`2F0693ADF07EB36220C04F1DE2385029`。
  * **2026 年关联在野变体样本（本地样本库归档）**：伪装应用名 `4K IPTV PRO`（界面盗用 Netflix、beIN SPORTS、EXXEN、BluTV、GAİN 商标，并预埋休眠别名 `MainActivityAlias` 显示为 `YouTube`）；包名 `com.jsfzhkdwok.iaitibsyurmnq`（Target SDK 28）；声明 16 项权限及组件能力，包括 `BIND_ACCESSIBILITY_SERVICE`（`AccessibilityControllerService`，支持读屏 `canRetrieveWindowContent=True`、手势 `canPerformGestures=True`、按键过滤与截图）、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS` 等；SHA-256：`58a72226f0599cb766e8f4c547c454e5bdda69ad70935f47c6fb988ea32ea1dd`；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TangleBot_58a72226f0599cb7.apk`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（借疫苗加强针与电网断电通知实施精准短信钓鱼）

* **行为序列与强迫交互**：
  1. 2021 年 9 月初，攻击者向美国与加拿大移动用户群发高度仿真的医疗通知短信，以 COVID-19 防疫规定及第 3 剂疫苗预约为诱饵，在短信中嵌入指向恶意着陆页的链接。
  2. 紧随其后的第二波活动中，攻击者将诱饵主题切换为潜在停电预警，定向投递给美国与加拿大各地水力发电厂（hydroelectric plants）的服务用户。
  3. 短信内的恶意链接带有设备环境判断逻辑，仅针对 Android 移动设备触发恶意下载载荷。
* **真实诱骗原话 / 界面文案**：

> **【2021 年疫苗预约钓鱼短信逐字原话（Proofpoint 披露截图）】**
> * `"You have received the appointment for the 3rd dose. For more information visit: https://vaccine-appointment.[redacted]"`（您已收到第 3 剂疫苗预约通知。如需了解更多信息，请访问：`https://vaccine-appointment.[已打码]`）
>
> **【原文转述话术】**
> * 2021 年首波短信伪装成正规医疗通知，向用户发送涉及 COVID-19 管控要求或第 3 剂疫苗预约详情的链接；后续波次则冒用供电/水电企业口吻发送潜在断电通知以制造紧迫感。

![阶段 1 实景（报告原图）：伪装新冠第 3 剂疫苗预约通知的 TangleBot 钓鱼短信截图](../../../../assets/report_screenshots/p1_perm/www-proofpoint-com-58252c4f86_4109a00f.png)

#### 阶段 2：诱导进入与下载侧载（伪造 Adobe Flash Player 过期更新与流媒体诱饵）

* **行为序列与强迫交互**：
  1. 当受害者点击短信中的恶意 URL 后，着陆网页弹出伪造提示，声称当前设备上的 Adobe Flash Player 版本已过旧，必须更新才能正常查看网页公告或媒体内容。尽管 Adobe 已于 2020 年 12 月 31 日停止支持 Flash Player，且自 2012 年起便不再支持任何移动设备，攻击者仍利用普通用户的认知盲区筛选掉警觉度高的访客，驱使剩余目标下载 `Flash_Player.apk`。
  2. 受害者在浏览器及系统提示下确认下载并允许安装来自未知来源的应用程序（Unknown Sources），将木马本体侧载至 Android 设备。
  3. 在 2026 年捕获的同家族在野变体（`4K IPTV PRO`，`com.jsfzhkdwok.iaitibsyurmnq`）中，诱饵形态进一步演变为免费全球流媒体观看应用（页内盗用 Netflix、beIN SPORTS、EXXEN、BluTV、GAİN 商标），启动后直接加载离线 HTML 引导页驱动用户走向系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（2021 年网页着陆页假更新提示）】**
> * 着陆网页向受害者提示设备上的 Adobe Flash Player 已过旧（out of date），必须立即下载并安装更新后方可显示页面内容。
>
> **【2026 年在野变体 `4K IPTV PRO` 离线引导页原文（意大利语 `assets/mfmoaphc.html`）】**
> * `"4K IP TV PRO"` / `"Trasmetti in streaming canali mondiali sul tuo telefono."`（在您的手机上流式观看全球频道。）
> * `"Per utilizzare questa applicazione, segui le istruzioni e clicca sul pulsante \"Continuare\", quindi attiva i servizi 4K IP TV PRO."`（要使用此应用，请按照说明点击“继续”按钮，然后启用 4K IPTV PRO 服务。）
> * `"1 Apri le impostazioni del tuo telefono"` / `"2 Seleziona Accessibilità---> App installate"` / `"3 Attiva 4K IPTV PRO"`（1 打开您的手机设置 / 2 选择“无障碍--->已安装的应用” / 3 激活 4K IPTV PRO）
>
> **【2026 年在野变体离线引导页原文（土耳其语 `assets/index.html`）】**
> * `"Video Oynatıcı Kapalı"`（视频播放器已关闭）
> * `"Ayarları açın"` / `"Erişilebilirlik kısmından \"İndirilen\" ya da \"Yüklenen\" kısmını açın."` / `"\"İnat Tv  Video Oynatıcısı\" seçeneğini aktif edin."`（打开设置 / 在无障碍部分打开“已下载”或“已安装”部分 / 激活“İnat Tv 视频播放器”选项）
> * 按钮文案：`"Video Oynaticisi Aktif Et"`（激活视频播放器）

![阶段 2 实景（本机实拍）：2026 年 TangleBot 在野变体 4K IPTV PRO 意大利语离线引导 WebView 页面](../../../../assets/samples/android/58a72226f059_raw_frame.png)

#### 阶段 3：端内强迫交互与连续九道弹窗骗取高危权限

* **行为序列与强迫交互**：
  1. 在 2021 年 TangleBot 样本的完整安装与激活流程中，Proofpoint 研究人员共统计到**不少于 9 个（no less than nine）连续交互对话框**，要求受害者逐一点击确认——涵盖允许未知来源应用安装、修改设备配置、通讯录读取、短信与通话权限、相机与麦克风录音录像、互联网访问、GPS 定位以及屏幕覆盖/无障碍控制权限。
  2. 在 2026 年 `4K IPTV PRO` 实测样本中，授权交互呈现高度防逃逸的跨窗诱导设计：
     - 土耳其语引导页 `assets/index.html` 对 `#updatePopup` 启用 `modal({backdrop: 'static', keyboard: false})` 禁用点击背景与返回键关闭，并在 `document.body` 上绑定全局点击监听触发 `window.Android.openAccessibility()`，使用户无论点击按钮还是页面任意空白处，都会被强制跳转至系统无障碍设置页（意大利语 `assets/mfmoaphc.html` 同样对整个 `.els` 容器绑定 `onclick="Android.openAccessibility();"`）。
     - 在真机动态测试中，入口 `MainActivity` 加载为 WebView（控件树呈现仅 1 个容器元素、文本密度为 0 的视觉按钮页），点击 `Continuare` 后跳转至系统无障碍列表页（`DOWNLOADED APPS` 中显示 `4K IPTV PRO (Off)`）。
     - 跳转后约 `+0.8s`，应用即在系统设置界面上方推送一条英语寻路通知横幅催促开启无障碍；至 `+2.0s` 时，连续叠加推送第二条完全相同的催权通知强化紧迫感。
     - 当用户点入服务详情页尝试开启开关时，系统弹出“完全控制设备”警告弹窗；若用户点击 `Deny` 拒绝并返回桌面，应用不再死循环拉起设置页，但顶部要求启用 `4K IPTV PRO` 的通知横幅持续常驻，诱导用户后续再次点入完成授权。
     - 一旦受害者授予无障碍与自启动/后台权限，木马可隐藏自身原入口并启用预先埋置、初始 `enabled="false"` 的 `MainActivityAlias`（桌面标签显示为 `YouTube`、图标为 `ic_launcher_second`）实现桌面伪装隐身。
* **真实诱骗原话 / 界面文案**：

> **【2026 年样本真机实测持续催权通知与系统警告弹窗原文】**
> * 顶部催权通知横幅（跳转后 `+0.8s` 与 `+2.0s` 双重推送）：`"Please activate 4K IPTV PRO from Settings->Accessibil.."`（请在“设置->无障碍”中激活 4K IPTV PRO）
> * 系统高危授权警告框：`"Allow 4K IPTV PRO to have full control of your device? Full control is appropriate for apps that help you with accessibility needs, but not for most apps. View and control screen / View and perform actions"`（是否允许 4K IPTV PRO 完全控制您的设备？完全控制适用于帮您满足无障碍需求的应用，但不适用于大多数应用。查看和控制屏幕 / 查看并执行操作）
>
> **【原文转述话术（2021 年九道授权弹窗）】**
> * 受害者从 APK 下载至完成全部部署的过程中，被连续呈现至少九个安装与权限授权对话框，诱导其依次放行未知来源安装、联系人、短信、通话记录、网络、相机、麦克风与 GPS 等关键权限。

![阶段 3 实景（本机实拍）：2026 年 TangleBot 变体真机 UTG 八帧交互轨迹（含全屏陷阱、双重通知催权、系统完全控制弹窗及拒权后常驻通知）](../../../../assets/samples/android/58a72226f059_utg_storyboard.png)

#### 阶段 4：窃密、全维度监控与金融生物特征收割

* **行为序列与强迫交互**：
  1. **隐蔽 C2 寻址与远控指令执行**：木马先访问预设的社交媒体消息页面（已观测样本使用 Telegram 频道内看似无意义的加密/隐蔽帖文），通过解析特定模式获取真实 C2 服务器地址（`sock.godforgiveuss.live:20027` / `172.107.133.201:20027`）。连通后可接收数十条远控指令，包括：通话与短信控制、键盘记录（Keylogging）、调出 Play Protect 设置页、HTML 注入、发送 USSD 消息、调节屏幕亮度、屏幕截图、获取运行中应用列表、移除设备管理器（Remove Admin）、摄像头拍摄、追踪系统设置、当前窗口幽灵模式（Current Window ghost）、麦克风录音、自动填充文本框、忽略电池优化、解除应用阻塞与剪贴板读取。
  2. **HTML 注入与凭据窃取**：木马监测已安装及前台运行的银行、金融应用，利用 HTML 注入在合法应用上方生成高度仿真的覆盖层登录页，直接窃取受害者的账户凭据。
  3. **RTSP 实时音频串流与语音生物特征伪造**：木马可按攻击者指定时段通过麦克风录音，并使用实时流传输协议（RTSP）将音频直接连续回传至受控服务器（不在本地落盘文件）。攻击者借此不仅能长期监听受害者，还可窃取用于金融机构身份核验的语音生物特征（voice biometrics）或训练深度伪造语音（Deepfake voice），再结合木马主动从受害者手机拨出外呼电话的能力，冒充受害者本人通过电话声纹验证或拨打欺诈电话。
  4. **GPS 定位追踪与短信蠕虫扩散**：木马持续上报设备 GPS 位置，用于按地理位置和语言精准投递后续钓鱼载荷、定位特定目标或识别安全研究人员与沙箱环境；同时借助短信控制能力向受害者通讯录及其他移动号码群发诱骗短信，实现在移动网络内的蠕虫式扩散。
  5. **终端防护处置**：Proofpoint 在该木马大规模传播前与 Google 协同，使 Google Play Protect 能够识别并自动清除伪装为 `Flash Player` 的恶意应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段覆盖层钓鱼页的具体界面文字，仅确认通过 HTML 注入生成与金融软件高度相似的伪造登录页面。

![阶段 4 关联实景（报告原图）：Google Play Protect 识别并清除假冒 Flash Player 样本的告警横幅](../../../../assets/report_screenshots/p1_perm/www-proofpoint-com-58252c4f86_2ce24dce.png)

---

### 真实样本静态逆向与代码对抗特征

* **2021 年 TangleBot 核心混淆与通信特征（Proofpoint 逆向披露）**：
  * **代码与字符串混淆**：采用隐藏 `.dex` 文件、模块化功能拆解、代码压缩（minified code）、大量冗余无用代码填充，以及基于数学运算的字符串解密例程（String decryption routine）掩盖真实逻辑与指令字面量。
  * **核心远控模块**：包含基于 Telegram 页面的隐蔽 C2 配置抓取（GET 请求解析）、RTSP 音频流传输模块、GPS 定位上报模块、HTML 覆盖层注入模块及外呼拨号模块。
* **2026 年关联实样静态对抗与界面陷阱特征（`58a72226f0599cb766e8f4c547c454e5bdda69ad70935f47c6fb988ea32ea1dd`）**：
  * **休眠图标别名与极简权限伪装**：`AndroidManifest.xml` 仅显式申请 `QUERY_ALL_PACKAGES` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 等极少数权限以降低安装期敏感权限告警，同时配置 `AccessibilityControllerService`（`excludeFromRecents=true`、`canRetrieveWindowContent=True`、`canPerformGestures=True`、按键过滤与截屏）；并预埋初始状态为 `enabled="false"` 的 `MainActivityAlias`（`android:label="@string/app_alias_name"` = `YouTube`，独立图标 `ic_launcher_second`）用于获权后动态换壳隐身。
  * **WebView 强模态任意点击陷阱**：`assets/index.html` 中对弹窗 `#updatePopup` 调用 `$('#updatePopup').modal({backdrop:'static', keyboard:false})` 锁死取消与返回路径，并挂载 `document.body.addEventListener('click', ... window.Android.openAccessibility())`；`assets/mfmoaphc.html` 则将整块引导容器 `.els` 绑定 `onclick="Android.openAccessibility();"`，且在真机视图树上呈现零文本密度特性（引导图与按钮均以静态图片/内嵌视觉元素呈现）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mobile Malware: TangleBot Untangled - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/mobile-malware-tanglebot-untangled)
  * [TangleBot: New Advanced SMS Malware Targets Mobile Users Across U.S. and Canada - Cloudmark](https://www.cloudmark.com/en/blog/malware/tanglebot-new-advanced-sms-malware-targets-mobile-users-across-us-and-canada-covid-19)
* **真实下载样本**：
  * SHA-256：`58a72226f0599cb766e8f4c547c454e5bdda69ad70935f47c6fb988ea32ea1dd`（2026 年在野变体 `4K IPTV PRO` / `com.jsfzhkdwok.iaitibsyurmnq`，MalwareBazaar 关联样本 `MB_029`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TangleBot_58a72226f0599cb7.apk`
