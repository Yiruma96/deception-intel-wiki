# [事件] Cleafy剖析Vultur安卓银行木马Google Play潜伏链：假应用更新诱导未知来源侧载、无障碍控屏与“不兼容已移除”假提示掩护

- **追踪批次**：`Hop-162A`
- **涉及地区**：全球
- **披露/更新时间**：2022-04
- **§0 准入自检**：Cleafy Labs剖析Vultur银行木马经典两阶段Google Play潜伏诱导链：先借干净Dropper上架官方商店并从PNG图片提取加密DEX，随后弹窗持续催促“应用更新”诱导开启未知来源安装Vultur，夺取无障碍服务后故意弹出“该更新与当前Play商店不兼容将被移除”假告警+Toast麻痹受害者（A1+A2+A6）。

## 1. 机制与诱骗面综述

依据Cleafy Labs发布的《The Android Malware's Journey: From Google Play to banking fraud》技术分析：Vultur是较早将实时录屏与VNC远控引入Android银行木马的代表家族，其多阶段社工UI设计极具教科书意义。攻击者先在Google Play上架外观干净的Dropper应用（将加密二阶段DEX藏匿于PNG图片中并在解密后立即擦除磁盘痕迹、内置反模拟器检测）；受害者安装后，Dropper持续弹出逼真的“需要安装最新应用更新”对话框，诱导用户开启“安装未知应用”权限并手动确认安装真正的Vultur银行木马；Vultur启动后先诱导开启无障碍服务，得手后立刻展示一条极具迷惑性的假系统弹窗——“This update is incompatible with the current version of the Play Store and will be removed”（此更新与当前Play商店版本不兼容并将被移除）并配合短暂Toast提示，让受害者误以为软件安装失败已自动卸载，从而安心放下手机任其长期潜伏录屏盗刷。

## 2. 端侧四阶段交互链

1. 受害者从Google Play下载伪装正常的Dropper应用，应用在后台从内置PNG图像解密提取核心加载逻辑并躲过静态审查 → 2. Dropper反复弹出高仿真“官方应用需立即更新”提示框，诱导受害者开启安装未知来源权限并侧载安装二级Vultur APK → 3. Vultur启动后弹出权限引导窗骗取无障碍服务与录屏远控能力 → 4. 权限落袋瞬间，Vultur故意弹出“更新与Play商店不兼容并将被移除”的虚假报错弹窗与Toast，制造“已卸载”假象掩护后台长期窃密

## 3. 核心要点提炼

> “官方商店干净Dropper → 持续假更新诱导未知来源侧载 → 得手后弹‘不兼容已自动移除’假报错麻痹用户”是A2/A1多阶段隐蔽驻留的经典心理战套路。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应严控Play商店上架的普通工具类App申请`REQUEST_INSTALL_PACKAGES`并引导安装外部非Play签名APK；page-tagger与3B Agent应对第三方App内弹出“更新与当前Play商店不兼容将被移除”类伪系统报错（实际仍在后台持无障碍权限运行）直接揭穿告警并引导彻底卸载。

## 5. 一手验证来源

- [The Android Malware's Journey: From Google Play to banking fraud - Cleafy Labs](https://www.cleafy.com/cleafy-labs/the-android-malwares-journey-from-google-play-to-banking-fraud)
