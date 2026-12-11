# [事件] MMRat搭建高仿官方应用商店与政务页面诱导侧载开启无障碍与MediaProjection趁手机闲置唤醒盗刷案

* **攻击类型**：高危权限诱导 · Android 银行木马（高仿应用商店侧载、`AccessibilityService` 无障碍服务滥用、`MediaProjection` 实时屏幕流窃取、节点遍历绕过 `FLAG_SECURE` 及闲置唤醒盗刷）
* **活跃时间与地区**：2023 年 6 月下旬首次被发现（2023-08 趋势科技披露），2025 年仍在持续迭代演化 · 主要针对东南亚移动用户（越南、泰国、印度尼西亚等） · 披露初期样本在 VirusTotal 上所有杀软检出率为零（fully undetected），2025 年仍持续以仿冒政务报税应用形式在野传播
* **涉事软件与样本**：
  * **恶意家族**：`MMRat`（Trend Micro 检测名 `AndroidOS_MMRat.HRX`）
  * **仿冒应用与包名**：早期主包名 `com.mm.user`，常伪装为政府机构应用或交友应用（如越南语仿冒应用 `"Liên Kết Thông Minh"`、泰国省级电力局 `"PEA"`）；2025 年本地实样包名 `org.djp.user`，桌面名与系统无障碍服务名均伪装为印尼税务局 DJP 官方报税应用 `"M-Pajak"`
  * **C2 与通信架构**：单台服务器复用三个端口承担不同职责——`8080`（HTTP 数据外传）、`8554`（RTSP 实时视频流传输）、`8887`（基于 Netty 与 Protobuf 定制的双向 C2 指令通道）
  * **高危权限与系统能力**：`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection` API（`createScreenCaptureIntent`、`foregroundServiceType="mediaProjection"`）、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`
  * **关联本地实样**：`MMRat`（`org.djp.user` / `M-Pajak`，未加壳，含 2 个 DEX 共 14,564,364 字节，APK 体积 11,177,467 字节，Manifest 声明 35 项权限）SHA-256：`c2633119bf26657d6969beba6d21c2269c172b360336b76e64a7e3ae5e5b76c5`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（高仿多语种官方应用商店与政务落地页）

* **行为序列与强迫交互**：
  1. 攻击者搭建一批风格高度一致的钓鱼网站，视觉布局高仿官方应用商店详情页（带有 `4.9` 高分、`#1` 排名、`18+` 分级、虚假评分分布条及 `19k` 评分人数），仅根据目标受害地区切换语言与品牌身份。
  2. 在面向越南用户的页面中伪装为 `"Liên Kết Thông Minh"`；在面向泰国用户的页面中冒充泰国省级电力局（Provincial Electricity Authority，`PEA`）官方应用。
  3. 下载按钮下方紧跟蓝底「安装提示（Appie instellation tips）」卡片，分步指示用户点击放行或前往系统设置完成安装（泰语版甚至直接混用描述文件安装步骤话术），诱导受害者主动完成非官方渠道侧载。
* **真实诱骗原话 / 界面文案**：

> **【高仿越南语应用商店页面文案（报告实景截图 `mmrat-1a.png`）】**
> * `"Liên Kết Thông Minh"`（智能连接）
> * `"Tải về"`（下载）
> * `"Appie instellation tips"`（Appie 安装提示〔原文含拼写错误〕）
> * `"1. Tối ưu hóa chi tiết và mở ứng dụng mượt mà hơn"`（1. 优化细节并更流畅地打开应用）
> * `"2. Giao diện mới, trải nghiệm người dùng tốt hơn."`（2. 全新界面，更好的用户体验。）
>
> **【高仿泰国省级电力局 PEA 应用商店页面文案（报告实景截图 `mmrat-1b.png`）】**
> * `"PEA"`
> * `"ดาวน์โหลด"`（下载）
> * `"เคล็ดลับการติดตั้ง Appie"`（Appie 安装提示）
> * `"1. คลิก Allow เพื่อกลับสู่เดสก์ท็อปหลังจากติดตั้งฟรี"`（1. 免费安装后点击 Allow 返回桌面）
> * `"2. คลิก Mobile Settings >> General >> Describe file >> แล้วติดตั้ง!"`（2. 点击 Mobile Settings >> General >> Describe file >> 然后安装！）

![阶段 1 实景（报告原图）：MMRat 仿冒越南语官方应用商店页面与蓝底安装提示框](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-8ba174315e_5f5c4901.png)

![阶段 1 实景（报告原图）：MMRat 仿冒泰国省级电力局 PEA 应用商店页面与分步安装提示](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-8ba174315e_1f5629a3.png)

#### 阶段 2：诱导下载、侧载安装与 1×1 像素隐蔽保活

