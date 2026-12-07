# Unit 42剖析BadPack篡改APK文件头反分析手法（2024-07）：BianLian与Cerberus银行木马逃避静态扫描链

- **追踪批次**：`Hop-195A`（Android 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2024-07-16
- **§0 准入自检**：具备完整App/界面诱骗环节（以BianLian、Cerberus等高危银行木马为代表的3,000余份Android恶意样本采用BadPack篡改PKZip/APK文件头绕过静态查杀与反编译工具，保障侧载后顺利在真机运行并展开无障碍与银行覆盖页诱导），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Palo Alto Networks Unit 42于2024年7月深入剖析了被称为`BadPack`的Android恶意APK反分析与免杀封装手法（结合Zimperium统计，已有超过3,000份Android恶意样本采用此类多技术组合对抗检测，广泛见于`BianLian`、`Cerberus`等主流银行木马家族）。攻击者刻意篡改APK底层PKZip文件头中的压缩方式、长度字段或加密标志位，致使常规静态安全扫描器、反编译工具（如Jadx）与自动化沙箱在解析APK清单及DEX时报错失败，而Android系统原生安装器与运行时对畸形ZIP头具备宽容解析能力，从而使恶意银行木马顺利侧载落地并展开无障碍权限与覆盖页诱骗。

## 2. 端侧四阶段交互链

1. **BadPack畸形文件头封装银行木马**：攻击者对BianLian、Cerberus等银行木马APK的PKZip/Manifest结构实施畸形篡改，使其逃避传统网关与静态杀软扫描。
2. **利用Android安装器宽容度顺利侧载**：受害者受钓鱼链接诱骗下载安装畸形APK，系统宽容解析机制正常完成安装流程。
3. **运行期展开无障碍与悬浮窗诱导**：落地后的银行木马按常规流程弹出仿冒更新或安全核验引导页，诱骗用户授予无障碍服务与覆盖权限。
4. **触发金融覆盖页与远控盗刷**：权限到位后监测银行App启动并叠加钓鱼覆盖界面，截获登录凭据与SMS验证码完成资金窃取。

## 3. 核心要点提炼

- `BadPack`精准利用“安全分析工具严格遵循ZIP规范”与“Android运行时宽容解析畸形ZIP头”之间的解析差异（Parser Differential）实现大规模免杀。
- 直接服务于BianLian、Cerberus等高危银行木马家族，使超3,000份侧载样本绕过前置静态查杀进入端侧诱导环节。
- 端侧安全引擎必须采用与Android `libziparchive`/ART一致的容错解析策略，并将“畸形ZIP头/非法压缩标志”本身列为高危风险信号。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：在端侧静态与云端扫描引擎中集成APK畸形ZIP结构容错解析器，对存在`BadPack`篡改文件头特征的侧载APK直接赋高危权重拦截。
- **HSDR（端侧行为检测）**：对带有异常打包结构却成功安装的侧载App实施运行时重点追踪，一旦请求无障碍或悬浮窗权限立即触发强阻断。
- **page-tagger（界面语义识别）**：在运行时独立基于屏幕UI视觉与语义识别BianLian/Cerberus的假银行覆盖页与无障碍引导窗，不受底层APK打包畸形影响。
- **3B Agent（端侧智能决策）**：检测到来自非官方渠道且文件结构被刻意篡改（BadPack特征）的APK准备安装时，主动弹窗警示其存在反查杀银行木马风险。

## 5. 一手验证来源

- [Beware of BadPack: One Weird Trick Being Used Against Android Devices - Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/ja/apk-badpack-malware-tampered-headers/)
