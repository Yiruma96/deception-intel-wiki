# [事件] Klopatra充电熄屏零亮度接管与Mirax、Albiriox远控木马

* **攻击类型**：高危权限诱导（设备端欺诈 ODF / 无障碍服务滥用 / 动态 HTML 覆盖层 / 住宅代理寄生）
* **活跃时间与地区**：2025 年 3 月–2026 年 · 欧洲（西班牙、意大利、奥地利等）及全球（Android）
  * **Klopatra**：2025 年 3 月起追踪到近 40 个活跃构建版本；2025 年 8 月底发现，部署 2 个主僵尸网络（针对西班牙与意大利金融目标），感染设备总数超 3,000 台（C2 截至 2025-09-22 累计节点 ID：`adsservices[.]uk` 2,433、`adsservice2[.]org` 495、`141[.]98.11.227` 214、测试节点 `guncel-tv-player-lnat[.]com` 194）。
  * **Mirax**：2025 年 12 月 19 日在地下论坛公开推广，2026 年 3 月起活跃于西班牙语地区（排斥 CIS 地区），通过 Meta 广告单波触达超 200,000 个账号，服务端预置 182+ 个目标银行与加密应用覆盖模板。
  * **Albiriox**：2025 年 9 月底封闭内测、2025 年 10 月公开以 MaaS 出租（10 月 21 日前 $650/月，之后 $720/月），早期针对奥地利德语用户，内置 400+ 个全球金融、支付与加密货币目标应用（`AppInfos` 类）。
