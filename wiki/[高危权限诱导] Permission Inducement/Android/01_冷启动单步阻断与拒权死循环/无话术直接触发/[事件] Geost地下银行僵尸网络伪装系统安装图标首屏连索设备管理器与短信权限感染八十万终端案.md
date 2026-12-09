# [事件] Geost地下银行僵尸网络伪装系统安装图标首屏连索设备管理器与短信权限感染八十万终端案

* **攻击类型**：高危权限诱导 · 非官方随机域名站点侧载伪装应用 + 首屏强索设备管理器与短信权限 + 授权后关闭窗口隐藏图标制造“已删除”假象 + 银行短信窃密与远程锁屏僵尸网络（Android 银行木马）
* **活跃时间与地区**：2018 年年中被研究者在分析 HtBot 非法代理流量时因攻击者运维安全（OpSec）失误意外发现，2019 年 10 月在 Virus Bulletin（VB2019）首次公开，2020 年 3 月 Trend Micro 发布深度逆向剖析 · 主要针对**俄罗斯**民众及俄罗斯银行（13 个 C2 IP 分布于 6 个国家） · **定量规模**：累计感染逾 **800,000** 名俄罗斯受害者；投递超过 **200** 款恶意 APK 伪装数十类应用；利用 DGA 算法生成数百个恶意域名与至少 **13** 个 C2 IP；可接触受害者银行账户内数百万欧元资金，并能直接对接俄罗斯前五大银行开展转账操作
* **涉事软件与样本**：
  * **恶意家族**：`Geost`（Trend Micro 检出名为 `AndroidOS_Fobus.AXM`）
  * **伪装应用名称与图标**：Trend Micro 深度逆向样本的应用名称为俄语 `"установка"`（意为“安装 / 设置”），采用仿冒 Google Play 徽标的图标（启动授权后图标从桌面消失）；整体僵尸网络共计打包逾 200 款 APK 伪装数十种热门或系统应用
  * **C2 与默认载荷服务器**：采用随机字符串生成的 DGA 域名与至少 13 个 C2 IP；指令 `#check_apps` 内置默认服务器 `hxxp://fwg23tt23qwef.ru/`，用于下载受密码 `"encryptedz1p"` 保护的压缩包 `archive.zip` 并本地保存解压为 `error.zip`
  * **高危权限与系统注册**：申请设备管理员权限（`BIND_DEVICE_ADMIN`）、短信收发与读取权限（读取收件箱/发件箱/会话记录及拦截短信，并预置 `SmsKitkatService` 准备替换默认短信应用）、通讯录、通话记录、已安装应用列表；注册 `BOOT_COMPLETED` 与 `QUICKBOOT_POWERON` 广播并申请 `WakeLock` / `WifiLock`
  * **SHA-256 哈希**：`92394e82d9cf5de5cb9c7ac072e774496bd1c7e2944683837d30b188804c1810`（`AndroidOS_Fobus.AXM`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：随机域名非官方网页诱骗下载 Google Play 下架或缺失应用

* **行为序列与强迫交互**：
  1. 受害者在寻找 Google Play 商店中未上架的应用，或处于无法访问官方应用商店的环境下，通过搜索引擎或跳转链接访问到托管在随机生成主机名网页上的非官方下载站。
  2. 受害者下载并安装外表看似正常系统工具或目标应用的恶意 APK——例如 Trend Micro 分析样本使用仿冒 Google Play 图标并命名为俄语 `"установка"`（设置/安装）。
* **真实诱骗原话 / 界面文案**：

> **【恶意应用桌面名称】**
> * `"установка"`（俄语，意为“设置 / 安装”）

#### 阶段 2：启动首屏连续请求设备管理器与银行短信等高危权限

* **行为序列与强迫交互**：
  1. 恶意应用首次启动时，立即在首屏向受害者弹出系统**设备管理员权限（Device Administrator）**激活请求界面，从而获取对设备的高度控制权。
  2. 紧接着连续弹出多项敏感权限申请弹窗，要求用户授予读取及收发短信、访问通讯录、读取通话记录及获取应用列表等权限，使木马能够直接读取并拦截来自手机银行的余额通知与交易确认短信。
* **真实诱骗原话 / 界面文案**：
* 原文未披露权限请求弹窗中的自定义欺骗文本（报告指出应用在启动后直接连续调用系统设备管理员激活界面及多项敏感权限授权框）。

#### 阶段 3：授权完毕瞬间关闭可见界面并隐藏桌面图标伪造“已删除”假象

* **行为序列与强迫交互**：
  1. 当受害者逐一点按确认全部必要权限后，应用可见窗口立刻自行关闭，同时桌面应用图标也随之消失。
  2. 设备端表面上没有任何异常告警或运行痕迹，受害者由此误以为该应用安装失败或已被自动删除，从而放松警惕不再检查权限或卸载清理。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（交互假象制造）】**
> * 确认完必要权限后，应用的可见界面会立即关闭且应用图标消失，使受害者误以为该应用已被删除（making victims think that the app was deleted）。

#### 阶段 4：后台常驻守护窃取网银短信、拦截按键锁屏并洗劫账户资金

