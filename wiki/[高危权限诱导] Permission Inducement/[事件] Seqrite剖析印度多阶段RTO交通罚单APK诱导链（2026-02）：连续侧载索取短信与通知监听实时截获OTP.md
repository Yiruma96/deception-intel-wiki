# Seqrite剖析印度多阶段RTO交通罚单APK诱导链（2026-02）：连续侧载索取短信与通知监听实时截获OTP

- **追踪批次**：`Hop-189A`（Android 高危权限诱导专项）
- **涉及地区**：印度 / 南亚
- **披露/更新时间**：2026-02-04
- **§0 准入自检**：具备完整App/界面诱骗环节（仿冒印度RTO交通管理与mParivahan罚单核验界面，分阶段诱导安装二级APK并索取SMS、通话记录、通知监听与存储权限），具备四阶段行为序列与端侧防护落地。

## 1. 机制与诱骗面综述

Seqrite于2026年2月披露一起针对印度用户的多阶段RTO（区域交通办公室）与eChallan罚单主题Android恶意软件活动。相较早期单阶段仿冒`NextGen mParivahan`样本，该活动升级为模块化多阶段APK链：一阶段样本先执行隐蔽变现与环境试探，待用户被诱导安装二阶段APK后终止一阶段挖矿并移交控制权。应用界面以“核验身份或结清待缴交通罚单”为话术，诱导用户授予短信、通话记录、通知监听（Notification Listener）与存储权限，实时回传银行通知、OTP验证码及Aadhaar/PAN等身份资料至结构化JSON后台。

## 2. 端侧四阶段交互链

1. **政务罚单诱饵与首阶段侧载**：攻击者借短信或社交群组散播“未缴交通罚单（eChallan）”通知，诱导用户下载安装仿冒印度RTO/mParivahan的一阶段恶意APK。
2. **多阶段链式安装诱导**：一阶段App在后台运行隐蔽模块，同时以“完整核验/更新组件”为由引导用户顺序安装二阶段独立APK，安装完成后接管控制权并停止一阶段任务。
3. **多维敏感权限批量索取**：二阶段界面要求用户“验证身份或缴清罚单”方可继续，连续诱导开启SMS读取、通话记录、通知监听（`NotificationListenerService`）与存储访问权限。
4. **OTP实时截获与金融身份收割**：持续抓取银行交易提醒、一次性验证码、Aadhaar/PAN证件信息与设备元数据，以结构化JSON回传C2面板，支撑网银接管、SIM卡调换与贷款欺诈。

## 3. 核心要点提炼

- 采用“分阶段独立APK顺序安装”架构拆分恶意特征，规避单一APK静态查杀并提升感染留存率。
- 同时索取短信读取与通知监听双通道权限，即使银行改用App推送而非短信下发OTP仍可被实时拦截。
- 暴露的后台证实其已演进为集实时设备控制、数据归档与金融/社交账号接管于一体的综合欺诈平台。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对具备`REQUEST_INSTALL_PACKAGES`能力且在运行后短时间内连续触发本地二阶段APK安装的政务仿冒应用实施强制阻断。
- **HSDR（端侧行为检测）**：监控新装侧载应用同时注册`NotificationListenerService`与`READ_SMS`并在后台向未知端点回传结构化JSON的复合高危链。
- **page-tagger（界面语义识别）**：识别“待缴罚单/身份核验”类政务表单页与连续权限索取弹窗，检测页面索要Aadhaar/PAN及金融通知权限的异常组合。
- **3B Agent（端侧智能决策）**：在用户准备为非官方来源交通服务App开启“通知使用权”时触发高风险预警，明确告知该权限可读取全部银行验证码通知。

## 5. 一手验证来源

- [Inside a Multi-Stage Android Malware Campaign Leveraging RTO-Themed Social Engineering - Seqrite](https://www.seqrite.com/blog/inside-a-multi-stage-android-malware-campaign-leveraging-rto-themed-social-engineering/)
