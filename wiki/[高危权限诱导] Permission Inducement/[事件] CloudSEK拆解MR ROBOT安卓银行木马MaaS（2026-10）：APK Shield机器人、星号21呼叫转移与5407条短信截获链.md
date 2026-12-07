# CloudSEK拆解MR ROBOT安卓银行木马MaaS（2026-10）：APK Shield机器人、星号21呼叫转移与5407条短信截获链

- **追踪批次**：`Hop-190A`（Android 高危权限诱导专项）
- **涉及地区**：印度 / 南亚
- **披露/更新时间**：2026-10-28
- **§0 准入自检**：具备完整App/界面诱骗环节（借助APK Shield Telegram机器人与假Play Store“Shoot URL”页分发36款仿冒银行/水电燃气/RTO罚单APK，安装后隐藏桌面图标并弹出HTML钓鱼覆盖页套取Aadhaar/PAN/CVV/ATM PIN/UPI，附加假核验费验证卡密），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

CloudSEK于2026年10月曝光面向印度银行用户的商业化Android恶意软件即服务（MaaS）平台“MR ROBOT”。主运营方通过“APK Shield”Telegram机器人与v7.0 Web面板向租户按需生成混淆木马，涵盖约36款仿冒公私营银行、水电燃气缴费、话费充值及RTO交通罚单的伪装模板。仅单个被追踪租户便在153台受感染低端安卓设备上截获了5,407条短信。样本经假Play Store样式的“Shoot URL”页面侧载，安装后无桌面启动图标实现隐身，通过HTML钓鱼覆盖页完整收割Aadhaar、PAN、银行卡号/CVV、ATM PIN、UPI PIN与网银凭据，并以虚假“核验费”步骤验证卡片有效性，同时复用隐藏`*21#`呼叫转移规避电话2FA，经Firebase Realtime Database与Telegram双通道外泄。

## 2. 端侧四阶段交互链

1. **假Play商店页与即时通讯分发**：租户经“APK Shield”机器人定制品牌化APK并通过假Play Store“Shoot URL”落地页及WhatsApp/SMS链接诱导低端安卓机主侧载。
2. **轻量化Dropper释放与隐藏桌面图标**：轻量投递器（`com.apkshield.*`）完成恶意载荷部署后移除桌面启动器图标，使应用在受害者主屏“消失”以延缓卸载。
3. **全要素HTML钓鱼覆盖与假核验费确认**：渲染高仿金融与政务HTML覆盖页，连续诱导输入Aadhaar、PAN、银行卡全要素、ATM PIN、UPI PIN与网银密码，并借助虚假“核验费”流程验证卡片可用性。
4. **短信全量窃取与隐藏`*21#`呼叫转移**：截获全量银行短码OTP（单租户5,407条/153机）并通过隐藏`*21#`无条件呼叫转移劫持语音2FA，将窃密记录同步回传Firebase实时数据库与Telegram。

## 3. 核心要点提炼

- 平台级MaaS通过按租户分配`APP-XXXX-XXXX`许可码（如`SKY-APP-2026-X9F3`）与独立自签名证书体系运作，呈现出高度商业化与规模化特征。
- 与Zimperium披露的RedWing MaaS共享Telegram机器人混淆构建及隐藏`*21#`呼叫转移反2FA手法，印证印度金融木马生态高度模块化复用。
- 无桌面图标隐身叠加预算机普及率高的特征，使普通用户在资金被盗前极难察觉后台常驻。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对无`MAIN/LAUNCHER`图标却声明`READ_SMS`/`CALL_PHONE`权限的侧载金融与水电缴费APK实施安装前高危拦截，并关联追踪`MRROBOT`等自签名证书簇。
- **HSDR（端侧行为检测）**：监控新装侧载应用在后台调用`ACTION_CALL`静默拨打`*21#`类MMI呼叫转移码，以及批量读取银行短码短信后写入Firebase Realtime Database的行为链。
- **page-tagger（界面语义识别）**：识别HTML WebView钓鱼页中同时索要Aadhaar、PAN、CVV、ATM PIN与UPI PIN及“小额核验费”的复合金融诈骗模板。
- **3B Agent（端侧智能决策）**：在检测到非官方银行App尝试触发无条件呼叫转移或隐藏自身桌面入口时立即弹出红色防诈告警并引导一键清理。

## 5. 一手验证来源

- [Inside "MR ROBOT" - Anatomy of a Malware-as-a-Service Operation Targeting Indian Bank Customers - CloudSEK](https://www.cloudsek.com/blog/inside-mr-robot-malware-as-a-service-targeting-indian-bank-customers)
