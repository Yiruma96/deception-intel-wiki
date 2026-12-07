# [事件] ToxicPanda 2.0与GoldDigger安卓银行木马（2026-08）：349家金融机构覆盖、先索VPN权限阻断Play通信再夺无障碍与无线调试提权

- **追踪批次**：`Hop-160A`
- **涉及地区**：全球（16个国家与地区）
- **披露/更新时间**：2026-08
- **§0 准入自检**：Malwarebytes、Broadcom与Aviatrix 2026-08联合披露ToxicPanda 2.0升级版（联合GoldDigger）：目标由16家暴增至16国349+家银行/钱包，新增167条远控命令；经AWS桶侧载假安装流，先索取本地VPN权限定向阻断Google Play与Play Services通信（A8），再解密载荷索要无障碍、银行悬浮窗、PIN窃取与自动化无线调试提权（A1+A2+A5+A6）。

## 1. 机制与诱骗面综述

综合Malwarebytes、Broadcom与Aviatrix 2026年8月发布的ToxicPanda 2.0与GoldDigger深度威胁情报：ToxicPanda 2.0已完成全方位武器化升级，针对全球16个国家超过349家银行、加密货币与电子钱包应用实施端侧实时欺诈（On-Device Fraud, ODF），并扩展至167条远控命令（含WebSocket/RTMP实时画面控制、PIN捕获与自动化无线调试提权）。其最具杀伤力的权限诱导链条体现在Dropper阶段：攻击者通过AWS存储桶与替代商店分发伪装航司/购物App的侧载包，安装后呈现高仿真“假安装进度流”，首先诱导受害者批准本地**VPN权限**以构建定向流量黑洞——精准阻断Google Play与Google Play Services的云查杀与安全遥测通信，随后在“断网保护”掩护下解密内嵌核心载荷并诱导开启无障碍服务，彻底接管设备IP、会话与行为上下文完成无感金融盗刷。

## 2. 端侧四阶段交互链

1. 受害者经钓鱼广告或替代商店从AWS桶侧载安装伪装为航司、购物或安全工具的ToxicPanda 2.0 Dropper → 2. Dropper启动后呈现逼真的“正在配置安全安装环境”假安装界面，抢先拉起系统VPN授权框诱导用户点击确定 → 3. 获得本地VPN权限后，木马立即定向丢弃发往Google Play与Play Protect的校验流量，随后静默解密内嵌核心载荷并弹出分步引导索取无障碍服务权限 → 4. 无障碍权限到手后，ToxicPanda 2.0尝试自动化开启无线调试提权，针对349+家金融App投放悬浮窗、捕获锁屏与银行PIN并直接从受害者本机发起ODF盗刷

## 3. 核心要点提炼

> ToxicPanda 2.0开创了“先骗本地VPN权限掐断Play Protect云查杀（A8）→ 再解密载荷夺取无障碍与无线调试（A1+A2）”的先盲后打复合诱权范式。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需对新装侧载应用获取`VpnService`后定向阻断Google Play/系统安全云端域名的流量黑洞行为实施秒级熔断；SG应对具备假安装器UI+VPN+二次解密APK结构的Dropper直接阻断；3B Agent需严防同一应用连续诱导VPN+无障碍+无线调试三联高危授权。

## 5. 一手验证来源

- [ToxicPanda 2.0 can take over your Android phone and banking apps - Malwarebytes](https://www.malwarebytes.com/blog/mobile/2026/08/toxicpanda-2-0-can-take-over-your-android-phone-and-banking-apps)
- [ToxicPanda 2.0 Refines Overlay Attacks and Abuse of Accessibility Services - Broadcom](https://www.broadcom.com/support/security-center/protection-bulletin/toxicpanda-2-0-refines-overlay-attacks-and-abuse-of-accessibility-services)
- [ToxicPanda 2.0 & GoldDigger: Advanced Android Banking Malware Analysis 2026 - Aviatrix](https://aviatrix.ai/threat-research-center/toxicpanda-20-golddigger-android-banking-attacks-2026/)
