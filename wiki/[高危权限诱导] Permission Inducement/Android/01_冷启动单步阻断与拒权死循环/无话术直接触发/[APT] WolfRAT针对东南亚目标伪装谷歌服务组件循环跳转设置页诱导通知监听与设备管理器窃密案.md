# [APT] WolfRAT针对东南亚目标伪装谷歌服务组件循环跳转设置页诱导通知监听与设备管理器窃密案

* **攻击类型**：APT 移动远控与高危权限诱导（基于泄露源码 `DenDroid` 改造的定向间谍木马，伪装系统基础组件并通过强制跳转系统设置页诱导授予通知监听与设备管理器权限）
* **活跃时间与地区**：2019 年 6 月至 2020 年 5 月（至少经历 4 个主要版本迭代：2019 年 6 月 `databit[.]today`、2019 年 6–8 月 `somtum[.]today`、2019 年 9–12 月 `ponethus[.]com`、2020 年 4 月 `nampriknum[.]net`） · 泰国及东南亚地区 · 披露 13 个去重后的恶意样本 SHA-256 哈希与 21 个 C2 子域名，归因指向 Wolf Research（后更名/关联 LokD 与塞浦路斯公司 Coralco Tech）
* **涉事软件与样本**：
  * **恶意家族**：`WolfRAT`（基于 2015 年源码泄露的 `DenDroid` 安卓 RAT 改造）
  * **伪装名称与包名**：伪装为合法谷歌服务、Google Play 或 Flash 更新，演进包名包括 `com.android.playup`（v3）、`com.google.services`（v4，极易与正版 Google 服务混淆）
  * **高危权限与系统组件**：`NotificationListenerService`（`NotificationListener` 类）、`DEVICE_ADMIN` 设备管理器权限、`ACCESS_SUPERUSER`、`READ_FRAME_BUFFER` 等
  * **C2 控制面板与域名**（面板包含泰语 JavaScript 注释，域名多采用泰国菜肴词汇诱骗点击）：
    * `ponethus[.]com` 系列：`svcws[.]ponethus[.]com`、`cvcws[.]ponethus[.]com`、`svc[.]ponethus[.]com`、`www[.]ponethus[.]com`、`webmail[.]ponethus[.]com`
    * `nampriknum[.]net` 系列（源自泰国菜 Nam Phrik Num）：`nampriknum[.]net`、`www[.]nampriknum[.]net`、`svc[.]nampriknum[.]net`、`svcws[.]nampriknum[.]net`
    * `somtum[.]today` 系列（源自泰国青木瓜沙拉 Som Tum）：`somtum[.]today`、`svc[.]somtum[.]today`、`svcws[.]somtum[.]today`、`www[.]somtum[.]today`
    * `databit[.]today` 系列：`shop[.]databit[.]today`、`svc[.]databit[.]today`、`test[.]databit[.]today`、`www[.]databit[.]today`、`admin[.]databit[.]today`
    * `cendata[.]today` 系列：`cendata[.]today`、`svc[.]cendata[.]today`、`svcws[.]cendata[.]today`、`www[.]cendata[.]today`
  * **样本 SHA-256 哈希（Cisco Talos 披露共 13 个去重样本）**：
    * `139edb1bc033725539b117f50786f3d3362ed45845c57fe1f82e7ed72b044367`
    * `e19823a1ba4a0e40cf459f4a0489fc257720cc0d71ecfb7ad94b3ca86fbd85d1`
    * `e5f346d8f312cc1f93c2c6af611e2f50805c528934786ea173cabc6a39b14cda`
    * `1849a50a6ac9b3eec51492745eeb14765fe2e78488d476b0336d8e41c2c581d4`
    * `d328fca14c4340fcd4a15e47562a436085e6b1bb5376b5ebd83d3e7218db64e7`
    * `59b9809dba857c5969f23f460a2bf0a337a71622a79671066675ec0acf89c810`
    * `120474682ea439eb0b28274c495d9610a73d892a4b8feeff268c670570db97e2`
    * `ed234e61849dcb95223676abe2312e1378d6130c0b00851d82cda545b946ec83`
    * `27410d4019251a70d38f0635277f931fb73f67ac9f2e1f3b475ce680ebfde12a`
    * `6e6c210535b414c5aa2dd9e67f5153feeb43a8ac8126d8e249e768f501323a3e`
    * `4a32ced20df7001da7d29edc31ca76e13eef0c9b355f62c44888853435e9794f`
    * `ac5abaebd9f516b8b389450f7d27649801d746fb14963b848f9d6dad0a505e66`
    * `3a45d7a16937d4108b5b48f44d72bb319be645cbe15f003dc9e77fd52f45c065`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：本土化诱饵域名分发与系统服务伪装诱导安装

