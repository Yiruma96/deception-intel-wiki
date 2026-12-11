# [事件] Coper哥伦比亚银行木马伪装官方安全认证二维码工具分步引导绕过防护与开启无障碍权限案

* **攻击类型**：高危权限诱导 · 仿冒银行客户端/Google Play 上架伪装应用分步引导升级 + 禁用 Play Protect 与开启无障碍/设备管理员防卸载回环 + WebView 覆盖层与远控盗转
* **活跃时间与地区**：2021 年 7 月 21 日 Doctor Web 首次披露哥伦比亚定向变体，2022 年 7 月 18 日 Zscaler ThreatLabz 披露其混入 Google Play 商店扩散变体 · 哥伦比亚（初期集中针对哥伦比亚银行用户）并扩展至欧洲、澳大利亚及南美洲 · 原文未披露具体总感染台数与涉案金额
* **涉事软件与样本**：恶意家族（`Android.BankBot.Coper`，含 `.1`、`.2`、`.1.origin`、`.2.origin` 组件）；伪装载体与投放包（假冒官方银行应用 `Bancolombia Personas`；Google Play 上架伪装工具 `Unicc QR Scanner`，包名 `com.qrdscannerratedx`，SHA-256 `02499a198a8be5e203b7929287115cc84f902e433a7961e4`）；二阶段伪装系统/商店载体（齿轮图标系统插件 `Cache plugin`、假冒 `Google Play Store` 应用 `com.fromtoo2`）；内嵌伪装资源与原生库（伪装网页 `o.htm`、伪装音频 `PViwFtl2r3.mp3`、原生库 `libWeEq.so` 及解密函数 `MvsEujZ`）；C2 与投递 IOC（Google Firebase 配置回连、`raw[.]githubusercontent[.]com/k6062019/qq/main/porc[.]apk`，以及 `abashkinokabashkinok[.]top`、`asqwnbvb[.]shop`、`barabashkinok[.]top`、`ccnfddbvb[.]pics`、`eendfbvb[.]sbs`、`nbervbwe[.]monster`、`nbrtvbsd[.]mom`、`nbvb3954[.]fun`、`nbvbvber[.]makeup`、`nbvmnbbn[.]lol`、`nbvvvb[.]hair`、`nterospbnvdos[.]site`、`nterospusios[.]shop`、`ntospusios[.]top`、`nytbvb[.]one`、`qqnnffbvb[.]space`、`qwnnnbvb[.]skin`、`vbfdnbvb[.]online`、`vntososupplsos[.]live`、`wwereffnbvb[.]store`、`xxfdnbvb[.]quest` 路径 `/ZmEwY2ZmZWYzN2Mw/`）；高危权限（无障碍服务 Accessibility Services、设备管理员 Device Administrator、读取与管理通知、电池优化白名单、通话与 SMS 拦截管理、未知来源应用安装）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒网银或上架商店工具完成初始落盘

* **行为序列与强迫交互**：
  1. **2021 年哥伦比亚定向变体（Doctor Web 披露）**：攻击者将木马投递器（Dropper）图标与名称高仿为哥伦比亚银行官方应用 `Bancolombia Personas`，诱导当地用户安装该假冒银行客户端。
  2. **2022 年 Google Play 扩散变体（Zscaler 披露）**：攻击者将投递器伪装成免费二维码扫描工具 `Unicc QR Scanner`（`com.qrdscannerratedx`）上架 Google Play 商店，扩大覆盖至欧洲、澳大利亚及南美洲银行用户。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 初始诱饵在视觉与功能定位上分别冒充哥伦比亚银行官方软件「Bancolombia Personas」或 Google Play 商店内的免费工具「Unicc QR Scanner」。

#### 阶段 2：诱导“应用更新”并拉取二阶段系统伪装组件