* **涉事软件与样本**：
  * **恶意家族**：`Klopatra`（土耳其语私有僵尸网络，名称源自 2025 年 3 月样本内置证书名）、`Mirax`（俄语背景私密 MaaS RAT + SOCKS5/Yamux 住宅代理）、`Albiriox`（俄语背景 MaaS RAT）。
  * **伪装载体与包名**：
    * Klopatra 释放器伪装为 `"Mobdro Pro IP TV + VPN"`。
    * Mirax 释放器伪装为 `StreamTV`（`org.lgvvfj.pluscqpuj`，SHA-256: `53de68ebec281e7233bffc52199b22ec2dba463eec3b29d4c399838e18daecbf`；`org.dawme.secure5ny`，SHA-256: `759eed82699b86b6a792a63ccc76c2fa5ed71720b89132abdead9753f5d7bd11`），植入体伪装为 `Reproductor de video`（`org.yjeiwd.plusdc71`，SHA-256: `88e6e4a5478a3ee7bfdfc5e7614ae6f3f121e0d470741a9cc84a111fe9b266db`；`org.azgaw.managergst1d`，SHA-256: `29577570d18409d93fa2517198354716740b19699eb5392bfaa265f2f6b91896`）。
    * Albiriox 释放器伪装为 `PENNY`（`"Penny Market"`，`com.example.myapplication`，MD5: `b6bae028ce6b0eff784de1c5e766ee33`、`61b59eb41c0ae7fc94f800812860b22a`、`f09b82182a5935a27566cdb570ce668f`），植入体为 `nmz.nmz`（`com.nmz.nmz`，MD5: `f5b501e3d766f3024eb532893acc8c6c`）。
  * **高危权限**：`REQUEST_INSTALL_PACKAGES`（安装未知应用）、Android `AccessibilityService`（无障碍服务）、电池优化豁免、短信拦截、悬浮窗/黑屏覆盖、后台相机与屏幕流采集。
  * **投放域名与 C2 基础设施**：
    * Klopatra C2（Cloudflare 代理前置）：`adsservice2[.]org`（源站 `141[.]98.11.69`，立陶宛 UAB Host Baltic）、`adsservices[.]uk`（源站 `141[.]98.11.80`）、`141[.]98.11.227`、`guncel-tv-player-lnat[.]com`（源站 `37[.]114.60.174` / 附录记录 `37[.]114.50.174`，德国 Vtion Group）。
    * Mirax 分发页 `descarga-smtr[.]net`（GitHub Releases 托管日更哈希 APK）；C2：`ilovepng[.]info`（`wss://ilovepng[.]info:8443/control`、`wss://ilovepng[.]info:8444/data`、`wss://ilovepng[.]info:8445/tunnel`）。
    * Albiriox 分发页：`google-app-download[.]download`、`google-get[.]download`、`google-aplication[.]download`、`play.google-get[.]store`、`google-app-get[.]com`、`google-get-app[.]com`、`google-app-install[.]com`；C2：`194.32.79.94:5555`（TCP Socket）。
  * **Klopatra 样本 SHA-256（部分披露列表）**：`ecf0a143df1c42b3395a6654aa025945378868442e6e0ea3819d943ab42f37d8`、`d6cd1f369e89692feb2593a4f49bf67b2386df533a551915d8949fd709a0f35a`、`9893bec37c8c85e36f9a26766ae63c3cf52d2efe6946f02e16a7b0d68b11011e`、`b77879e4525031879c031d69ffac606d70680a3f06613dd418ee7c656046fbe5`、`e2b9aa6a5febde1bba371dbed3b04909a222b765cf04ccb12547a9efb5a0dd50`、`455910bf83c07cb9e3d3fd1a8c3b4d9ceec96a0c81e9d2804ecebfb177c8c97f`、`79f40993850ebed38a4091f771cdbf327a2143bb17f66af89e6fcb717f3ec0bf`、`6769da8d5d2c5e57e018234b7dcbc9514a1f2b9ac7cfb42f7c3f55af9f23bad8`、`e07392df7484aeafad61af6d0a75a9af874183434181bfb8aab843c8dea87e63`、`0fd9c2e09e05ce59e90f5d373edb7f1d8199a965fbad989651b9ddaa95900dcf`、`85b05cb1268c6002a6bedb855ad5983eee7b1f084728943bd18d19fcfd9c7d85`、`02ac34edfacbb3b1dd731ff305846b5bedfdbcaaf11a00f446efd8d0c009788d`、`3f972448cf4fdf8938b56c0627a2e274e3c9968b0212975eadda8e4de7ab782e`、`683746b5da267b80795746d5e14b3fbf33d19fb4f39181fb63d28715edcb5d36`、`e27ba9efe44ef0d08128f80b010854670e77761b32160036465ac25b75723dce`、`1377664fea7ce3745feeddd30c1498ca98081ad7399f36b7c00e91d733f5211f`、`6ddb8562e7f1371c3436b983b96930ce75e218e73680f332d9589da96ac2063d`、`2b8206be0f4e62d2d303668775758784787d6674c408a1ce706181ab96362d3e`、`37119c69ce4f9d68e0ebeb6de99393738144966b130518ed1679c7203f8999ab`、`451a82fe018dd72cc145e5ad6c21ad955844fe8b33fd1cb23bbf76766ec6a34c`、`d5fe92a103f643735d42e6070dc3fcc28f15e2cef488dae42ca235a061bc836a`、`0add6a2853c526843de97234ba1f4db4ab1136ce898189a068486d1e5d1f33e0`、`57d3198b481f8096a3aac8d3a6da15636369c1a5021a775c2a25fceaa5bbc075`、`4c6939f639873cdc706144a263b7f11087283ff27289f2131c6f45654b00c1bb`、`073014cfda7bc8cf54219ef7c05eefe8f8c49c063c2857790a89e34dcdfdb455`、`0ae8c721bf5240966b7275875c42f789dc922cc1a7e4cef7af2827a2aa171b8b`、`72a3541a456f7ec3d9de6656c5b9640c8ffd28c5571c5cdfb17d65613c643f84`、`a045d8b62bbf4cdcfbd449a994958c1e051d06c0d888e0936838fff4be47aefc`、`1d580642b5bfe53bef632cce7d2db7fe141351e0c02b11a2589c2482a5f63ed2`、`3dd5b08c0b942912d2fc65c070894466a8fa356a22a768869af14ae90e8f2ad0`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交广告与高仿商店页面引流（接触与引流）

* **行为序列与强迫交互**：
  1. **盗版流媒体与社交广告投放（Klopatra / Mirax）**：利用用户对非商店盗版 IPTV（`"Mobdro Pro IP TV + VPN"`、`"StreamTV"`）、体育直播及实用工具的侧载习惯，通过 Facebook/Instagram/Messenger/Threads 投放恶意广告（Mirax 广告触达超 20 万账号）。下载落地页校验 HTTP 请求头过滤桌面与自动化扫描器，仅向移动端返回托管于 GitHub Releases 的日更重打包释放器 APK。
  2. **短信钓鱼与仿冒 Google Play / 抽奖页（Albiriox）**：向奥地利目标发送短信短链，早期跳转高仿德语 Google Play 商店页面提供 `"Penny Market"` 安装包；后续变体改用“选择燃油供应商 → 转动幸运转盘 → 填写奥地利手机号（由 `isValidAustrianNumber` 校验并转发至 Telegram 机器人）”的四步页，宣称通过 WhatsApp 下发下载链接。
