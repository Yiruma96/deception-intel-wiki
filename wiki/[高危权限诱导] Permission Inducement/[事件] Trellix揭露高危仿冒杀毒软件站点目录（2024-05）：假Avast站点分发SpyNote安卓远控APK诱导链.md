# Trellix揭露高危仿冒杀毒软件站点目录（2024-05）：假Avast站点分发SpyNote安卓远控APK诱导链

- **追踪批次**：`Hop-195A`（Android 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2024-05-23
- **§0 准入自检**：具备完整App/界面诱骗环节（攻击者搭建仿冒Avast等主流杀毒软件的虚假官方下载站，利用用户搜索安全软件的信任心理诱导侧载恶意Avast.apk，实为Trojan.Android.SpyNote远控木马诱导开启无障碍与监控权限），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Trellix研究团队于2024年5月揭露一批大规模仿冒知名杀毒软件官网的恶意软件托管站点目录，覆盖Avast、Malwarebytes与Trellix等安全品牌。面向移动端的攻击链路中，假冒Avast下载站向Android访客投递名为`Avast.apk`的恶意安装包，经分析实为高危Android远控与间谍木马家族`SpyNote`（`Trojan.Android.SpyNote`）。此类以“安全杀毒软件”名义实施的逆向社工，使受害者在安装后更容易听信“开启全面防护需要无障碍、短信、通话与设备管理权限”的诱导话术，进而将整机控制权拱手让人。

## 2. 端侧四阶段交互链

1. **假杀毒软件官网SEO/广告引流**：受害者在搜索引擎寻找手机杀毒防护工具时误入高仿Avast官方界面的钓鱼下载站。
2. **侧载伪装`Avast.apk`（实为SpyNote）**：点击“免费下载Android安全版”后直接绕过Google Play侧载安装`Avast.apk`。
3. **以“开启实时防病毒扫描”为名索取全量高危权限**：假杀毒界面引导用户依次授予无障碍服务、短信读取、通话记录、麦克风及后台保活权限以“激活实时查杀”。
4. **SpyNote远控接管与隐私窃密**：获得权限后建立远控通道，实施键盘记录、短信OTP截获、屏幕监控与金融App凭据窃取。

## 3. 核心要点提炼

- “仿冒知名杀毒软件”是移动端权限说服率最高的逆向社工伪装之一：安全软件申请高权限在普通用户认知中显得“合情合理”。
- 同一黑产站点网络同时面向Windows投递Lumma/StealC窃密器、面向Android投递SpyNote，体现跨端流量变现体系。
- 严格核验安全类App的官方应用商店来源与数字签名，是阻断假杀毒木马的根本防线。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对非Google Play来源但包名、图标或应用名仿冒Avast、Malwarebytes等知名安全厂商的APK执行强制高危拦截。
- **HSDR（端侧行为检测）**：监控侧载“安全/杀毒”类应用在获权后反常连接未知远控端口、窃取SMS/通讯录并隐藏后台驻留的SpyNote行为链。
- **page-tagger（界面语义识别）**：识别非官方域名渲染的假杀毒软件官网下载页，以及App内借“开启病毒实时防护”诱导开启无障碍权限的欺诈页面。
- **3B Agent（端侧智能决策）**：当用户试图从浏览器下载安装名为`Avast.apk`等未知签名安全App时立即阻断，引导至官方应用市场核验正版。

## 5. 一手验证来源

- [A Catalog of Hazardous AV Sites – A Tale of Malware Hosting - Trellix](https://www.trellix.com/blogs/research/a-catalog-of-hazardous-av-sites-a-tale-of-malware-hosting/)
