# [事件] BlankBot安卓银行木马伪装实用工具诱导开启无障碍与MediaProjection录屏投射黑屏遮罩盗刷案

* **攻击类型**：移动银行木马与端上欺诈（Android Banking Trojan / On-Device Fraud，ODF）— 伪装实用工具诱导开启无障碍服务（`AccessibilityService`）、借助会话式包安装器绕过 Android 13+ 受限设置、黑屏假更新遮罩静默自批 `MediaProjection` 录屏等权限、自定义虚拟键盘（`InputMethodService`）与动态覆盖层窃密及 HVNC 远程手势盗刷
* **活跃时间与地区**：2024 年 6 月底出现首批样本，Intel 471 于 2024 年 7 月 24 日发现并命名，2024 年 8 月 1 日公开发布分析报告 · 主要针对土耳其（Turkish）Android 用户，同时具备扩展至欧洲及其他国家金融机构的潜力；报告披露 9 个样本 SHA-256 哈希与 2 个控制服务器 IP，披露时在 VirusTotal 上绝大多数样本几乎未被主流杀毒软件检出
* **涉事软件与样本**：
  * **伪装载体**：仿冒常见实用工具（utility applications）的恶意 Android APK（样本尚处于持续开发与代码变体迭代阶段，暂未硬编码特定金融机构名单，但支持按 C2 指令动态定制银行覆盖层；研究人员在模拟 C2 测试中复现了携带 ING 银行标识与界面文案的定制覆盖层）
  * **恶意家族**：BlankBot
  * **控制服务器（C2）**：`79.133.41.52`、`185.255.92.185`（初始以 HTTP `GET` 请求报活，随后切换至 TCP `8080` 端口 WebSocket 长连接）
  * **高危权限与敏感 API**：`BIND_ACCESSIBILITY_SERVICE`（无障碍服务）、`MediaProjection` 与 `MediaRecorder`（屏幕录制与连续 JPEG 截屏）、`InputMethodService`（自定义虚拟键盘拦截击键）、设备管理器权限（Device Administrator，由指令 `12` 触发）、第三方来源应用安装权限（Android 13+ 会话式包安装器绕过受限设置）、系统悬浮窗/覆盖层权限、SMS 读取/发送/删除、通讯录读取、`BOOT_COMPLETED` 开机自启广播接收器
  * **涉案样本 SHA-256（9 个）**：
    * `7d5b6bcc9b93aedc540e76059ee27841a96acb9ea74a51545dfef18b0fcf5b57`
    * `6fc672288e68146930b86c7a3d490f551c8d7a7e8ba3229d64a6280118095bea`
    * `ad9044d9762453e2813be8ab96b9011efb2f42ab72a0cb26d7f98b9bd1d65965`
    * `b4b4b195e14e9fda5a6d890ddb57f93ef81d6d9a976078354450ee45d18c89e3`
    * `8d6ca64e4c3c19587405e19d53d0e2f4d52b77f927621d4178a3f7c2bf50c2ea`
    * `d163cc15a39fb36391bd67f6eaada6691f0c7bc75fc80282a4a258244163e12a`
    * `6681b0613fc6d5a3e1132f7499380eb9db52b03ab429f0c2109a641c9a2ea4d3`
    * `11751c6aa3e5c44c92765876bc9cd46da90f466b9924b9b1993fa1c91157681d`
    * `fc5099e5be818f8268327aaf190cd07b4b4ebb04e9d63eefa5a04ea504f93d62`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装分发与侧载安装（会话式包安装器绕过 Android 13+ 受限设置）

* **行为序列与强迫交互**：
  1. 攻击者将 BlankBot 打包为仿冒常见实用工具图标的恶意 APK，面向土耳其等地区 Android 用户分发并诱导侧载安装。
  2. 当样本安装于 Android 13 及以上版本设备时，为规避系统「受限设置」（Restricted Settings）对侧载应用开启无障碍服务的限制，BlankBot 实施基于会话的包安装器（session-based package installer）流程：先诱导受害者开启允许从第三方来源安装应用的权限，随后从应用 `assets` 目录中读取未加密存储的二级 APK 载荷并完成安装。
  3. 恶意应用安装就绪后，主动隐藏其在设备应用启动器（launcher）中的桌面图标，降低用户察觉与手动卸载的概率。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（第三方安装诱导）】**
