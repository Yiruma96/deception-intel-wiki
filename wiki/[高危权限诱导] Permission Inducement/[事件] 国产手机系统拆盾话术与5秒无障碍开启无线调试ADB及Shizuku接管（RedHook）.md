# [事件] 国产手机系统拆盾话术与 5 秒无障碍开启无线调试 ADB 及 Shizuku 接管（RedHook / 威胁猎人样本簇）

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 中国大陆及东南亚华语区（覆盖华为鸿蒙 HarmonyOS、小米 HyperOS、OPPO ColorOS、vivo OriginOS）
* **涉事软件与样本**：无障碍自配对无线调试木马（威胁猎人 `TH-STR-2026-07` 样本簇 A 与 330MB 膨胀壳样本簇 B）、`RedHook` 银行木马（`453333bf...` 捆绑 `Shizuku` `libmx.so`）、`SpyMax`（`com.lclient.Main`）及 `BTMOB`（`VpnKillService`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 诈骗客服通过社交平台引流后下发涉诈安装包，落地页自动识别手机品牌型号，弹出针对华为鸿蒙「纯净模式 / 增强防护」、小米「安全守护 / 电诈防护」、OPPO/vivo 风险拦截的分步拆盾图文教程，或教唆先开启飞行模式断网绕过云端包体查杀。 | **【分品牌系统拆盾与断网安装指引】**<br>诱导操作：「开启飞行模式」断网安装、关闭鸿蒙「纯净模式 / 增强防护」、点击小米「授权单次安装」、OPPO「授权本次安装」、vivo「关闭禁止安装恶意应用」。 |
| **2. 诱导进入/下载** | 首次打开时伪造官方安全认证背书，手把手引导进入应用信息右上角解锁 Android 13+ 受限设置并开启无障碍服务；部分变种同步启动 `VpnKillService` 建立本地空路由 VPN，精准切断手机杀毒软件联网而仅对语音和聊天软件放行。 | **【伪造国家认证解锁受限设置话术】**<br>弹窗提示该应用「已通过国家相关部门认证」，引导点击「允许受限制的设置」完成授权。 |
| **3. 端内强迫交互** | **5 秒跳板提权脱壳**：获授无障碍权限后，木马在前台覆盖全屏等待蒙版稳住受害人，后台在 **5 秒内**自动连点进入开发者选项开启 Android 11+「无线调试」，通过本地 `127.0.0.1` 回环填入 6 位配对码拿到原生 `shell`（`uid 2000`）或拉起 `Shizuku` 守护进程，随即**主动关闭自身无障碍开关**，从而完美绕过手机银行启动时的「检测到无障碍/屏幕共享已开启」风控拦截！ | **【黑屏遮罩禁触碰欺骗文案】**<br>全屏遮罩：「系统正在对接... 请勿触碰手机屏幕」 |
| **4. 盗刷/收割** | 借高权限 `ADB shell` / `Shizuku` 在完全不触发银行无障碍告警的状态下静默截屏、注入触摸坐标并读取短信验证码，瞬间转空手机银行存款。 | — |

### 汇聚信源与样本
* [安全内参·启明星辰 ADLab：移动金融木马新型对抗技术剖析 (2026-01)](https://www.secrss.com/articles/87289)
* [Group-IB: RedHook Android Banking RAT Upgraded with Shizuku & Multi-Vendor Bypass (2026-07)](https://www.group-ib.com/blog/redhook-android-rat-upgraded/)
* [安全内参：工信部反诈专班通报涉诈远控与通联软件名单 (2026-10)](https://www.secrss.com/articles/94947)
* [威胁猎人 ThreatHunter：零木马特征屏幕共享与无障碍 5 秒开启 ADB 接管手机银行研究报告 TH-STR-2026-07 (2026)](https://www.threathunter.cn/research/zero-malware-mobile-banking-screen-sharing-adb-takeover)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Unattr2026_MinecraftHomoglyph_BypassOverlayBlock_9e57476a|[sample] Android_Unattr2026_MinecraftHomoglyph_BypassOverlayBlock_9e57476a（2026西里尔拉丁混排Oбнoвлeниe Мinеcraft...：三步插画诱开无障碍+教唆关闭悬浮窗录屏绕过系统隐藏拦截+伪造isAccessibilityTool）]]（`sha256:9e57476abdac` · 本地实样已落盘）
