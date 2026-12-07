# CYFIRMA披露印度KYCShadow假实名核验木马（2026-04）：本地VPN流量劫持叠加OTP与金融凭证收割链

- **追踪批次**：`Hop-192A`（Android 高危权限诱导专项）
- **涉及地区**：印度 / 南亚
- **披露/更新时间**：2026-04-24
- **§0 准入自检**：具备完整App/界面诱骗环节（KYCShadow借即时通讯渠道分发假KYC实名核验APK，通过欺骗性金融核验界面窃取凭证与OTP，并诱导开启本地VPN服务实施全机流量拦截与规避检测），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

CYFIRMA于2026年4月披露面向印度银行用户的Android恶意软件家族`KYCShadow`（评估与早期RTO e-Challan欺诈团伙共享工具与基础设施，主C2为`jsonapi[.]biz`）。该家族通过即时通讯平台散播“银行账户KYC即将过期/需紧急更新”话术诱骗侧载恶意APK，在应用内渲染高仿银行实名核验（KYC）界面套取金融凭证与短信OTP；同时将关键C2端点与加密配置从早期Base64升级至Native层隐藏，并引入本地VPN（`VpnService`）流量操纵与拦截技术，借诱导用户同意“网络连接请求”弹窗接管整机网络通信以规避安全检测。

## 2. 端侧四阶段交互链

1. **假KYC紧急更新社工引流**：受害者在WhatsApp/短信中收到“账户KYC失效将冻结”的恐吓通知，点击下载安装`KYCShadow`恶意APK。
2. **本地VPN连接授权与短信权限诱导**：应用启动后以“建立安全加密银行核验通道”为由弹出系统VPN连接确认框（`VpnService`），并同步索取短信读取等高敏权限。
3. **高仿KYC表单收割金融凭证与OTP**：用户在欺骗性KYC核验界面录入银行卡号、登录凭据与身份信息，后台同步截获实时OTP短信。
4. **本地VPN流量操纵与加密回传**：借本地VPN接管并过滤设备网络流量规避安全软件告警，同时将窃取的凭据、设备标识与日志加密POST至`jsonapi[.]biz`。

## 3. 核心要点提炼

- 典型“金融KYC实名核验诱饵 + Android本地VPN黑洞/流量拦截（A8）”复合手法，显著提升网络层对抗能力。
- 配置隐藏从简单Base64演进至Native `.so`原生代码封装，专门针对传统静态特征提取做对抗升级。
- 金融实名核验类App申请系统`VpnService`权限存在明显语义背离，是端侧高置信度拦截锚点。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对非官方来源侧载、品牌宣称银行/KYC服务却声明`BIND_VPN_SERVICE`与`READ_SMS`的APK执行安装阻断。
- **HSDR（端侧行为检测）**：监控非VPN分类侧载应用建立本地TUN虚拟网卡拦截全机流量，并同步读取银行OTP短信向未知接口（如`jsonapi[.]biz`）外发加密POST的行为链。
- **page-tagger（界面语义识别）**：识别“KYC即将过期/立即核验账户”类高仿金融表单页，以及在弹出系统“网络连接请求（VPN）”前出现的“开启安全通道”诱导话术。
- **3B Agent（端侧智能决策）**：在用户为仿冒银行/KYC核验App点击同意系统VPN授权弹窗时触发强阻断提醒，明确告知正规银行绝不会要求建立系统级VPN。

## 5. 一手验证来源

- [KYCShadow: An Android Banking Malware Exploiting Fake KYC Workflows for Credential and OTP Theft - CYFIRMA](https://www.cyfirma.com/research/kycshadow-an-android-banking-malware-exploiting-fake-kyc-workflows-for-credential-and-otp-theft/)