* **行为序列与强迫交互**：
  1. 攻击者面向泰国本土个人目标展开定向情报收集行动，注册与泰国美食名称相关的域名（如 `nampriknum[.]net` 对应泰式青辣椒酱、`somtum[.]today` 对应青木瓜沙拉），降低泰国目标点击访问可疑域名的戒心，并在部分位于泰国的 C2 服务器控制面板中嵌入泰语 JavaScript 注释。
  2. 每个样本均硬编码了一个专属的 `userId`，表明每个编译安装包面向特定单一受害者（若同一受害者拥有多台设备则可通过每次外传携带的 IMEI 进行区分）。
  3. 木马在端侧采用高迷惑性的合法服务身份伪装，历代版本依次仿冒 Google 服务、Google Play 或 Flash 更新，至 2019 年底第 3 版将包名改为 `com.android.playup`，2020 年 4 月第 4 版进一步直接采用 `com.google.services` 包名，诱导缺乏安全意识的受害者将其误认为正版 Google 系统组件而完成安装与启动。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告披露恶意软件仿冒合法服务进行身份伪装（`"The malware mimics legit services such as Google service, GooglePlay or Flash update."`），并采用泰国食品相关域名诱骗目标点击访问（`"the domain names also contain references to Thai food, a tactic commonly employed to entice users to click/visit these C2 panels without much disruption."`）。

#### 阶段 2：运行时环境探测与循环跳转系统设置页强迫授权

* **行为序列与强迫交互**：
  1. 受害者启动伪装的 `WolfRAT` 应用后，木马仅执行基础的模拟器环境检测（无加壳或复杂反分析对抗）。
  2. 主逻辑随后校验清单中请求的全部危险权限及设备管理器（`DEVICE_ADMIN`）特权是否均已获批。
  3. 仅当全部目标权限与 `DEVICE_ADMIN` 特权全部授予时，木马才会正式启动核心后台服务；否则，木马将直接拉起 `ACTION_APPLICATION_SETTINGS` 系统 Intent，强制把受害者引导或循环跳转至系统“应用设置”页面，试图诱导受害者手动补全所需高危权限并激活设备管理器特权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告还原木马主服务启动前置判定与强迫跳转机制：`"The malware will start the main service if all the requested permissions and the device admin privileges are granted. Otherwise, it will launch an ACTION_APPLICATION_SETTINGS intent trying to trick the user to grant the permissions."`（仅当全部请求权限与设备管理器特权均已授予时，恶意软件才启动主服务；否则将发起 `ACTION_APPLICATION_SETTINGS` Intent，试图诱导用户授予权限。）

#### 阶段 3：启用通知监听服务与设备管理器策略挂钩

* **行为序列与强迫交互**：
  1. 在第 4 版（`com.google.services`）中，木马引入继承自系统 `NotificationListenerService` 的 `NotificationListener` 类，借用户授予的通知读取权截获系统通知栏消息（分析样本中该类仍处于调试模式，将捕获的信息写入日志），并引用 Google GMS/Firebase 及已于 2019 年 3 月退役的 `PlusShare`（Google+）API。
  2. 同版本还新增 `DEVICE_ADMIN` 设备管理器策略声明，几乎罗列了所有可用策略项（尽管其中多项在 Android 10.0 上已弃用并会触发安全异常）。
  3. 与依赖 Android 无障碍服务（Accessibility）的同类间谍软件不同，`WolfRAT` 在非 root 设备上主要借助清单声明权限、Shell 命令、屏幕录制与通知监听器完成后台驻留与监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨社交应用屏幕劫持、多媒体取证与 C2 远控收割

