# [事件] ngCERT 官方预警 Mantax Otax 勒索窃密混合木马（2026-10）：设备管理器、无障碍、`MediaProjection` 与端内勒索对话链

- **追踪批次**：`Hop-179A`
- **涉及地区**：尼日利亚及全球（第三方文件共享侧载用户）
- **披露/更新时间**：2026-10-06
- **§0 准入自检**：符合 §0：官方 CERT 预警明确披露侧载 APK 依次诱导授予设备管理器、短信/通讯录/存储/相机及无障碍服务权限，滥用 `MediaProjection` 录屏并强弹端内勒索谈判界面。

## 1. 机制与诱骗面综述

2026 年 10 月 6 日，尼日利亚国家计算机应急响应小组（ngCERT）发布高危官方预警 `ngCERT-2026-090008`，披露新型 Android 勒索与间谍混合木马 Mantax Otax。该威胁完全通过第三方文件共享平台以侧载 APK 形式传播，安装后系统性诱导用户授予设备管理器（Device Administrator）、短信、通讯录、存储、相机及无障碍服务（`AccessibilityService`）等高危权限。除在 Android 9 及更早版本递归执行 AES 文件加密（追加 `.enc` 后缀）外，木马还滥用 `MediaProjection` 录屏截屏、静默调用前后摄像头拍照、窃取 OTP 验证码，并强制弹出端内聊天界面逼迫受害者进行勒索谈判。

## 2. 端侧四阶段交互链

1. **入口传播（第三方网盘侧载投递）**：攻击者借助第三方文件共享站点分发恶意 APK，绕过官方应用商店安全审查诱导用户手动放行未知来源安装。
2. **阶梯式权限收割（设备管理器 → 敏感数据 → 无障碍）**：首次运行后，界面连续请求激活设备管理器权限以建立防卸载壁垒，随后索取短信、通讯录、存储与相机权限，最终诱导开启 `AccessibilityService` 获取全局控制权。
3. **双线作案（`MediaProjection` 录屏窃密 + 旧版文件加密）**：在 Android 9 及以下设备递归加密照片、视频与文档并删除原文件（Android 10+ 因 Scoped Storage 受限）；全版本均利用 `MediaProjection` 录制屏幕、静默双摄拍照并拦截 SMS/OTP 一次性密码与聊天凭证。
4. **强制交互施压（端内勒索聊天界面）**：木马在终端前台锁定并拉起内置勒索谈判聊天窗口，结合已窃取的隐私照片与锁机控制向受害者持续施压索要赎金。

## 3. 核心要点提炼

- **勒索与间谍双形态打破 Scoped Storage 限制**：即便 Android 10+ 的分区存储限制了文件加密破坏力，Mantax Otax 仍依靠 `MediaProjection` 录屏、前后双摄偷拍与 OTP 拦截实现高额敲诈与金融变现。
- **设备管理器 + 无障碍双锁防卸载**：官方预警明确将二者列为该样本固化驻留与接管终端的核心权限组合。
- **端内强制聊天 UI 提升变现转化**：内置实时谈判界面替代传统静态勒索图，形成强迫交互闭环。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：针对同时声明 `BIND_DEVICE_ADMIN`、`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`CAMERA` 及 `MediaProjection` 请求的非官方侧载 APK 建立高危混合勒索规则。
- **HSDR（高危行为动态审计）**：监测前台异常拉起 `MediaProjection` 授权框后立刻触发无障碍自动点击“立即开始”的自授权行为，以及后台静默调用前后摄像头与批量重命名 `.enc` 文件操作。
- **page-tagger（端侧界面意图分类）**：识别连续轰炸式权限诱导弹窗、伪装系统激活的设备管理器引导页，以及全屏锁定的端内勒索谈判对话界面。
- **3B Agent（端侧多模态语义研判）**：结合权限申请序列与页面勒索话术/加密行为特征，在加密或录屏外传发生前自动阻断进程并指引撤销设备管理器权限。

## 5. 一手验证来源

- [MANTAX OTAX – NEW ANDROID HYBRID RANSOMWARE AND SPYWARE THREAT (ngCERT-2026-090008)](https://cert.gov.ng/index.php/advisories/mantax-otax-new-android-hybrid-ransomware-and-spyware-threat)