* **行为序列与强迫交互**：
  1. **本地资源解密释放（2021 变体）**：`Bancolombia Personas` 假应用启动后解密资源中伪装为网页文件 `o.htm` 的可执行 DEX（`Android.BankBot.Coper.2.origin`），向受害者申请无障碍服务权限；得手后借助无障碍模拟点击尝试关闭 Android 内置防护 Google Play Protect、开启未知来源应用安装许可，并释放安装伪装为音频文件 `PViwFtl2r3.mp3` 的主木马 APK（`Cache plugin`，采用系统常用齿轮图标）。
  2. **云端动态更新投递（2022 变体）**：`Unicc QR Scanner` 安装后立即向用户弹窗提示需要“更新应用”，并在后台通过 Google Firebase 获取远程载荷地址、将动态变化的文件名写入 `SharedPreferences`，最终诱导安装伪装为 `Google Play Store` 的应用（`com.fromtoo2`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Unicc QR Scanner` 在安装启动后立即弹窗提示用户需要「update the app（更新应用）」，并将二阶段主木马伪装为系统组件「Cache plugin（齿轮图标）」或「Google Play Store（`com.fromtoo2`）」。

#### 阶段 3：分步索取无障碍、通知管理、电池白名单与设备管理员

* **行为序列与强迫交互**：
  1. 伪装的 `Cache plugin` 或假冒 `Google Play Store`（`com.fromtoo2`）启动后，立即在设置界面分步引导受害者授予核心高危权限——包含「无障碍服务（Accessibility Services）」。
  2. 主模块进一步向受害者请求读取与管理通知（拦截含 OTP 在内的推送内容）、加入设备电池优化白名单（防止后台被系统查杀），并同时获取电话/SMS 权限及自动激活「设备管理员（Device Administrator）」身份，随后从桌面应用列表隐藏自身图标。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 二阶段假冒系统/商店界面引导用户在系统设置中为其授予升级后的无障碍辅助控制权、通知读取权限及电池优化白名单。

#### 阶段 4：WebView 钓鱼覆盖、远控屏幕监控与银行盗转

* **行为序列与强迫交互**：
  1. 主木马每分钟轮询一次 C2 服务器，动态更新受控银行应用列表、拦截启动黑名单、通知屏蔽清单与待卸载应用清单。
  2. 当受害者启动目标银行应用时，木马通过 WebView 加载远程钓鱼页面叠加在真实应用之上，配合启动的键盘记录器（Keylogger）、短信拦截、USSD 请求发送与推送通知窃取，收割银行账户凭据与一次性验证码（OTP）。
  3. 在部分场景中，攻击者还支持远程锁屏/解锁、推送虚假通知，并在 VNC 远控通道不可用时调用 Android 版 `TeamViewer` 实现对受害手机屏幕的实时监控与接管。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 依托 WebView 从远程服务器加载高度仿冒目标银行应用界面的钓鱼覆盖窗口，诱导受害者在登录界面输入网银凭据。

#### 阶段 5：防撤权与防卸载自保回环

* **行为序列与强迫交互**：
  1. Coper 在后台持续校验主恶意组件完整性，一旦主模块被删除，投递器会尝试重新安装恢复。
  2. 木马利用无障碍服务实时监控敏感系统页面，一旦检测到用户打开 Play 商店中的 Google Play Protect 页面、尝试修改设备管理员列表、查看木马自身的应用信息详情页或调整其无障碍服务权限，立即模拟按下 Home 键强制返回主屏幕；若检测到卸载操作，则连续模拟按下 Back 键阻断卸载流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多形态资产伪装与分阶段解密**：早期样本将二阶段 DEX 伪装为 `o.htm`、将主模块 APK 伪装为 `PViwFtl2r3.mp3`；Play 商店变体则将实际逻辑封装在原生库 `libWeEq.so` 中，运行时调用预设函数 `MvsEujZ` 配合静态密钥解密核心执行体，并对最终载荷内的 C2 地址采用 RC4 加密以规避静态扫描。
* **云服务与动态配置联动**：借 Google Firebase 下发真实载荷 URL，并将动态变更的载荷包名持久化至 Android `SharedPreferences`，降低商店审核期及终端特征查杀的命中率。
* **环境探测与防分析设计**：Doctor Web 在投递器代码中发现虚拟机检测、有效 SIM 卡检查及居住国家校验逻辑（2021 年已分析样本中尚未启用），用以在不利分析或非目标地区环境中提前中止执行。
* **多通道远控与权限闭环**：同时结合无障碍按键回环拦截（Home/Back）、设备管理员锁权、隐藏桌面图标以及 VNC/TeamViewer 备用屏幕监控，维持长期驻留。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Coper - a new Android banking trojan targeting Colombian users - Doctor Web](https://news.drweb.com/show/?i=14259)
  * [Joker, Facestealer and Coper banking malwares on Google Play store - Zscaler](https://www.zscaler.com/blogs/security-research/joker-facestealer-and-coper-banking-malwares-google-play-store)