* **真实诱骗原话 / 界面文案**：

> **【仿冒应用商店与钓鱼页页面文案】**
> * `"Install"`（"安装"——Albiriox 高仿 Google Play 页面的 `"Penny Market"` 德语下载按钮）
>
> **【原文转述话术】**
> * Albiriox 更新版抽奖页在用户完成转盘交互并提交奥地利手机号后，页面提示下载链接将「通过 WhatsApp 发送（"via WhatsApp"）」，并告知代表即将联系受害者。

#### 阶段 2：两阶段释放器拆盾与“允许安装未知应用”诱导（诱导进入与下载）

* **行为序列与强迫交互**：
  1. 受害者安装并首次打开轻量级释放器 APK 后，界面不提供宣称的影音或折扣功能，而是直接弹出诱导画面要求授予 `REQUEST_INSTALL_PACKAGES`（安装未知应用）权限。
  2. 一旦用户点击跳转系统设置开启允许安装未知来源应用，释放器立即解包释放并静默引导安装隐藏的真实远控木马本体（Klopatra 与 Albiriox 采用 `JSONPacker` 解包；Mirax 采用嵌套资产 RC4 解密 `.dex` 后再用 `BuildConfig` 密钥 XOR 解密 `res/raw/` 内嵌 APK）。
* **真实诱骗原话 / 界面文案**：

> **【释放器安装引导界面文案】**
> * `"continue with the installation"`（"继续安装"——Klopatra 释放器界面引导点击跳转系统设置授予未知来源安装权限的按钮文案）
>
> **【原文转述话术】**
> * Albiriox 伪造 `"PENNY"` 释放器启动后立即弹出虚假「系统更新（System Update）」界面，施压受害者授予「安装未知应用（Install Unknown Apps）」权限以释放主载荷。
> * Mirax 释放器通过 WebView 展示 `StreamTV` 前端页面，要求用户开启未知来源安装权限以完成所谓流媒体应用安装。

#### 阶段 3：无障碍服务授权诱骗与潜伏期凭据侧录（端内强迫交互与权限授权）

* **行为序列与强迫交互**：
  1. **强迫开启无障碍服务**：主载荷（如 Mirax 伪装的 `Reproductor de video`）启动后持续弹窗诱导用户进入系统设置开启无障碍服务（Accessibility Services），并藉此自动点击 `"Allow"` / `"OK"` 完成其他敏感权限自授权与电池优化豁免（`pil_opt`）。
  2. **假失败提示与防卸载对抗**：Mirax 在获权后弹出自定义 HTML 页面谎称“安装未成功”，同时三者均支持屏蔽安全软件进程、卸载预置安全应用列表、拦截返回键（`global_action_back`）阻止用户进入应用卸载界面。
  3. **潜伏期静默侧录解锁凭据与触发覆盖层**：在金融或加密目标应用启动时，通过动态 HTML 覆盖层（如 Klopatra `open_enj`、Mirax 182+ 目标模板、Albiriox 通用目标覆盖层）伪造登录窗窃取网银密码与助记词；同时持续记录按键、剪贴板与锁屏结构——Klopatra 运营人员将受害者九宫格图案与 PIN 手动标注在 C2 `bot_notu` 字段，Mirax 通过 `getKeyguardInfo` / `getLockStatus` 回传锁屏 PIN 长度、图案结构与生物识别配置。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Mirax 获取无障碍服务后，立即向受害者渲染自定义 HTML 页面提示「安装未成功（installation was not successful）」，同时后台利用系统导航与覆盖层掩盖授权与持久化动作。
> * Albiriox 远程控制期间可按需投送虚假「系统更新（System Update）」覆盖层，或在监测到 400 余款内置目标金融/加密应用启动时弹出诱导输入账号密码或钱包助记词的通用覆盖表单。

#### 阶段 4：充电熄屏零亮度夜间盗刷与住宅代理寄生（窃密、盗刷与收割）

