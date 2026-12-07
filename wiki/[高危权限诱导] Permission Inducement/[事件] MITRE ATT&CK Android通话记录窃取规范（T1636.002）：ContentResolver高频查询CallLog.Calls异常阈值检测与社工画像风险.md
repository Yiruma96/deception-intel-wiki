# [事件] MITRE ATT&CK Android通话记录窃取规范（T1636.002）：ContentResolver高频查询CallLog.Calls异常阈值检测与社工画像风险

- **追踪批次**：`Hop-166A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：MITRE ATT&CK移动子技术规范T1636.002（Protected User Data: Call Log）明确了Android恶意软件借READ_CALL_LOG权限经ContentResolver.query(CallLog.Calls)批量收割受害者通话往来记录（支撑精准假客服/假亲友二次电诈画像），并给出基于查询频次阈值的动态检测原语（A7/A4）。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Protected User Data: Call Log (T1636.002)》技术与检测规范：在野间谍软件与贷款/金融欺诈木马（如KoSpy、SpyLoan、ClayRat等）高频以“识别骚扰来电”“信用风控核验”为由诱导用户授予`READ_CALL_LOG`权限。一旦获权，恶意代码立即通过`ContentResolver.query(CallLog.Calls)`全量导出受害者近期的来去电号码、通话时长与时间戳，既用于排查受害者是否刚联系过银行官方客服或警方反诈热线，也为后续精准冒充高频联系人或实施暴力催收/二次电诈提供完整关系图谱。规范强调通过动态监控`ContentResolver.query(CallLog.Calls)`超出基线阈值的批量遍历行为实施告警。

## 2. 端侧四阶段交互链

1. 伪装为“来电防骚扰”“快速借贷审核”或“通讯助手”的恶意App在引导页以核验身份/过滤诈骗为由索取通话记录权限（`READ_CALL_LOG`） → 2. 受害者点击允许后，恶意进程在后台静默调用`ContentResolver.query(CallLog.Calls)`全量拉取历史通话日志 → 3. 窃取的通话清单连同通讯录一并上传C2，用于分析受害者常用银行热线、常用联系人及是否已报警 → 4. 攻击者据此定制高精准假银行回访或假亲友借钱话术实施二次收割

## 3. 核心要点提炼

> 非官方拨号/通讯类App索要`READ_CALL_LOG`并在首次启动瞬间高频遍历`CallLog.Calls`，是支撑精准二次电诈与关系链画像的高危隐私收割信号。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态检测中对非核心通讯工具申请`READ_CALL_LOG`直接标高危提示；HSDR需监控新装应用首次获权后触发`ContentResolver.query(CallLog.Calls)`全表导出并紧随网络外传的行为；3B Agent应对假借“防骚扰/贷款审核”索要通话记录的界面弹窗阻断。

## 5. 一手验证来源

- [Protected User Data: Call Log, Sub-technique T1636.002 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1636/002/)