* **行为序列与强迫交互**：
  1. 隐藏图标后，守护线程 `LPServiceRunnable` 每 **5 秒**唤醒一次，持有的 `WakeLock` 与 `WifiLock` 保持 CPU 与 Wi-Fi 常连（仅伴随受害者常忽视的较高耗电），持续守护拉起 `MainService`、`AdminService` 与 `SmsKitkatService`。
  2. 木马全面监控受害者收发的短信内容，特别是来自银行应用的账户姓名、余额及交易确认动态码短信，同时支持通过 `#hooksms` 将所有来信自动转发至攻击者指定号码、通过 `#intercept` 按号码清单或全量拦截短信。
  3. 攻击者在获取银行账户详情与短信验证码后，只需数次操作即可从受害者银行账户划转资金；必要时可向终端下发 `#lock` 指令拦截 Home、拍照、对焦物理按键及返回键，静音铃声并清除全部短信通知，使手机完全无响应以阻断受害者干预。
* **真实诱骗原话 / 界面文案**：
* 原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **两阶段加壳加载与多层反分析（样本 `92394e82d9cf5de5cb9c7ac072e774496bd1c7e2944683837d30b188804c1810`）**：
  * **Stage 1（`classes.dex`）**：插入大量无实际行为影响的垃圾代码、`switch/if/try-catch` 未知变量控制流平坦化分支，并植入永远不会执行的 `HttpURLConnection` 假 C2 诱饵代码干扰分析；全量字符串采用拆分多函数的 **RC4** 算法加密（且作者简化了流密码实现，每次解密均复制状态数组 `S[]` 而不延续内部状态）。Stage 1 利用 `ReflectASM` 与 Java 反射隐藏核心类调用，用同一 RC4 密钥解密 APK 内 125KB 的 `.cache` 文件，先重命名为 `.localsinfotimestamp1494987116`，随后保存为 `ydxwlab.jar` 并加载启动 Stage 2 的 `MaliciousClass`。
  * **Stage 2**：符号名被混淆为 1–2 字符短名，使用 `goto` 跳入 `if` 代码块的畸形控制流（使 `dex2jar`、`jadx`、`jd-gui`、`Ghidra` 均解析受阻，仅 `JEB` 可正常反编译），且每个类采用不同参数顺序与常量的独立字符串解密算法；内置库包含 `AES`、`Base64`、`EmulatorDetector`（检测 `Nox`、`Andy`、`Geny`、`Bluestacks`、`Qemu` 模拟器痕迹）、`IExtendedNetworkService`、USSD API 库及 `Zip4jUtil`。
* **核心服务与持久化架构**：
  * `Context` 类首先拉起 `EmulatorDetector`，随后启动 `AdminService`（申请设备管理器权限）、`LPService`（锁住 CPU/Wi-Fi 并通过 `LPServiceRunnable` 每 5 秒自检重拉服务、收集运行进程）及主 `Intent`；`MainService` 挂钩 `AlarmManager`，注册 `MainServiceReceiver1/2`，并在 `onDestroy()` 中重写自重启逻辑，经由 `processApiResponse()` 解析 JSON 指令；`ClearService` / `ClearServiceRunnable` 负责执行 `#lock` 与 `#unlock`；`SmsKitkatService` 预留用于替换系统默认短信应用。
  * C2 通信由 `ApiRequest`、`ApiResponse`、`ApiInterfaceImpl` 实现，默认开启 `replaceWithRandomStr = true` 为 C2 URL 生成随机字符串。
* **全量 19 条 C2 指令清单**：
  * `#conversations`（读取 `content://sms/conversations/`、`inbox`、`sent` 短信并回传）、`#contacts`（读取 `content://com.android.contacts/data/phones`）、`#calls`（读取 `content://call_log/calls`）、`#apps`（枚举已装包名与标签）、`#bhist`（当前样本忽略）、`#interval {set:number}`（调整 C2 轮询周期）、`#intercept`（按 `"all"` 或号码列表拦截短信）、`#send id:, to:, body:`（发短信）、`#ussd {to:address, tel:number}`（发起 USSD）、`#send_contacts`（向全体联系人发短信）、`#server`（设置定时任务时间）、`#check_apps {path:uri_to_server}`（上传运行中应用列表并从默认 `hxxp://fwg23tt23qwef.ru/` 下载 `archive.zip` 以密码 `"encryptedz1p"` 解压）、`#send_mass`（延时群发短信）、`#lock`（启动 RLA 拦截 `AKEYCODE_HOME`/`CAMERA`/`FOCUS` 与 `onBackPressed()`、静音、清空短信通知使设备无响应）、`#unlock`（停止 `ClearServiceRunnable` 解锁）、`#makecall {number:tel_number}`（通过 `android.intent.action.CALL` 拨号）、`#openurl {filesDir=j:url}`（打开网页）、`#hooksms {number:tel_number}`（将全部来信转发至指定号码）、`#selfdelete`（将任务调度时间设为无法解析的字符串以停用定时任务）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Geost botnet: The discovery story of a new Android banking trojan from an OpSec error](https://virusbulletin.com/conference/vb2019/abstracts/geost-botnet-discovery-story-new-android-banking-trojan-opsec-error)
  * [Geost: Anatomy of the Android Trojan Targeting Russia](https://www.trendmicro.com/en/research/20/c/dissecting-geost-exposing-the-anatomy-of-the-android-trojan-targeting-russian-banks.html)