> * 在 Android 13 及更高版本设备的安装阶段，投放程序向受害者提示并要求允许从第三方来源安装应用程序，以触发会话式包安装器落地 `assets` 中的无障碍载体包。

#### 阶段 2：首屏诱导开启无障碍权限与黑屏假更新自批权限

* **行为序列与强迫交互**：
  1. 恶意应用启动后即刻向受害者弹出引导说明文案，以「应用正常运行必需无障碍权限」为借口诱导用户跳转系统设置开启无障碍服务。
  2. 随后样本向控制服务器发起 HTTP `GET` 请求，在 HTTP 请求头（Headers）中回传感染设备的电量、屏幕尺寸、设备型号、制造商及操作系统版本等指纹信息，并正式切换至 `8080` 端口建立 WebSocket 长连接信道。
  3. 一旦受害者授予无障碍服务权限，BlankBot 立即在前台向用户展示一块伪装「正在更新」的黑色遮罩屏幕（black screen）以掩盖视线，同时在后台利用无障碍服务自动点击放行全部所需高危权限（含 `MediaProjection` 录屏授权与后续按指令申请的设备管理器权限等）。
* **真实诱骗原话 / 界面文案**：

> **【启动页无障碍授权诱导文案】**
> * `"Welcome! App needs Accessibility permission to run properly. Please give accessibility permission!"`（欢迎！应用需要无障碍权限才能正常运行。请授予无障碍权限！）
>
> **【原文转述话术（假更新黑屏遮罩）】**
> * 取得无障碍权限后，屏幕前端显示黑屏界面并提示应用「正在更新」（indicating that the app is updating），掩护后台静默完成全部高危权限自批。

#### 阶段 3：录屏、自定义键盘截获与动态银行卡/锁屏图案覆盖层窃密

* **行为序列与强迫交互**：
  1. 依托无障碍服务，BlankBot 持续记录设备屏幕上出现的一切内容、已使用应用列表、系统通知、用户输入文本、短信（SMS）内容以及用户在剪贴板复制粘贴的敏感信息（同时支持响应 C2 指令向剪贴板写入数据）。
  2. 木马调用 Android `MediaProjection` 与 `MediaRecorder` API 实施屏幕录制与截图：一方面将录屏视频保存为内部存储中的 MP4 文件；另一方面按指定屏幕宽高、图像格式与最大采集张数截取 JPEG 图像，经 Base64 编码后回传远程服务器。
  3. 与多数仅依赖无障碍的木马不同，BlankBot 额外通过 Android `InputMethodService` 类实现了一套自定义虚拟键盘，直接截获用户在键盘上敲击的按键并回传给控制端。
  4. 收到 C2 下发的覆盖层指令（指令 `11`、`22`、`27`）后，木马调用开源模板库动态生成并弹出定制覆盖层，向受害者索取网银登录凭据、个人敏感信息、支付卡数据或设备锁屏图案；Intel 471 在模拟控制端测试中，通过下发指令成功渲染出带有 ING 银行标志与配套界面的三类定制钓鱼视图并实时回传用户输入。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（动态定制覆盖层）】**
> * 受控端依据 C2 下发的指令与模板参数，动态展示仿冒目标金融机构（如测试复现中的 ING 银行标识与 UI 文本元素）的登录验证、支付卡信息录入或锁屏图案绘制覆盖层，诱导受害者输入并实时回传。

#### 阶段 4：HVNC 穿透 `FLAG_SECURE` 与远程手势端上盗刷（ODF）

* **行为序列与强迫交互**：
  1. 若目标银行或支付应用启用了 `FLAG_SECURE` 安全标志以禁止常规截屏与录屏，控制端可下发指令 `3` 启动隐藏虚拟网络（HVNC）模块，滥用无障碍服务直接抓取并回传前台界面的 UI 元素布局树。
  2. 攻击者结合实时屏幕回传或 HVNC 布局信息，通过 WebSocket 下发指令 `18` 唤醒设备屏幕、指令 `26` 拉起目标金融应用，并下发指令 `2` 执行点击或滑动等远程手势操作，直接在受害者本机已认证会话内完成端上欺诈（ODF）转账。
  3. 同步配合指令 `13` 收集短信、指令 `16` 发送指定短信与指令 `24` 删除指定短信，窃取并清理银行一次性验证码及交易提醒通知，防止受害者事后察觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：持久化驻留与防卸载对抗

