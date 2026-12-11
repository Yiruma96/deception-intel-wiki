# [事件] Group-IB官方披露RemControl银行木马（2026-09）：AI编写覆盖页、假Play商店TVTap投递与30余家银行劫持链

* **攻击类型**：商业化 MaaS 银行木马高危权限诱导与动态覆盖层劫持（恶意广告引流假 Google Play 商店侧载 + 空洞本地 VPN 屏蔽 Google Play Protect + 每装一包动态重签名 + 滥用无障碍注入动态钓鱼覆盖层、实时推流与锁屏图案窃取）
* **活跃时间与地区**：2026 年 4 月出现钓鱼页内置图片 XMP 元数据（UTC+8，Windows 平台 Adobe Photoshop 生成），2026 年 5 月 12 日注册 C2 代理域名，2026 年 7 月 10 日注册假应用分发主域名，2026 年 7 月 19 日首批样本上传 VirusTotal，2026 年 9 月 23 日由 Group-IB 官方公开披露 · 覆盖西欧、中东与北美（意大利、法国、西班牙、波兰、葡萄牙、加拿大及海湾合作委员会 GCC 成员国；以意大利和法国为主攻目标，支持 30 余种语言具备跨区扩展能力） · 定量指标：已确认针对 **30 余家**零售银行定制动态钓鱼覆盖层，公开首批 **18 个样本**（9 个 Dropper、9 个 Payload）
* **涉事软件与样本**：
  * **恶意家族与行动归因**：`RemControl`（商业化 MaaS 安卓银行木马，内部应用类命名 `RemControlApp`，代理服务端自称 `RemControl Proxy`）；行动者标签 `UNKK`（硬编码 `Branding` 类 `AFF=UNKK`，活动标签含 `IT-NEW`/`IT-NEW4`、`FR-NEW`/`FR-NEW4`、`pt-v3`、`ARABIC2`/`ARABIC3`；与 2024 年 Medusa 银行木马 `UNKN` 联盟共享 `instal*tvtap*.apk` 投递惯例与 Telegram dead-drop 机制）
  * **仿冒诱饵与自签名主体**：伪装第三方流媒体应用 `TVTap`（`TVTap IPTV`）；Dropper 在端侧 Android Keystore 动态生成独立密钥签名，证书主体固定为 `CN=Android Debug, O=Android, C=US`
  * **分发域名与广告追踪**：假 Google Play 分发页 `hxxps[:]//tvtap-hd[.]app/`、`hxxp[:]//vpn[.]doneplay[.]site/`、`hxxp[:]//ff-de[.]shutgpt[.]ir/`、`hxxp[:]//vpn[.]askarzadeh[.]com/`、`hxxp[:]//cdn[.]dlmafi[.]top/`、`hxxp[:]//216[.]126[.]229[.]216/`；最终载荷下载接口 `hxxps[:]//tvtap-liveapp[.]com/dl.php`；页面内嵌 Meta Pixel ID `997470916598588` 与 `1909605966397328`
  * **C2 与基础设施**：Telegram dead-drop 频道 `hxxps[:]//telegram[.]me/ftestera`、`hxxps[:]//telegram[.]me/+Psyt04xu-cRjMTg0`（标记串 `numeraZZZas`）；C2 代理域名 `bnbnhura[.]top`（Cloudflare 后置 FastAPI）；操作员面板 `hxxps[:]//definatelynoone[.]com`、`hxxps[:]//157[.]90[.]179[.]116`
  * **高危权限**：`BIND_VPN_SERVICE`（Dropper 创建本地空路由 VPN 阻断 `com.android.vending`）、安装未知应用权限（会话式安装）、`Accessibility Service`（覆盖层注入、屏幕推流、UI 树采集、击键与图案锁捕获、多语言防卸载）
  * **样本 SHA-256 哈希**：
    * Dropper（9 个）：`76392303f28a7e6f1463a5fa04a19faf40d51d7be6619943a914482b0f3c7f0b`、`fa373aaa95ca512ba9595c3ab41bac892c8c79d4a31f5d74c2f3225b629de52e`、`45e16e56c81059f6758dced28a58256287785a8b0815577c1140293589aa2ae1`、`dd6d05ff31f64b9ca8ca9334a804dbee5917d6448acb026de4ca818017a04730`、`3b0c49ed1590bceffbefed150bb64545e69e792c5ad63578cc3bca5c5b96f2cb`、`19fef425c3a774e493526126a441a31971db8ac5af84c1d9eef15a272ba02ec1`、`54efee2665d3779f1be0d885409e29e6cd07fe944fa82e5d6eeb832264c7409d`、`cb29b6348ae4458b6b506f8de9336d0980bbfaf88b1d68be2771b57090d29889`、`1a992e2b36b2a9a77300b0b0fe7e9c20e127c8257fd203bb4b3eaf1e35e63ce7`
    * Payload（9 个）：`af2decf5c5cbff0c0460ab09ad3cff497c765e3cf61e6c45f4e3b5c6a103312c`、`28a09cd68b1f4212cc61bd2d44d03d55b8bcd7df284bab56cdae8507abc90e3c`、`c6e1235d5cd01a205a191ce48c3d68e9fea620671c0c069593027a0218fad5b0`、`95ec481745c64c385c60f6c812585e5060a50e38da44bc1a9f67da3921b1a50f`、`77ead085bae72b6cb1c33c55fbd7763c4d8050798c55af3132c3b904084eeb8a`、`ad2b019cf346b8b4e6b2174a95b1d897ce736087bd06066f31a9d7fd72283e9f`、`b714f590380e5be8233cd60a4f212d949aff27b3a980e6d644c84b0120dd25b3`、`648b34fa952a2806d9f4c272f8bfbadc45c0c370c3d7c2ff0c7ffbb015237ce1`、`5fff21af95bd38b8c11dd73342a55acb75e91ff1936ed0ccb06af28400ef87d4`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告引流至高仿 Google Play `TVTap` 商店页

