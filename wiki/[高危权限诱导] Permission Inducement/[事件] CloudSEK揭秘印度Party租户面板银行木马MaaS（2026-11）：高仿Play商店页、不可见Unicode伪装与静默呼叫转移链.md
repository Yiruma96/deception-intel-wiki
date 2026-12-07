# CloudSEK揭秘印度Party租户面板银行木马MaaS（2026-11）：高仿Play商店页、不可见Unicode伪装与静默呼叫转移链

- **追踪批次**：`Hop-190A`（Android 高危权限诱导专项）
- **涉及地区**：印度 / 南亚
- **披露/更新时间**：2026-11-20
- **§0 准入自检**：具备完整App/界面诱骗环节（多租户平台快速生成高仿Google Play页面与不可见Unicode字符填充标签的信用卡/交通罚单/农业补贴APK，二阶段冒充Play Store安装并套取卡号/CVV/OTP与静默呼叫转移），具备四阶段交互链与端侧检测规则。

## 1. 机制与诱骗面综述

CloudSEK于2026年11月曝光名为“Party”的多租户Android银行木马租赁平台（托管50个租户账号，其中34个付费许可），面向印度银行客户大规模生成仿冒Google Play落地页与品牌化恶意APK。诱饵覆盖私营银行信用卡提额、交通e-challan罚单与农民收入补贴等场景。首阶段APK采用不可见Unicode字符填充应用名称（如`<BANK> CREDIT CARD`）且仅申请3项权限降低安装警惕，启动后XOR解密4.4MB内嵌资源并冒充Google Play Store（`com.android.vending`风格界面）诱导安装二阶段载荷，最终窃取全套银行卡与CVV、短信收件箱、证件照片并通过呼叫转移劫持电话验证，经WebSocket、Firebase与13个Telegram机器人实时回传。

## 2. 端侧四阶段交互链

1. **租户按需生成高仿Play落地页**：欺诈租户通过Party面板在数分钟内定制目标银行或政务主题的假Google Play页面，经短信与WhatsApp诱导受害者侧载首阶段APK。
2. **极简权限伪装与冒充Play Store二阶段安装**：首阶段应用利用不可见Unicode字符伪装标签并仅声明3项基础权限绕过警觉，运行后XOR解密4.4MB加密载荷并伪装成Play Store更新流程诱导安装二阶段恶意APK。
3. **金融表单凭证收割与短信/通话权限接管**：二阶段应用弹出信用卡核验表单采集卡号、CVV、出生日期、母亲姓名及证件照片，同时索取短信读取与通话管理权限。
4. **静默呼叫转移与多通道回传**：在后台下发静默呼叫转移指令拦截银行语音验证来电，并将全量OTP与短信箱经WebSocket C2、Firebase与Telegram Bot实时推送给租户。

## 3. 核心要点提炼

- “低权限首阶段APK + 不可见Unicode名称填充 + 冒充Play Store拉起二阶段安装”有效规避安装时权限预警。
- 平台化MaaS可在数分钟内更换品牌外壳与落地页，单点封禁URL收效甚微，需从控制层与端侧行为链协同拦截。
- 受害者事后需拨打`##002#`清除被恶意设置的全部呼叫转移规则，阻断语音2FA持续泄露。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对应用名称包含异常不可见Unicode控制字符、资源目录携带数MB高熵XOR载荷并拉起本地二阶段安装包的侧载APK执行强拦截。
- **HSDR（端侧行为检测）**：关联监测“极简权限首阶段侧载App -> 静默释放并请求安装二阶段APK -> 新装应用同时读取SMS并下发MMI呼叫转移指令”的完整杀伤链。
- **page-tagger（界面语义识别）**：识别非Google Play进程渲染的仿冒Play Store安装界面与索要银行卡号+CVV+母亲姓名的非官方金融表单。
- **3B Agent（端侧智能决策）**：发现侧载App在本地触发二阶段APK安装或发起`*21#`类呼叫转移指令时实时弹窗阻断，并提示用户核验官方应用商店包名。

## 5. 一手验证来源

- [Inside the 'Party' Panel: How Fraudsters Rent Android Banking Trojans to Target Indian Bank Customers - CloudSEK](https://www.cloudsek.com/blog/inside-party-panel-android-banking-trojan-targeting-indian-banks)
