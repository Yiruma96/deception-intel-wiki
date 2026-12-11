# [事件] ToxicPanda 2.0 自动连点版本号开无线调试 ADB 与 349 家银行覆盖层木马

* **攻击类型**：高危权限诱导 · 移动银行木马与端侧欺诈（ODF）
* **活跃时间与地区**：2024 年中至 2026 年 8 月持续演进（Cleafy 2024-11、Bitsight 2025-07、Zimperium 2026-08） · 早期覆盖意大利（56.8%）、葡萄牙（18.7%）、中国香港（4.6%）、西班牙（3.9%）、秘鲁（3.4%）及法国（感染超 1,500 台设备、瞄准 16 家银行，单笔即时转账可达 10,000 欧元）；2025 年峰值达 4,500 台感染终端（葡萄牙约 3,000 台、西班牙约 1,000 台，占全球观测感染量 85% 以上，波及希腊、摩洛哥、秘鲁）；2026 年 8 月 2.0 版扩展至全球 16 国 349 家银行、电子钱包与加密应用，并新增针对 140 余家金融/加密应用的 PIN 窃取与 167 条远控指令
* **涉事软件与样本**：恶意家族 `ToxicPanda` 1.0/2.0（演化自 `TgToxic`）；伪装应用含 `Chrome`、`VISA`、`99 Spedmart`、`Amore Live`、`SK-II`、`花花直播 (Braided girl)`、`eporner`、`MindMate`、`Honey Peach`、`dbltest`；已披露包名 `com.example.mysoul`（声明 58 项权限，分发文件名 `dropper.apk`、`no_dropper.apk`）；Cleafy 样本 MD5：`2f5c4325f77280b2b58be981f9051f04`、`68139c9e7960d3eb956472bdc5ed5ad2`、`f5c44a7044572e39e8fb9fa8e1780924`、`4295dfdd9d9fad74ee08d48d13e2b856`（`Chrome`）、`6e0a7e94ce0a1fe70d43fe727dc41061`（`dbltest`）；C2 基础设施含初代硬编码域名 `dksu[.]top`、`mixcom[.]one`、`freebasic[.]cn`，2025 年版月度 DGA 与回退域名 `ksicngtw[.]org`、`d7472ad157[.]lol`（Cloudflare IP `104.21.52.214`、`172.67.204.27` 及 C2 `38.54.119.95`）；分发站点含初代 `fgta[.]lol`、`dpds[.]lol`、`99spedmart[.]me` 等 17 个域名、2025 年 TAG-124 体系下 52 个开放目录域名（如 `check-googlle[.]com`、`update-chronne[.]com`、`mktgads[.]com`）及 2026 年 Amazon AWS 存储桶；涉高危权限含本地 `VPN`、无障碍服务、设备管理器、悬浮窗、开发者选项与无线调试（ADB）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多代社工引流侧载与假安装页先骗 VPN 断网

* **行为序列与强迫交互**：
  1. **三代分发演进**：2024 年初代通过仿冒 Chrome、VISA 及交友/直播/零售应用落地页诱导侧载；2025 年接入 TAG-124 多层流量分发系统（TDS），借助 ReCaptcha（ClickFix）与虚假 Google Chrome 更新页从开放目录分发 `dropper.apk` / `no_dropper.apk`；2026 年 2.0 版转向 Amazon AWS 托管存储桶投递 Dropper。
  2. **2.0 版“先 VPN 屏蔽再释放”交互**：Dropper 启动后通过 WebView 展示高仿应用安装界面，优先诱导受害者批准本地 VPN 权限以阻断 Google Play 与 Google Play Services 的网络校验通信。
  3. 网络屏蔽就绪后，Dropper 从 `assets/` 目录解密提取内置核心载荷并拉起二次安装流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导夺取无障碍与设备管理器权限、跨 OEM 白名单与防卸载拦截

* **行为序列与强迫交互**：
  1. 核心载荷安装后诱导用户开启 Android 无障碍服务（Accessibility Service），同时可通过 `<admSet>` 指令发起 `android.app.action.ADD_DEVICE_ADMIN` 系统请求骗取设备管理器权限。
  2. 获得无障碍权限后，木马在加载界面掩护下自动解析多厂商 UI 规则（`<catAllViewSwitch>` 与 `<autoBoot>`），识别 `Build.MANUFACTURER` 跳转小米 MIUI 安全中心、三星智能管理器、OPPO、Vivo、华为等厂商设置页，自动匹配本地化按钮文案（如 `"Allow"`、`"Don't Optimize"`）完成权限自批与电池/自启动白名单加白（部分机型调高音量时甚至可听见后台连续模拟点击声）。
  3. 若受害者试图打开系统设置页关闭无障碍服务、点击“强行停止”或卸载木马，木马通过 `assets/langs.json` 与对应语种词表（如 `assets/lang/en.json`）实时监测 `com.android.settings`、`com.miui.securitycenter`、`com.coloros.safecenter`、`com.huawei.appmarket` 等包内敏感按钮，并强制触发 Home 键退回桌面。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器授权弹窗诱骗原话（`admSet`）】**
> * `"System service requires administrator privileges"`（系统服务需要管理员权限）

![阶段 2 实景（报告原图）：ToxicPanda 解析 assets/langs.json 与本地化语言词表（en.json），监测到系统设置页出现 Force Stop 按钮时通过无障碍触发 Home 键阻止强停与卸载](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-393c9ada7c_1822892b.png)

#### 阶段 3：自动化连点版本号开启无线调试（ADB）实现 Shell 级提权