* **行为序列与强迫交互**：
  1. 攻击者通过 Meta 广告平台投放恶意广告（页面嵌入两个 Meta Pixel 追踪标识），将搜索或浏览免费 IPTV 软件的用户引流至本地化语言（如意大利语）的仿冒 Google Play 商店页面。
  2. 页面根据访问者 `User-Agent` 与 IP 地理位置校验筛选目标区域移动端设备（如意大利移动 IP），放行后从 `hxxps[:]//tvtap-liveapp[.]com/dl.php` 下发伪装 `TVTap` 的 Dropper APK（`TVTap` 因未上架官方商店，用户更易接受外部下载）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒商店页面以本土化语言伪装 Google Play Store 中的 `TVTap`（`TVTap IPTV`）官方应用详情页，引导受害者点击页面安装按钮下载恶意 APK（原文截图以意大利语界面展示，未单独转录页面逐字段落）。

#### 阶段 2：假更新引导、本地 VPN 屏蔽 Play Protect 与诱骗无障碍授权

* **行为序列与强迫交互**：
  1. Dropper 启动后加载基于 WebView 的伪造 `TVTap` 应用更新界面，诱导受害者点击安装按钮。
  2. 点击后 Dropper 按序执行三步规避与安装动作：首先申请 `BIND_VPN_SERVICE` 权限建立本地空洞 VPN 隧道，将 Google Play 商店（`com.android.vending`）流量加入屏蔽列表以阻断 Play Protect 实时扫描；其次在 Android Keystore 现生密钥动态重签名内置 Payload；最后请求安装未知应用权限，通过 `PackageInstaller.SessionParams` 安装并拉起 RemControl 主载荷。
  3. Payload 首次启动即引导受害者开启 Android 无障碍服务（Accessibility Service），获取设备全局 UI 读写与手势注入能力。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Dropper 启动后在 WebView 中展示伪造的 `TVTap` 更新引导界面，诱使受害者点击安装并连续放行 VPN 权限、未知应用安装权限及最终 Payload 请求的 Android 无障碍服务权限（原文未披露更新弹窗与权限引导页的逐字文本）。

#### 阶段 3：30 余家银行动态覆盖层劫持、实时推流与锁屏图案窃取

* **行为序列与强迫交互**：
  1. 木马通过无障碍事件监听前台包名，一旦匹配 C2 下发的 30 余家目标银行列表，立即弹出全屏 WebView 覆盖层完全遮蔽真实银行界面；覆盖 HTML 由代理端 `/overlay/{result_id}` 动态下发，本地不留存静态钓鱼模板。
  2. 覆盖页依据目标银行定制（含多步骤交互表单），窃取银行 PIN 码、网银登录码及银行卡有效期；受害者提交后向 `/overlay/{result_id}` 发起 POST，服务端返回调用 `Android.close()` 的页面关闭覆盖层，使真实银行界面重新浮现以掩人耳目。
  3. 与此同时，木马利用 `AccessibilityService.takeScreenshot()` 将屏幕编码为可调帧率/对比度的 WEBP 帧经 WebSocket 实时推流，并同步以结构化 JSON 连续回传完整 UI 节点树，同时记录全应用击键、焦点与文本变更，且针对 AOSP、小米 MIUI、华为、OPPO ColorOS、三星 One UI、一加等 10 种主流 OEM 锁屏界面采集九宫格节点坐标以还原解锁图案。
