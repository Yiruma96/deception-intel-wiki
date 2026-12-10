# [事件] CYFIRMA剖析俄罗斯TaxiSpy银行远控木马（2026-03）：Firebase指令驱动无障碍与MediaProjection实时VNC控屏链

* **攻击类型**：仿冒本地出行服务侧载、默认短信应用独占、无障碍服务输入捕获与手势注入、`MediaProjection` 实时 VNC 控屏及 Native 层混淆银行木马
* **活跃时间与地区**：2026-03-06（报告发布日期） · 俄罗斯（针对俄罗斯金融生态与俄语用户；内置加密目标包名清单涵盖 33 个银行应用、14 个电商平台、9 个政务应用与 6 个加密货币钱包，报告未披露具体感染数量或涉案金额）
* **涉事软件与样本**：
  * **恶意家族与伪装样本**：`TaxiSpy RAT`（样本 `RuTaxi APK`，内嵌 WebView 指向 `https://taxi.ru`）
  * **样本包名**：`ru.y34tuy.t8595`（RAT 构建套件随机生成）
  * **样本 SHA-256**：`67d5d8283346f850eb560f10424ea5a9ccdca5e6769fbbbf659a3e308987cafd`
  * **原生动态库**：`libsysruntime.so` / `sysruntime.so`（支持 `arm64-v8a`、`armeabi-v7a`、`x86_64`）
  * **C2 与跟踪标识**：HTTP POST/WebSocket C2 `http://193.233.112[.]229`；Worker Key / Campaign ID `9bc096a5f4ec7ba133d743cbaf4b8a2e`；内嵌 Firebase 凭据（含 API Key `AIzaSyAjWqYjz1VbRByhLX8Mu0sXeh6FzIko90`、Project ID、App ID、Storage Bucket 与 Sender ID）
  * **高危权限**：默认短信应用角色接管、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection` 录屏、设备管理器、短信读写与发送、通话记录、通讯录、手机状态、定位、悬浮窗、已安装应用查询、开机自启（含锁屏前）、精确闹钟与电池优化豁免

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒本地出行服务引流与桌面隐藏启动

* **行为序列与强迫交互**：
  1. 攻击者通过社工钓鱼与本地化分发渠道向俄语用户投递由 RAT 套件自动构建的 `RuTaxi APK`（随机包名 `ru.y34tuy.t8595`），利用本地服务信任背书诱骗侧载安装。
  2. 样本在 `AndroidManifest.xml` 中故意将 `LAUNCHER` 类别替换为 `INFO` 类别，安装后桌面启动器不生成可见图标；运行时尝试通过 WebView 加载 `https://taxi.ru` 作为表面伪装（报告测试时该域名与 C2 服务器均已无响应）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术，仅记录样本内嵌 `https://taxi.ru` 作为俄语本地出行应用伪装载体。

#### 阶段 2：首屏请求默认短信应用接管并叠加无障碍与多维持久化权限

* **行为序列与强迫交互**：
  1. 应用启动后立即调用官方系统弹窗请求将自身设为设备默认短信应用（Default SMS App）。一旦用户授予该角色，Android 会自动放行通知、相机、文件访问、短信、电话与麦克风等大多数运行时权限而不再逐一弹窗，使木马获得读取、发送、压制通知与静默删除短信的完整权限。
  2. 同时木马申请并滥用无障碍服务权限以捕获屏幕操作、记录按键并阻挠后续移除；配合电池优化豁免、Wake Lock、开机自启接收器（含解锁前启动）、常驻前台服务、精确闹钟、后台调度作业及电源/屏幕解锁/网络状态变化监听，构建多层防杀持久化架构。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出样本在启动时弹出系统默认短信应用切换确认框诱导授权（未记录应用内自定义欺骗弹窗文字）。

#### 阶段 3：设备指纹画像、解密目标金融清单与全量敏感数据外传