* **行为序列与强迫交互**：
  1. **Shell 探测主流即时通讯进程**：从第 3 版（`ponethus[.]com`）起，木马内置开源 Android Shell 执行包，定期执行 `dumpsys` 命令轮询检测目标端内是否正在运行 `WhatsApp`、`Line` 与 `Facebook Messenger` 等加密通讯应用 Activity（对应 `CaptureService` 类）。
  2. **按需触发录屏与截屏窃密**：`ScreenRecorderActivity` 启动后开启 50 秒循环线程调用 `com.serenegiant.service.ScreenRecorderService`（结合 `ACCESS_SUPERUSER` 与 `READ_FRAME_BUFFER` 权限），一旦确认 `WhatsApp` 处于运行状态即开始录制屏幕，直至检测到目标聊天下线才停止；`CaptureService` 则在目标聊天应用运行时持续抓拍屏幕截图，待目标退出后停止并将截图上传至 C2 服务器。借此即使目标使用端到端加密聊天工具（如在亚洲广泛使用的 `Line` 及 `WhatsApp`），聊天画面仍被直接旁路窃取。
  3. **执行 DenDroid 全套远控指令**：依托 `DenDroid` 远控指令集，控制端可下发拍照（`takephoto`）、录像（`takevideo`）、录音（`recordaudio`）、读取已发送短信（`getsentsms`）、上传图片（`uploadpictures`）以及迁移控制端（`transferbot`）、诱导更新（`promptupdate`）和提示卸载（`promptuninstall`）等指令，并随每次数据回传上报设备 IMEI。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **家族演化与源码拼接特征**：
  * **版本 #1（2019 年 6 月，C2: `databit[.]today`）**：包名沿用原版 `DenDroid` 命名风格，代码经过简单混淆但未加壳；已声明 `com.serenegiant.service.ScreenRecorderService` 但实际从未调用（死代码）。
  * **版本 #2（2019 年 6–8 月，C2: `somtum[.]today`）**：代码未混淆，组织结构成型；移除了录屏功能与 `READ_FRAME_BUFFER`、`ACCESS_SUPERUSER` 权限，引入开源代码 `com.utils.RestClient`（源自 `praeda.muzikmekan`）但同样未实际启用。
  * **版本 #3（2019 年 9–12 月，C2: `ponethus[.]com`）**：合并前两版代码，首次将包名伪装为 `com.android.playup`；重新启用 `ACCESS_SUPERUSER` 与 `READ_FRAME_BUFFER` 并真正激活 `ScreenRecorderService`（50 秒轮询检测 WhatsApp 运行态）；新增 Android Shell 执行包（执行 `dumpsys` 检测 Line / Facebook Messenger / WhatsApp）与 `CaptureService` 截屏上传逻辑；还混入了未启用的蓝牙交互、UDP 信标（`net/deacon`）、`OrbotVPN` 与 `squareup.otto` 总线等开源组件。
  * **版本 #4（2020 年 4 月，C2: `nampriknum[.]net`）**：包名改为极具欺骗性的 `com.google.services`，移除未使用的 VPN 包；新增继承 `NotificationListenerService` 的 `NotificationListener` 类与 `DEVICE_ADMIN` 权限请求策略；仍保留 `DenDroid` 原始 Base64 编码密码等遗留硬编码特征。
* **基础设施归因线索**：
  * 样本 `e19823a1ba4a0e40cf459f4a0489fc257720cc0d71ecfb7ad94b3ca86fbd85d1` 连接的 C2 `svcws[.]ponethus[.]com` 曾被 Benoît Ancel 的追踪器标记为 Wolf Intelligence（Wolf Research）所用基础设施；
  * 控制面板中同时发现两个空面板，新版标题为 `"Coralco Archimedes"`，旧版标题为 `"Wolf Intelligence"`，指向已宣布关闭的德国/塞浦路斯间谍软件厂商 Wolf Research（关联新设公司 LokD 及塞浦路斯拦截技术公司 Coralco Tech）仍在以新伪装持续开发并投放移动监控载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cisco Talos: The wolf is back (WolfRAT)](https://blog.talosintelligence.com/the-wolf-is-back)