* **行为序列与强迫交互**：
  1. BlankBot 注册 `BOOT_COMPLETED` 广播接收器，确保设备重启后自动恢复运行。
  2. 安装后执行反模拟器（anti-emulation）环境检测；确认为真实物理设备后，滥用无障碍服务持续监听所有设备事件与屏幕上出现的特定敏感关键词，一旦检测到用户尝试打开系统设置（Settings）或杀毒安全软件，即通过事件拦截阻止用户撤销无障碍权限或卸载恶意应用。
  3. 当攻击流程结束需要毁迹时，控制端可下发指令 `25` 触发卸载自身应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键实现组件与第三方开源库复用**：
  * **无障碍与自批权限**：滥用 `BIND_ACCESSIBILITY_SERVICE` 监听界面事件、窃取文本/通知/剪贴板/SMS、在黑屏假更新期间自动点击授权，并针对系统设置与安全软件界面中的特定文本关键词执行返回/拦截，防止应用被移除。
  * **Android 13+ 受限设置绕过**：使用基于会话的包安装器（session-based package installer），引导用户允许第三方来源安装后，从 `assets` 目录加载未加密存储的 APK 文件。
  * **自定义虚拟键盘**：继承实现 Android `InputMethodService` 类捕获底层按键并回传 C2。
  * **屏幕捕获双机制**：利用 `MediaProjection`（保存本地 MP4 视频，不同变体实现仍在演进中）与 `MediaRecorder`（按设备宽高参数截取 JPEG 并 Base64 编码上传）。
  * **开源覆盖层组件**：直接集成两套 GitHub 开源库构造钓鱼视图——`https://github.com/10bis/CompactCreditInput`（构建支付卡采集视图、自动校验卡号合法性并按卡号自动切换卡组织 Logo）与 `https://github.com/l7naive/pattern-lock`（构建 Pattern Locker View 窃取设备锁屏图案）。
  * **反分析与混淆特征**：早期样本包含调试日志且代码实现存在多种开发变体；近期样本已引入局部代码混淆（obfuscation）并填充大量垃圾代码（junk code）以延缓逆向分析。
* **C2 通信与完整指令集（TCP 8080 端口 WebSocket）**：
  * 初始请求以 HTTP `GET` 请求头携带电量、屏幕分辨率、机型、厂商与 OS 版本信息报活，随后升级为 WebSocket 协议收发控制指令：

| 指令 ID | 功能说明 |
| :--- | :--- |
| `-3` | 停止 HVNC 模块（Stop HVNC module） |
| `-1` | 停止屏幕录制（Stop screen recording） |
| `1` | 启动屏幕录制（Start screen recording） |
| `2` | 执行远程手势（Perform a gesture，点击/滑动） |
| `3` | 启动 HVNC 模块（Start HVNC module，应对 `FLAG_SECURE` 界面） |
| `11` | 创建带消息文本的覆盖层（Create an overlay with message） |
| `12` | 请求高危权限或修改设备设置（包含请求设备管理器权限） |
| `13` | 收集设备 SMS 短信（Collect SMS text） |
| `15` | 收集设备通讯录（Collect contacts） |
| `16` | 向指定号码发送短信（Send text message） |
| `18` | 唤醒设备屏幕（Wake up device） |
| `20` | 收集已安装应用列表（Collect installed applications） |
| `22` | 创建含输入框或图案锁的覆盖层（Create an overlay with edit text or pattern） |
| `24` | 删除指定 SMS 短信（Delete an SMS text） |
| `25` | 卸载应用程序（Uninstall an application） |
| `26` | 启动指定应用程序（Launch an application） |
| `27` | 创建支付卡数据采集覆盖层（Create an overlay for payment card data） |

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BlankBot - a new Android banking trojan with screen recording, keylogging and remote control capabilities | Intel 471](https://www.intel471.com/blog/blankbot-a-new-android-banking-trojan-with-screen-recording-keylogging-and-remote-control-capabilities)
  * [New BlankBot Android Trojan Can Steal User Data - SecurityWeek](https://www.securityweek.com/new-blankbot-android-trojan-can-steal-user-data)
* [BlankBot: A New Android Banking Trojan Cannot Evade on Device Machine Learning Protection - Zimperium](https://zimperium.com/blog/blankbot_new_android_banking_trojan)