* **行为序列与强迫交互**：
  1. 木马采集设备型号、系统版本、本机号码、SIM 卡数量及各卡槽运营商/号码等元数据，同时遍历全部已安装应用（名称、包名、版本、是否系统应用），利用函数 `INJG_.A213()` 在运行时以自定义 XOR 密钥解密内置 `HashSet` 清单，精准筛选设备上安装的 33 个俄罗斯银行 App、14 个电商平台、9 个政务应用与 6 个加密货币钱包。
  2. 函数 `A12()` 将初始化设备画像经 HTTP POST 发送至 `/api/v1/sync/init`，并分接口持续向 C2 同步应用列表（`/api/v1/sync/backup/apps`）、全量短信收发记录（`/api/v1/sync/backup/messages`）、通讯录（`/api/v1/sync/backup/contacts`）、通话记录（`/api/v1/sync/backup/calls`）与剪贴板（`/api/v1/sync/backup/clipboard`）。
  3. 监听 `NOTIFICATION_RECEIVED` 广播提取来源包名、标题与正文，并用正则表达式匹配捕获通知中的 OTP 发往 `/api/v1/sync/notification`；同时识别系统或厂商锁屏界面，窃取锁屏 PIN 并写入本地 `SharedPreferences`（`lock_password`、`last_captured_pin` 及时间戳），还将跨应用按键记录组装为 JSON 实时外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默执行）。

#### 阶段 4：Firebase 远控唤醒与 WebSocket 类 VNC 实时控屏盗刷

* **行为序列与强迫交互**：
  1. 当接收到包含 `"command"` 字段的 Firebase 推送消息时，木马提取 `cmd` 参数与负载数据并封装为系统级广播 `PUSH_COMMAND`（报告指出当前样本尚未实现对应接收器，推测预留用于后续扩展或伴随组件）。
  2. 木马联合调用无障碍服务与 `MediaProjection` API，通过 WebSocket 建立低延迟类 VNC 实时控屏会话，攻击者可实时查看锁屏与银行应用画面并远程注入点击与输入，配合静默短信外发与 OTP 拦截完成绕过 2FA 的金融资金盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Native 层核心配置隐匿与非线性 XOR 解密**：
  * 核心配置移入 `/lib` 下的多架构原生库 `sysruntime.so`（导出 `getBotId`、`getServerListNative`、`getWebviewUrlNative`、`getWorkerKeyNative` 及 Firebase 凭据获取函数）。
  * `getServerListNative` 采用非线性内存访问模式（`base_address - (24 * floor(counter/24))`）结合初始值 `47`、步长 `91`（隐式 32 位整数溢出）的滚动 XOR 算法与 `.rodata` 中 22 字节密钥（`data_409a80`）解密出 C2 `http://193.233.112[.]229`；另以 8 字节密钥（`byte_9AB8`）与步长 `55` 的滚动 XOR 解密出 Firebase API Key `AIzaSyAjWqYjz1VbRByhLX8Mu0sXeh6FzIko90`。
  * `https://taxi.ru`、Bot ID 与 Worker Key `9bc096a5f4ec7ba133d743cbaf4b8a2e`（偏移 `0x9950`）明文存于 `.rodata`；Worker Key 用于多操作员共享同一 C2 时隔离各自受害者数据。
* **目标应用清单运行时解密与双通道 C2**：
  * Java 层 `INJG_.A213()` 使用 8 字节数组 `{58, 127, -78, 29, -23, 84, -56, 107}` 解密加密包名表识别高价值金融与加密资产目标；桌面图标通过 Manifest 将 `LAUNCHER` 改为 `INFO` 隐藏；C2 同时结合 HTTP POST `/api/v1/sync/*`、WebSocket VNC 流与 Firebase 推送命令维持控制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analysis of TaxiSpy RAT - Russian Banking - Focused Android Malware with Full Remote Control - CYFIRMA](https://www.cyfirma.com/research/taxispy-rat-analysis-of-taxispy-rat-russian-banking-focused-android-malware-with-full-remote-control)
* [CYFIRMA Weekly Intelligence Report (March 2026): Android Malware Immediately Requesting Default SMS Handler & Abusing Accessibility to Hinder Removal](https://www.cyfirma.com/news/weekly-intelligence-report-05-march-2026)