* **行为序列与强迫交互**：
  1. **Klopatra 充电熄屏夜间自动接管（ODF）**：运营商偏好在受害者夜间熟睡且手机连接充电器时发起人工接管。木马先轮询 `BatteryManager`（确认处于充电状态）与 `PowerManager.isInteractive()`（确认屏幕已熄灭且无交互）；随后下发 `action_blackscreen` 将屏幕亮度设为 `0.0f` 并覆盖纯黑遮罩（`R.drawable.blsc` 或附带虚假提示文案），使手机外观与关机/息屏无异。接着调用从 `bot_notu` 提取的密码执行 `unlock_pin` 解锁设备，再以 `open_app` 拉起银行应用，通过隐蔽 VNC（`start_hvnc`）人工添加收款人并连续发起即时转账（曾出现单笔 €7,000 转账尝试记录）。
  2. **Albiriox 绕过 `FLAG_SECURE` 的隐蔽操作**：在受害者设备运行受 `FLAG_SECURE` 保护禁止截屏录屏的金融应用时，切换至基于无障碍节点树的 `AC VNC` 实时重构界面并叠加全黑遮罩（`black_blank_screen`）或假系统更新页执行设备端转账。
  3. **Mirax SOCKS5/Yamux 住宅代理变现**：在常规动态 HTML 覆盖层与 VNC 盗刷之外，通过专用 WebSocket 通道（端口 `8445 /tunnel`）结合 SOCKS5 与自定义 Yamux 多路复用协议，将受害者设备转化为住宅出口代理节点以绕过银行地理围栏与反欺诈风控；即使受害者拒绝无障碍授权，只要保留后台运行权限仍可维持代理节点变现。
* **真实诱骗原话 / 界面文案**：

> **【黑屏/伪更新遮罩原文转述话术】**
> * Klopatra（`action_blackscreen`）与 Mirax（`blackScreen_updating`）在后台实施远控转账时，可在纯黑遮罩界面叠加虚假「正在更新 / 提示消息（fake updating message）」以打消受害者疑虑；Albiriox 亦可切换 `"System Update"`（系统更新）遮罩页掩护后台操作。

---

### 真实样本静态逆向与代码对抗特征

* **商业级保护壳与原生层逻辑下沉**：Klopatra 中期版本引入商业软件保护套件 `Virbox` 并结合 C/C++ 原生库隐藏核心远控指令，后期进一步叠加 `NP Manager` 字符串加密及反调试、模拟器检测与运行时完整性校验；Mirax 与 Albiriox 的地下 MaaS 构建器均集成 `Virbox` 与 `Golden Encryption`（`GoldCrypt`），并通过将加密 `.dex` 隐藏于非常规深层目录路径（RC4 解密）与 `res/raw/` 二次加载（XOR 解密）规避静态扫描。
* **无障碍节点树重构绕过防截屏保护**：针对现代金融与加密应用普遍启用的 `FLAG_SECURE` 防录屏机制，Albiriox 在常规视频流 VNC 之外提供 `AC VNC` 模式，直接读取无障碍树节点与界面文本结构重构屏幕视图，在不触发截屏保护的前提下实现实时交互控制。
* **多通道协议与语言/运营指纹**：Klopatra 源码函数（如 `ArkaUcKomutIsleyicisi`）及 C2 JSON 字段（`etiket`、`favori_durumu`、`bot_notu`）呈现明确土耳其语特征；Mirax 采用三端口 WebSocket（`8443/control`、`8444/data`、`8445/tunnel`）经由 C2 Gate 网关转发，并内嵌轻量级 Yamux 多路复用代理模块；Albiriox 通过明文 TCP Socket 与 JSON 心跳包（`sendHandShake`、`ping`/`pong`）通信。
* **端侧防御启示**：端侧检测需突破纯静态 APK 签名/哈希匹配（针对日更重打包与多层加壳），重点监测“非商店侧载释放器索取 `REQUEST_INSTALL_PACKAGES` → 引导无障碍授权 → 运行期全黑低亮度遮罩（`screenBrightness = 0.0f`）叠加充电夜间静默解锁与自动化点击”的高危行为序列。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleafy Labs: Klopatra — Exposing a New Android Banking Trojan Operation (2025-09-30)](https://www.cleafy.com/cleafy-labs/klopatra-exposing-a-new-android-banking-trojan-operation-with-roots-in-turkey)
  * [Cleafy Labs: Mirax — A New Android RAT Turning Infected Devices into Potential Residential Proxy Nodes (2026-10-04)](https://www.cleafy.com/cleafy-labs/mirax-a-new-android-rat-turning-infected-devices-into-potential-residential-proxy-nodes)
  * [Cleafy Labs: Albiriox Exposed — A New RAT Mobile Malware Targeting Global Finance and Crypto Wallets (2025-11-27)](https://www.cleafy.com/cleafy-labs/albiriox-rat-mobile-malware-targeting-global-finance-and-crypto-wallets)