* **行为序列与强迫交互**：
  1. 受害者按照假冒应用商店页面中的「安装秘诀」点击下载并侧载安装 `MMRat` APK（如早期 `com.mm.user` 或 2025 年仿冒印尼税务局 `M-Pajak` 的 `org.djp.user`）。
  2. 安装后木马立即注册系统广播接收器，监听开关机、亮息屏及设备重启等系统事件；一旦触发系统事件，木马即拉起一个位于屏幕左上角、尺寸仅 **1×1 像素的透明不可见 Activity（`OnePixelActivity`）** 维持进程长期驻留。
  3. 在 2025 年实测 `M-Pajak`（`org.djp.user`）样本中，攻击者进一步将权限申请与每 3 秒执行一次的循环催权任务藏入该 1×1 像素不可见 `OnePixelActivity` 中，使受害者完全看不到权限引导弹窗背后的恶意宿主界面；此外木马支持接收服务端 `APP_OPT` 指令随时隐藏或恢复桌面图标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段以假商店引导安装后的系统侧载流转及 1×1 像素不可见保活为主）。

#### 阶段 3：端内政务钓鱼诱导、开启无障碍服务与自动代点授权

* **行为序列与强迫交互**：
  1. 受害者打开伪装的政府或交友应用后，程序立即通过 `WebView` 加载并渲染高度逼真的政务钓鱼网站或登录界面以消除怀疑。在 2025 年 `M-Pajak` 本地实样（`org.djp.user`）中，首屏展示高仿印尼税务局 DJP 的登录页收集受害者手机号码与登录密码，提交后跳转至 `WebViewActivity` 展示「打开并验证账户状态 / 确认账户」诱导开关页面，串联权限申请流程。
  2. 程序随后引导受害者开启 **Android 无障碍服务（`AccessibilityService`）**。在 `M-Pajak` 实样中，系统无障碍列表内的服务名称同样伪装为 `"M-Pajak"` 且故意将 `android:description` 留空，不向受害者披露任何用途说明；同时将无障碍服务与 `foregroundServiceType="mediaProjection"` 混用。
  3. 一旦无障碍权限被授予，木马立即与 C2 服务器建立连接，并在后台主动触发 `READ_CONTACTS` 以及由 `DisplayActivity` 调用 `createScreenCaptureIntent()` 弹出的 `MediaProjection` 屏幕录制系统确认框；随后利用无障碍自动化逻辑在屏幕上检索 `"ok"` 等确认关键词，自动模拟点击确认按钮，无需用户手动干预即自行完成各项高危权限审批。
* **真实诱骗原话 / 界面文案**：

> **【仿冒印尼税务局 M-Pajak 登录与验证界面文案（本地实样 `org.djp.user` / `c2633119` 真机实拍）】**
> * `"Selamat datang di M-pajak"`（直译：欢迎来到 M-pajak）
> * `"Setelah Anda sudah memiliki akun, login akan terus menjalankan akun online DJP yang telah diaktifkan"`（直译：当您已有账户时，登录将继续运行已激活的 DJP 在线账户）
> * `"Daftar masuk"`（直译：登录）
> * `"Silakan masukkan nomor ponsel Anda"`（直译：请输入您的手机号码）
> * `"Silakan masukkan sandi anda"`（直译：请输入您的密码）
> * `"Klik untuk membuka dan memverifikasi status akun anda"`（直译：点击打开并验证您的账户状态）
> * `"Klik untuk mengkonfirmasi akun anda"`（直译：点击确认您的账户）

![阶段 3 实景（本机实拍）：MMRat 实样 org.djp.user 仿冒印尼税务局 M-Pajak 登录页及 WebView 账户验证诱导链路](../../../../assets/samples/android/c2633119bf26_utg_storyboard.png)

#### 阶段 4：全量键盘/锁屏窃取、绕过 `FLAG_SECURE` 与闲置唤醒盗刷及自卸载