* **行为序列与强迫交互**：
  1. ToxicPanda 2.0 新增面向 Android 11+ 设备的自动化无线调试滥用链路：先检测开发者选项状态，若未开启则跳转系统「关于手机 / 设备信息」（`"About Phone / Device Info"`）页面，定位 `"Build number"` 节点并连续模拟 7 次快速点击解锁开发者模式。
  2. 随后拉起开发者设置页（`APPLICATION_DEVELOPMENT_SETTINGS`），自动定位并开启 `"Wireless debugging"` 开关，触发 `"Pair device with pairing code"` 弹窗。
  3. 木马轮询新弹出对话框的无障碍节点树，抓取实时生成的 6 位数字配对码及动态端口，并在本地向 `127.0.0.1` 的 ADB 守护进程完成 TLS/SPAKE2 认证配对。
  4. 配对成功后，木马获得 `shell` 级别命令执行能力，得以绕过常规 Android 运行时授权确认框自行赋予多项高危权限、消除后台限制并加固持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：假系统更新遮罩与 349 家金融应用多模式覆盖窃密

* **行为序列与强迫交互**：
  1. 木马安装后枚举本机全部已装应用包名与图标上传至 C2，并借助无障碍服务持续监听前台运行进程。
  2. 针对 2025 年版的 39 款定制银行页（如葡萄牙 Bankinter `com.bankinter.portugal.bmb`）及 2026 年 2.0 版扩展至全球 16 国的 **349 家**银行、电子钱包与加密应用，一旦命中前台目标，木马即通过 WebView（含 `TYPE_ACCESSIBILITY_OVERLAY` 与新增 `<transparent>` 全屏指令）叠加高仿登录或交易 HTML 页面窃取账密与 OTP。
  3. 针对 140 余款金融与加密应用，木马支持在合法界面上方部署不可见透明覆盖层记录触摸输入以窃取 PIN 码（并可通过 `<replacePinTargets>` 动态下发目标清单）；另部署高仿原生 Android 锁屏界面窃取设备解锁 PIN、图案或密码。
  4. 后台执行自动化设置篡改或远控操作期间，木马加载本地 `assets/` 或 `resources/` 中的全屏假 `"system update"` 锁屏遮罩欺骗用户等待。
* **真实诱骗原话 / 界面文案**：

> **【全屏遮蔽伪装界面文案】**
> * `"system update"`（系统更新）

#### 阶段 5：WebSocket 远控端侧欺诈（ODF）、相册窃密与强制改密锁机

* **行为序列与强迫交互**：
  1. 木马经 HTTPS 握手升级至持久化加密 WebSocket 通道，接入带 `"v2"` 标识的 C2 面板（初代面板含中文“机器管理”视图），由运营者从受害者本机实时接管网银会话发起即时转账（ODF），单笔金额可达 10,000 欧元，绕过银行针对异地设备与行为异常的风控校验。
  2. 同步窃取短信与验证器 OTP、通讯录及手机相册照片（转码上传以搜集含凭据或虚拟卡的截图）。
  3. 在收割或防干预阶段，运营者可下发 `<admPwd>` 指令调用 `DevicePolicyManager.resetPassword()` 强制覆写受害者设备锁屏密码，将机主锁出终端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多语言 OEM 对抗与持久化配置**：APK 内置 `assets/langs.json`、各语种翻译词表（`en.json`、`it.json`、`es.json` 等）及 `assets/config.toml`（初代硬编码中国公共 DNS `114.114.114.114`）；2025 年起引入 `RestartSensor` 广播接收器监听应用卸载与数据清除事件并自动保活，同时在加密 ZIP 资源包（密码含 `202411` 批次标识）中封装多语言与音频素材。
* **反沙箱与反模拟检测**：2025 年样本增强针对主流沙箱的反分析检测，除传统 CPU 与模拟器路径/关键字检测外，新增蓝牙特征校验、环境光传感器（type 5）读数检查及拨号 Intent 测试，触发后进入长休眠或自卸载。
* **C2 加密与基础设施演进**：全系采用 HTTPS 初始握手返回端口参数并升级至持久化 WebSocket 的双工通信架构，载荷经静态硬编码密钥的 `AES/ECB` 加密（如初代密钥 `0623U2SKT3YY3QB9P`、2025 版 `0623U25KTT3YO8P9`）；2025 版引入按月生成二级域名并轮询 TLD 的 DGA 算法及经 `DES/CBC` 加密保存于 `dom.txt` 的备用域名机制。
* **指令集成熟度跃升**：初代源自 `TgToxic`（共享 61 条指令、新增 33 条且含大量未实现占位符）；2.0 版补齐了 `catAllViewSwitch`、`autoBoot`、`admSet`、`admPwd`、`transparent`、`replacePinTargets` 等核心能力，总远控指令扩充至 167 条。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleafy Labs: ToxicPanda — A New Banking Trojan from Asia Hit Europe and LATAM (2024)](https://www.cleafy.com/cleafy-labs/toxicpanda-a-new-banking-trojan-from-asia-hit-europe-and-latam)
  * [Bitsight: ToxicPanda — The Android Banking Trojan Targeting Europe (2025)](https://www.bitsight.com/blog/toxicpanda-android-banking-malware-2025-study)
  * [Zimperium: The ToxicPanda Never Sleeps — ToxicPanda 2.0 Wireless Debugging & 349 Targets (2026-08)](https://zimperium.com/blog/the-toxicpanda-never-sleeps-toxicpanda-2.0-prepares-its-next-strike-on-mobile)