* **真实诱骗原话 / 界面文案**：原文未披露各家银行覆盖层内具体的本地化表单提示文本（确认诱导输入项目包含银行 PIN、移动银行验证码与卡片有效期）。

#### 阶段 4：30 余种语言自保护防卸载与 MaaS 面板远控盗刷

* **行为序列与强迫交互**：
  1. 木马持续监测无障碍事件，一旦发现受害者导航至应用管理、无障碍设置或恢复出厂设置界面（内置逾 30 种语言本地化界面关键字），立即自动触发全局返回（Back）操作强行退出设置页阻止卸载与撤权。
  2. 操作员通过 MaaS 管理面板（支持多联盟分润追踪、VNC 逐帧回放、自动化宏脚本及按包名/图标/无障碍标签定制出包）调用 `input_*` 系列无障碍注入手势与文本，配合已窃取的锁屏图案与银行凭据在受害者本机实时完成资金划转；亦可下发 `start_blank_overlay` 展示带自定义图文提示的黑屏遮罩掩护后台操作。
* **真实诱骗原话 / 界面文案**：原文未披露 `start_blank_overlay` 遮罩及防卸载阶段针对受害者的特定欺骗话术。

---


![阶段 3 实景（报告原图）：RemControl 安装后弹出伪装 TvTap 的无障碍配置引导页并触发 Android 系统完全控制权限请求弹窗](../../../../assets/report_screenshots/p1_perm/www-infosecurity-magazin-c3c48bd4fe_dbad6664.png)

### 真实样本静态逆向与代码对抗特征

* **隐蔽投递与对抗查杀机制**：字符串采用 Base64 编码加硬编码密钥 XOR 混淆；新版 Payload 配备自定义 DEX 加壳器，从当前 APK 签名证书派生解密密钥以绑定特定安装实例；结合 Dropper 端侧动态密钥重签名（固定主体 `CN=Android Debug, O=Android, C=US`）与本地 VPN 屏蔽 `com.android.vending`，有效对抗哈希黑名单与云端安装校验。
* **Telegram Dead-Drop 与双通道 C2 架构**：启动后轮询读取 Telegram 频道 HTML，检索双次出现的标记串 `numeraZZZas`，对夹取密文进行 Base64-URL 解码并以标记串 SHA-256 哈希的前后 16 字节分别作为密钥和 IV 执行 AES-128-CBC 解密以获取代理域名 `bnbnhura[.]top`；主信道采用 WebSocket（携带 `cmd`/`udid`/`rid`/`data` JSON 信封，20 秒心跳、1–30 秒指数退避重连），异常时降级至 `/api` HTTP POST。核心指令涵盖设备注册同步（`reg`/`log`/`apps_report`）、动态覆盖管理（`start_overlay`/`start_blank_overlay`）、屏幕及 UI 树双流捕获（`screen_start`/`screen_set_modes`）、无障碍手势输入（`input_tap`/`input_text`/`input_fill_id`）及网络阻断/防篡改开关（`set_app_blocklist`/`set_tamper_guard`）。
* **AI 辅助构建欺诈基建实证**：暴露的 FastAPI 代理与面板 API 文档将银行覆盖层及凭据提交接口描述为 `"quiz answers"`（测验答题），将远控接口称为 `"parental-monitoring"`（家长监控），甚至将受害者标注为 `"person staring at the quiz"`；其中一处生产环境钓鱼页 HTML 末尾直接残留了 AI 助手的完整代码修改说明与后续调整询问原文，部分覆盖文件还留有俄语注释及 UTC+8 时区 Photoshop XMP 图片元数据。
* **防御要点**：识别并阻断通过 `BIND_VPN_SERVICE` 将 `com.android.vending` 加入阻断名单的异常应用；拦截非官方商店渠道安装包引导开启无障碍与动态覆盖银行窗口的链路；在系统设置关键页（应用卸载、无障碍、恢复出厂）限制第三方无障碍服务的全局返回拦截能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [RemControl: AI Built the Overlays. Victims Lose their PINs | Group-IB Blog](https://www.group-ib.com/blog/remcontrol-android-banking-trojan)
* [RemControl Banking Trojan Gives Attackers Machine-Readable UI Maps, Pattern Lock Capture & Full-Screen Overlays Across 30+ Banks - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/banking-trojan-remote-control)
* [RemControl Android Banking Malware: Local VPN Null-Routing Google Play Protect & Per-Install Certificate Signing - Broadcom Security Center](https://www.broadcom.com/support/security-center/protection-bulletin/remcontrol-android-banking-malware)
* [RemControl Expands Android Banking Fraud Capabilities - Zimperium](https://zimperium.com/blog/mobile-threat-watch/remcontrol-expands-android-banking-fraud-capabilities)