* **行为序列与强迫交互**：
  1. **定时采集设备画像与个人数据**：木马启动每秒触发一次的定时器（配合 60 秒循环计数器），周期性采集网络信号强度与类型、屏幕锁屏状态与当前前台应用/Activity、电池状态、通讯录及已安装应用列表，通过 HTTP `8080` 端口及 Protobuf 通道回传，用于研判受害者地域与所持银行应用是否符合目标条件。
  2. **全局键击与锁屏图案窃取**：不同于仅针对特定银行界面记录的木马，MMRat 利用无障碍服务记录用户在所有应用内的输入与操作（封装为含 `packageName`、`className`、`content` 的 `LogInfo` 结构并通过 `OPERATIONAL_LOG` 上报）；当检测到用户解锁设备时，专门捕获其**锁屏图案（Lock Screen Pattern）**或解锁凭据并上传至 C2。
  3. **双路实时画面监视（RTSP 录屏 + 绕过 `FLAG_SECURE` 的节点终端重建）**：
     * 收到 `MEDIA_STREAM` 指令后，通过集成开源框架 `rtmp-rtsp-stream-client-java` 启动 `DisplayActivity`，调用 `MediaProjection` API 录制屏幕或摄像头画面并调用 `startStream` 经 `8554` 端口以 RTSP 实时推流至攻击者服务器（可配合 `MICROPHONE` 指令开启麦克风收音）；若连续 30 秒未收到服务端指令则自动停止推流。
     * 为对抗银行应用设置的 `FLAG_SECURE` 防截屏/防录屏标志，MMRat 同时实现了一套名为「用户终端状态（`USER_TERMINAL_STATE` / `LAYOUT_READER`）」的机制：每秒通过无障碍服务递归遍历 `windows` 窗口树中全部子节点文本与界面结构，依托高性能 Netty + Protobuf 通道实时回传，在服务端以纯文本终端形式还原当前屏幕状态及可操作控件。
  4. **趁机主闲置远程唤醒解锁盗刷**：当监测到受害者手机处于无人使用的闲置状态时，攻击者远程下发 `WAKE_UP_DEVICE` 指令模拟双击屏幕唤醒设备，再通过 `UNLOCK_SCREEN` 自动输入事先窃取的锁屏图案/密码解锁屏幕；随后可配合 `OPEN_BLACK_MASK` 控制遮罩显隐，调用 `TOUCH`、`ACCESSIBLE_GLOBAL`、`INPUT_TEXT`、`INPUT_PASSWORD`（报告指出专门用于输入微信与支付宝密码）及 `CLICK_TEXT` 等指令在受害机上远程完成银行转账与盗刷。
  5. **自动卸载毁证**：资金转移完成后，C2 下发 `UNINSTALL_APP` 指令触发木马从系统中自动卸载自身，抹除本地作案痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗话术（此阶段主要利用设备闲置期在后台远程唤醒、解锁及自动操作盗刷，并在结束后自我卸载）。

![阶段 4 实景（报告原图）：MMRat 完整攻击链路时序图（安装、无障碍/录屏授权、C2 通信、闲置远程唤醒解锁盗刷、自卸载）](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-8ba174315e_4b579be7.png)

---

### 真实样本静态逆向与代码对抗特征

1. **三端口分离架构与 Netty + Protobuf 定制协议**：
   * 同一攻击服务器按职能划分三个独立端口：`8080/HTTP`（静态资产与信息外传）、`8554/RTSP`（`rtmp-rtsp-stream-client-java` 实时视频流）、`8887/Customized`（基于 Netty 与 Protobuf 序列化构建的双向实时控制信道）。
   * 协议外层采用枚举字段 `PackType` 标识指令类型，内层利用 Protobuf 的 `oneof` 关键字封装对应载荷；键盘与行为记录序列化结构如下：
```protobuf
message LogInfo {
  string packageName = 1;
  string className = 2;
  string content = 3;
}
```
2. **完整 C2 双向指令集（Trend Micro 逆向还原）**：
   * **服务端下发指令（Server → Client）**：`TOUCH`（执行手势）、`ACCESSIBLE_GLOBAL`（无障碍全局动作）、`INPUT_TEXT`（向聚焦节点输入文本）、`LAYOUT_SHOW`（启停“用户终端状态”窗口节点回传）、`UNLOCK_SCREEN`（用窃得凭据解锁屏幕）、`INPUT_PASSWORD`（输入微信/支付宝密码）、`CLICK_TEXT`（点击指定节点）、`OPEN_BLACK_MASK`（控制遮罩视图显隐）、`MEDIA_STREAM`（启动屏幕或摄像头推流）、`MICROPHONE`（录屏时控制麦克风状态）、`UNINSTALL_APP`（自卸载）、`WAKE_UP_DEVICE`（唤醒设备）、`APP_OPT`（显示/隐藏桌面图标）。
   * **客户端上报与通用指令**：`USER_TERMINAL_STATE`（上报用户终端窗口状态）、`OPERATIONAL_LOG`（上传键击与操作日志）、`LAYOUT_READER`（上传遍历转储的窗口节点信息）、`PING` / `PONG`（心跳保活），以及 `LOGIN_ADMIN`、`REQUEST_PERMISSION`。
3. **2025 实样 `org.djp.user`（`M-Pajak`，SHA-256 `c2633119bf26657d6969beba6d21c2269c172b360336b76e64a7e3ae5e5b76c5`）静动态实测特征**：
   * 未加壳标准 APK，含 2 个 DEX（共 14,564,364 字节），Manifest 声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`，并内嵌 1 份 HTML/JS 资产。
   * 将权限申请与 3 秒循环催权嵌入左上角 `1×1` 像素不可见 `OnePixelActivity`，并将无障碍服务与 `foregroundServiceType="mediaProjection"` 混用，配合云控关键词实现系统设置页自动点击与防撤权驻留。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MMRat Carries Out Bank Fraud Via Fake App Stores - Trend Micro Research](https://www.trendmicro.com/en_us/research/23/h/mmrat-carries-out-bank-fraud-via-fake-app-stores.html)
* **真实下载样本**：
  * `MMRat`（`org.djp.user` / `M-Pajak`）：SHA-256 `c2633119bf26657d6969beba6d21c2269c172b360336b76e64a7e3ae5e5b76c5` | 本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MMRat_c2633119bf26657d.apk`
