# [事件] Kaspersky与Cyberint剖析SparkKitty跨端OCR窃密木马（2025-06与2026-07）：上架Google Play与App Store并滥用企业开发者工具分发假TikTok窃取相册助记词

- **追踪批次**：`Hop-162A`
- **涉及地区**：亚太（东南亚、中国）
- **披露/更新时间**：2026-07
- **§0 准入自检**：Kaspersky（2025-06）与Cyberint（2026-07）联合剖析跨Android/iOS的SparkKitty窃密木马（SparkCat演进版）：除渗透Google Play（SOEX超万次下载）与App Store（币coin）诱导相册权限借OCR扫描截图窃取钱包助记词外，还在钓鱼网页伪造App Store并滥用企业开发者工具分发木马化TikTok，兼具移动存储诱权与企业描述文件/签名分发诱骗特征。

## 1. 机制与诱骗面综述

综合Kaspersky 2025年6月23日与Cyberint 2026年7月26日发布的SparkKitty深度报告：继SparkCat之后，SparkKitty成为一年内第二款同时攻破Apple App Store与Google Play官方商店的跨端窃密木马，主攻东南亚与中国加密资产用户。在Android端，恶意模块嵌入Google Play上下载超10,000次的加密通讯应用`SOEX`；在iOS端则隐藏于App Store的`币coin`应用（将恶意代码混淆于`AFNetworking`与`libswiftDarwin.dylib`中），并同时搭建高仿App Store钓鱼页，滥用Apple企业级开发者分发工具（无需过官方商店审核）诱导受害者安装木马化TikTok与博彩应用。应用在登录或客服聊天环节诱导用户授予完整相册访问权限，随后通过内置OCR模块批量扫描相册截图精准提取加密货币钱包助记词与密码回传C2。

## 2. 端侧四阶段交互链

1. 受害者从Google Play下载`SOEX`、从App Store下载`币coin`，或在仿冒App Store钓鱼页按指引信任企业开发者证书安装木马化TikTok → 2. 应用在账号授权或“上传客服截图”场景下弹出引导，诱导用户授予“允许访问全部照片/媒体存储”权限 → 3. 获得相册权限后，恶意框架在后台静默遍历本地图片库并运行OCR光学字符识别，精准筛选含助记词、私钥或密码的截图 → 4. 筛选出的敏感截图与设备信息被静默上传至C2，导致受害者链上加密资产被迅速清空

## 3. 核心要点提炼

> SparkKitty证明即使不申请无障碍服务，仅凭“官方商店/企业分发伪装 + 诱导授予完整相册权限 + 本地OCR扫描助记词截图”即可完成高转化加密资产洗劫。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应强化Android Photo Picker单选最小授权替代全相册读取，并在静态审计中标记在加密/社交类App中暗藏OCR模型与全量相册遍历逻辑的异常SDK；3B Agent应对任何非官方商店网页引导安装企业证书版TikTok/钱包应用触发红色阻断，并提示用户切勿在相册中明文保存助记词截图。

## 5. 一手验证来源

- [Kaspersky has discovered SparkKitty: a new Trojan spy on App Store and Google Play](https://www.kaspersky.com/about/press-releases/kaspersky-has-discovered-sparkkitty-a-new-trojan-spy-on-app-store-and-google-play)
- [SparkKitty Malware: An Emerging Threat to Mobile Users - Cyberint](https://cyberint.com/blog/dark-web/sparkkitty-malware-an-emerging-threat-to-mobile-users/)
